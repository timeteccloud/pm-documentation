#!/usr/bin/env python3
"""
Capture the SRS screenshots from the running app.

The SRS method says screenshots come from the real application, never
from a mock-up. This drives headless Chrome over a static `vite build`,
crops each shot to the region that matters, and writes the WebP files
the generators read from `docs/srs/ui/<module>/`.

    cd frontend && npx vite build          # once, or after a UI change
    python3 docs/srs/capture_srs_ui.py            # every shot
    python3 docs/srs/capture_srs_ui.py admins     # one module

Chrome's --screenshot grabs the whole viewport, so each SHOT names a
crop box in CSS pixels; Pillow does the cropping and the WebP encode.
Re-run after a UI change and commit the result — the point is that a
stale screenshot can be refreshed rather than redrawn by hand.

Requires: Chrome (found below), Pillow. No Playwright/Puppeteer.
"""
import http.server
import os
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit('Pillow is required: python -m pip install Pillow')

ROOT = Path(__file__).resolve().parents[2]
DIST = ROOT / 'frontend' / 'dist'
UI = Path(__file__).resolve().parent / 'ui'
PORT = 4399

CHROME_CANDIDATES = [
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    '/usr/bin/google-chrome',
    '/usr/bin/chromium',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
]

# One entry per screenshot.
#   file  — output name, NN-what-it-shows.webp (NN = the FR it belongs to)
#   route — app path, served from the static build
#   crop  — (left, top, right, bottom) in CSS pixels, or None for the
#           whole viewport. Element shots are cropped, not full pages.
#   wait  — extra milliseconds before the shot, for a dialog or chart.
#   mark  — (left, top, right, bottom) in CSS pixels, relative to the
#           CROPPED image: draws the red box the SRS uses to point at the
#           control a trigger refers to. Omit for a plain shot.
SHOTS = {
    'admins-roles': [
        dict(file='01-admin-list.webp',
             route='/user-admin/settings/admins',
             crop=(88, 78, 1750, 648)),
        dict(file='04-roles-list.webp',
             route='/user-admin/settings/admins?tab=roles',
             crop=(88, 78, 1750, 408)),
        # FR-03 row controls. Both sit at the end of an admin row: the
        # send icon, then the More actions icon that opens the menu.
        dict(file='03-trigger-send.webp',
             route='/user-admin/settings/admins',
             crop=(1625, 588, 1725, 642),
             mark=(43, 15, 66, 38)),
        # Shot on Nadia Rahman's row — her portal access is revoked, so
        # the menu reads Restore access rather than Revoke access.
        # FR-06 trigger: the Assigned Admin pane in the role editor's
        # left rail. Opened from the custom role's Edit role menu item.
        dict(file='06-trigger-pane.webp',
             route='/user-admin/settings/admins?tab=roles',
             click='tbody tr:last-child td:last-child button:last-of-type',
             then_click="[...document.querySelectorAll('.MuiMenuItem-root')].find(x=>x.textContent.includes('Edit role'))",
             crop=(392, 150, 672, 340),
             mark=(10, 118, 254, 170),
             wait=5000),
        # FR-06 step 2: the edit-assignment icon on the Assigned Admin
        # pane. Measured at (1296,105), 26px square.
        dict(file='06-trigger-edit.webp',
             route='/user-admin/settings/admins?tab=roles',
             click='tbody tr:last-child td:last-child button:last-of-type',
             then_click=("(()=>{[...document.querySelectorAll('.MuiMenuItem-root')]"
                         ".find(x=>x.textContent.includes('Edit role')).click();"
                         "return new Promise(r=>setTimeout(()=>{[...document.querySelectorAll('button')]"
                         ".find(b=>/Assigned Admin/.test(b.textContent)).click();r(null);},900));})()"),
             crop=(1282, 91, 1324, 133),
             mark=(8, 8, 36, 36),
             wait=5000),
        # FR-07: the delete confirmation for a role admins still hold.
        dict(file='07-delete-role.webp',
             route='/user-admin/settings/admins?tab=roles',
             click='tbody tr:last-child td:last-child button:last-of-type',
             then_click=("[...document.querySelectorAll('.MuiMenuItem-root')]"
                         ".find(x=>x.textContent.includes('Delete role'))"),
             crop=(628, 274, 1104, 630),
             wait=5000),
        # FR-02's Edit Admin dialog, opened from the first row's menu.
        # Target the overflow button by aria-label: `td:last-child
        # button:last-of-type` matches the send icon's wrapper instead,
        # so the menu never opens.
        dict(file='02-edit-admin.webp',
             route='/user-admin/settings/admins',
             click='tbody tr:first-child button[aria-label="More actions"]',
             then_click=("[...document.querySelectorAll('.MuiMenuItem-root')]"
                         ".find(x=>x.textContent.includes('Edit admin'))"),
             crop=(470, 255, 1290, 625),
             wait=5000),
        dict(file='03-trigger-menu.webp',
             route='/user-admin/settings/admins',
             click='tbody tr:last-child td:last-child button:last-of-type',
             crop=(1470, 590, 1725, 712),
             mark=(203, 8, 237, 42),
             wait=5000),
    ],
    'users': [
        dict(file='01-user-list.webp',
             route='/user-admin/users',
             crop=(88, 78, 1750, 700)),
        # FR-02's Add User dialog. The button carries no aria-label, so
        # it is addressed by its position among the page's buttons —
        # :nth-of-type would count only siblings, which it has none of.
        dict(file='02-add-user.webp',
             route='/user-admin/users',
             click='button.MuiButton-contained',
             crop=(546, 230, 1186, 676),
             wait=5000),
        dict(file='08-group-list.webp',
             route='/user-admin/users?tab=groups',
             crop=(88, 78, 1750, 700)),
    ],
}

VIEWPORT = (1750, 1000)
SCALE = 2  # device pixel ratio — retina-sharp in the printed sheet


def find_chrome() -> str:
    for c in CHROME_CANDIDATES:
        if Path(c).exists():
            return c
    found = shutil.which('chrome') or shutil.which('chromium')
    if found:
        return found
    sys.exit('Chrome not found. Edit CHROME_CANDIDATES in this script.')


class Handler(http.server.SimpleHTTPRequestHandler):
    """Serves the build, falling back to index.html so client-side
    routes resolve on a hard GET."""

    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(DIST), **kw)

    def do_GET(self):
        path = self.translate_path(self.path)
        if not os.path.exists(path) or os.path.isdir(path):
            self.path = '/index.html'
        return super().do_GET()

    def log_message(self, *a):
        pass


def serve() -> socketserver.TCPServer:
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.TCPServer(('127.0.0.1', PORT), Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def capture(chrome: str, route: str, out_png: Path, wait: int,
            click: str = None, then_click: str = None) -> None:
    """Shoot one route. A plain shot goes through Chrome's --screenshot; a
    shot that needs a control opened first (`click`, a CSS selector) is
    driven over the DevTools protocol, because --screenshot cannot
    interact with the page."""
    url = f'http://127.0.0.1:{PORT}{route}'
    if click:
        return capture_after_click(chrome, url, out_png, wait, click, then_click)
    profile = tempfile.mkdtemp(prefix='srs-chrome-')
    try:
        subprocess.run([
            chrome,
            '--headless=new',
            '--disable-gpu',
            '--hide-scrollbars',
            '--no-first-run',
            '--no-default-browser-check',
            f'--user-data-dir={profile}',
            f'--force-device-scale-factor={SCALE}',
            f'--window-size={VIEWPORT[0]},{VIEWPORT[1]}',
            f'--virtual-time-budget={wait}',
            f'--screenshot={out_png}',
            url,
        ], check=True, capture_output=True, timeout=120)
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def capture_after_click(chrome: str, url: str, out_png: Path, wait: int,
                        selector: str, then_click: str = None) -> None:
    """Open the page, click `selector`, let the menu settle, then shoot.
    Speaks raw CDP over the debugging port, so there is no Playwright or
    Puppeteer dependency to install."""
    import base64
    import json
    import urllib.request
    from urllib.error import URLError

    port = PORT + 1
    profile = tempfile.mkdtemp(prefix='srs-chrome-')
    proc = subprocess.Popen([
        chrome,
        '--headless=new',
        '--disable-gpu',
        '--hide-scrollbars',
        '--no-first-run',
        '--no-default-browser-check',
        f'--user-data-dir={profile}',
        f'--force-device-scale-factor={SCALE}',
        f'--window-size={VIEWPORT[0]},{VIEWPORT[1]}',
        f'--remote-debugging-port={port}',
        url,
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ws = None
    try:
        ws_url = None
        for _ in range(120):
            try:
                with urllib.request.urlopen(f'http://127.0.0.1:{port}/json') as r:
                    tabs = json.load(r)
                page = next((t for t in tabs if t.get('type') == 'page'
                             and t.get('webSocketDebuggerUrl')), None)
                if page:
                    ws_url = page['webSocketDebuggerUrl']
                    break
            except (URLError, OSError, ValueError):
                pass
            time.sleep(0.25)
        if not ws_url:
            raise RuntimeError('Chrome debugging port never came up')

        ws = connect_ws(ws_url)
        send_cdp(ws, 1, 'Runtime.enable', {})
        time.sleep(wait / 1000)          # let the SPA render
        send_cdp(ws, 2, 'Runtime.evaluate', {
            'expression': f'document.querySelector({selector!r}).click()',
            'awaitPromise': False,
        })
        time.sleep(0.6)                  # menu open + transition
        if then_click:
            # A second step — e.g. a menu item that opens a dialog. The
            # expression returns the element; we click it here.
            send_cdp(ws, 4, 'Runtime.evaluate', {
                'expression': '(%s)?.click()' % then_click,
                'awaitPromise': False,
            })
            time.sleep(1.4)
        res = send_cdp(ws, 3, 'Page.captureScreenshot', {'format': 'png'})
        out_png.write_bytes(base64.b64decode(res['result']['data']))
    finally:
        if ws:
            ws.close()
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
        shutil.rmtree(profile, ignore_errors=True)


def connect_ws(url: str):
    """Minimal WebSocket client for CDP - stdlib only."""
    import base64 as _b64
    import os as _os
    import socket as _socket
    from urllib.parse import urlparse

    u = urlparse(url)
    sock = _socket.create_connection((u.hostname, u.port), timeout=30)
    key = _b64.b64encode(_os.urandom(16)).decode()
    path = u.path + (('?' + u.query) if u.query else '')
    handshake = (
        'GET ' + path + ' HTTP/1.1\r\n'
        'Host: ' + str(u.hostname) + ':' + str(u.port) + '\r\n'
        'Upgrade: websocket\r\n'
        'Connection: Upgrade\r\n'
        'Sec-WebSocket-Key: ' + key + '\r\n'
        'Sec-WebSocket-Version: 13\r\n\r\n'
    )
    sock.sendall(handshake.encode())
    buf = b''
    while b'\r\n\r\n' not in buf:
        chunk = sock.recv(4096)
        if not chunk:
            raise RuntimeError('websocket handshake failed')
        buf += chunk
    return WS(sock, buf.split(b'\r\n\r\n', 1)[1])


class WS:
    """Just enough of RFC 6455 to send a text frame and read one back."""

    def __init__(self, sock, rest=b''):
        self.sock = sock
        self.buf = rest

    def send(self, text):
        import os as _os
        import struct
        payload = text.encode()
        n = len(payload)
        hdr = b'\x81'
        if n < 126:
            hdr += struct.pack('!B', n | 0x80)
        elif n < 65536:
            hdr += struct.pack('!BH', 126 | 0x80, n)
        else:
            hdr += struct.pack('!BQ', 127 | 0x80, n)
        mask = _os.urandom(4)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(payload))
        self.sock.sendall(hdr + mask + masked)

    def _read(self, n):
        while len(self.buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise RuntimeError('websocket closed')
            self.buf += chunk
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def recv(self):
        import struct
        _b1, b2 = self._read(2)
        n = b2 & 0x7F
        if n == 126:
            n = struct.unpack('!H', self._read(2))[0]
        elif n == 127:
            n = struct.unpack('!Q', self._read(8))[0]
        return self._read(n).decode('utf-8', 'replace')

    def close(self):
        try:
            self.sock.close()
        except OSError:
            pass


def send_cdp(ws, mid, method, params):
    """Send one CDP command and return its reply, skipping events."""
    import json
    ws.send(json.dumps({'id': mid, 'method': method, 'params': params}))
    for _ in range(400):
        msg = json.loads(ws.recv())
        if msg.get('id') == mid:
            return msg
    raise RuntimeError('no CDP reply for ' + method)


def main() -> None:
    only = sys.argv[1] if len(sys.argv) > 1 else None
    if not (DIST / 'index.html').exists():
        sys.exit(f'No build at {DIST}. Run: cd frontend && npx vite build')

    chrome = find_chrome()
    srv = serve()
    print(f'serving {DIST} on :{PORT}')
    made = 0
    try:
        for module, shots in SHOTS.items():
            if only and only not in module:
                continue
            out_dir = UI / module
            out_dir.mkdir(parents=True, exist_ok=True)
            for shot in shots:
                tmp = Path(tempfile.gettempdir()) / 'srs-shot.png'
                capture(chrome, shot['route'], tmp, shot.get('wait', 4000),
                        shot.get('click'), shot.get('then_click'))
                if not tmp.exists():
                    print(f'  FAILED {shot["file"]} — no image produced')
                    continue
                img = Image.open(tmp)
                box = shot.get('crop')
                if box:
                    # Crop box is CSS pixels; the shot is SCALE times that.
                    box = tuple(v * SCALE for v in box)
                    box = (box[0], box[1],
                           min(box[2], img.width), min(box[3], img.height))
                    img = img.crop(box)
                mark = shot.get('mark')
                if mark:
                    # Same red as the SRS --blocker, 2px at CSS scale.
                    from PIL import ImageDraw
                    d = ImageDraw.Draw(img)
                    box = tuple(v * SCALE for v in mark)
                    d.rounded_rectangle(box, radius=6 * SCALE,
                                        outline=(237, 81, 69), width=2 * SCALE)
                dest = out_dir / shot['file']
                img.save(dest, 'WEBP', quality=92, method=6)
                print(f'  {dest.relative_to(ROOT)}  {img.width}x{img.height}')
                made += 1
                tmp.unlink(missing_ok=True)
    finally:
        srv.shutdown()
    print(f'{made} screenshot(s) written')


if __name__ == '__main__':
    main()
