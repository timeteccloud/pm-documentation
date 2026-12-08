#!/usr/bin/env python3
"""
Shared screenshot engine for every product's documents.

Drives headless Chrome over a static build of the product's prototype
(sources.prototype in its product.yml), crops each shot, draws the red `mark`
box and writes WebP. A product keeps only its shot list; it calls run().

    run(product_dir, shots, out_dir, args)

Shot fields, one dict per screenshot:
  file     output name, NN-what-it-shows.webp
  route    app path, served from the static build
  crop     (left, top, right, bottom) in CSS pixels, or None for the viewport
  crop_el  CSS selector to crop to (for example '.MuiDialog-paper')
  wait     extra milliseconds before the shot
  mark     red box (left, top, right, bottom) in CSS pixels of the CROPPED image
  click / then_click / steps   actions before the shot (steps: JS expressions,
           each awaited, 0.9 s apart; CLICK_TEXT() and CLICK() build them)
  viewport (width, height); defaults to VIEWPORT
A shot with click or steps renders about 1732px wide, a plain shot 1750px:
measure a mark in the same kind of shot.

Requires: Chrome, Pillow. No Playwright/Puppeteer.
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

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from product import REPO, Product  # noqa: E402

ROOT = REPO
DIST = None   # set by configure(): the product's prototype build
BUILD_HINT = ''  # set by configure(): how to make that build
UI = None     # set by configure(): where this run writes its shots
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
#   steps — a list of JavaScript expressions run in order after the page
#           loads, each awaited, 0.9 s apart. Use it when a shot needs more
#           than click + then_click (e.g. rail -> floor -> menu -> dialog).
#           CLICK_TEXT(t) below builds one that clicks a label by its text.
#   viewport — (width, height) for this shot; defaults to VIEWPORT.
def CLICK_TEXT(text, sel='p,span,div,li,button,a'):
    """A step that clicks the first element whose own text is `text`."""
    return ("(()=>{const e=[...document.querySelectorAll(%r)].find(x=>"
            "x.textContent.trim()===%r&&[...x.children].every(c=>c.textContent.trim()!==%r));"
            "if(!e)throw new Error('not found: '+%r);e.click();return true;})()") % (sel, text, text, text)


def CLICK(selector):
    """A step that clicks the last element matching a CSS selector."""
    return ("(()=>{const e=[...document.querySelectorAll(%r)].pop();"
            "if(!e)throw new Error('not found: '+%r);e.click();return true;})()") % (selector, selector)


SHOTS = {}   # set by the product's shot list before main() runs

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
            click: str = None, then_click: str = None, crop_el: str = None,
            steps: list = None, viewport: tuple = None):
    """Shoot one route. A plain shot goes through Chrome's --screenshot; a
    shot that needs a control opened first (`click`, a CSS selector) is
    driven over the DevTools protocol, because --screenshot cannot
    interact with the page."""
    url = f'http://127.0.0.1:{PORT}{route}'
    if click or steps:
        return capture_after_click(chrome, url, out_png, wait, click, then_click, crop_el, steps,
                                   viewport)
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
                        selector: str, then_click: str = None, crop_el: str = None,
                        steps: list = None, viewport: tuple = None):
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
        f'--window-size={(viewport or VIEWPORT)[0]},{(viewport or VIEWPORT)[1]}',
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
        if selector:
            send_cdp(ws, 2, 'Runtime.evaluate', {
                'expression': f'document.querySelector({selector!r}).click()',
                'awaitPromise': False,
            })
            time.sleep(0.6)              # menu open + transition
        for k, step in enumerate(steps or []):
            r = send_cdp(ws, 100 + k, 'Runtime.evaluate', {
                'expression': step, 'awaitPromise': True, 'returnByValue': True,
            })
            exc = r.get('result', {}).get('exceptionDetails')
            if exc:
                raise RuntimeError('step %d failed: %s' % (k + 1, exc.get('exception', {}).get('description', exc)))
            time.sleep(0.9)
        if then_click:
            # A second step — e.g. a menu item that opens a dialog. The
            # expression returns the element; we click it here.
            send_cdp(ws, 4, 'Runtime.evaluate', {
                'expression': '(%s)?.click()' % then_click,
                'awaitPromise': False,
            })
            time.sleep(1.4)
        rect = None
        if crop_el:
            # Crop to an element's box (e.g. the open dialog) instead of
            # hand-measured coordinates, so a resized dialog still crops.
            r = send_cdp(ws, 5, 'Runtime.evaluate', {
                'expression': ('(()=>{const e=[...document.querySelectorAll(%r)].pop();'
                               'if(!e)return null;const r=e.getBoundingClientRect();'
                               'return [r.left,r.top,r.right,r.bottom].map(Math.round)})()') % crop_el,
                'returnByValue': True,
            })
            rect = r.get('result', {}).get('result', {}).get('value')
        res = send_cdp(ws, 3, 'Page.captureScreenshot', {'format': 'png'})
        out_png.write_bytes(base64.b64decode(res['result']['data']))
        return rect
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
        sys.exit(f'No build at {DIST}. {BUILD_HINT}')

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
                rect = capture(chrome, shot['route'], tmp, shot.get('wait', 4000),
                               shot.get('click'), shot.get('then_click'),
                               shot.get('crop_el'), shot.get('steps'),
                               shot.get('viewport'))
                if not tmp.exists():
                    print(f'  FAILED {shot["file"]} — no image produced')
                    continue
                img = Image.open(tmp)
                box = shot.get('crop') or (tuple(rect) if rect else None)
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
                shown = dest.relative_to(ROOT) if dest.is_relative_to(ROOT) else dest
                print(f'  {shown}  {img.width}x{img.height}')
                made += 1
                tmp.unlink(missing_ok=True)
    finally:
        srv.shutdown()
    print(f'{made} screenshot(s) written')



def configure(product_dir, out_dir):
    global DIST, UI, BUILD_HINT
    product = Product(product_dir)
    DIST = product.prototype_build()[1]
    BUILD_HINT = product.build_hint()
    UI = Path(out_dir)


def _lock(where):
    """One capture at a time: every run serves on the same ports."""
    import time
    lock = Path(where) / '.capture.lock'
    for n in range(600):
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, str(os.getpid()).encode())
            os.close(fd)
            return lock
        except FileExistsError:
            # A lock older than 15 minutes belongs to a run that died.
            if time.time() - lock.stat().st_mtime > 900:
                lock.unlink(missing_ok=True)
                continue
            if n == 0:
                print('another capture is running; waiting for it to finish')
            time.sleep(2)
    sys.exit(f'gave up waiting for the capture lock ({lock})')


def run(product_dir, shots, out_dir, args):
    """Capture every key in `shots`, or only the exact key in args."""
    global SHOTS
    configure(product_dir, out_dir)
    if args:
        key = args[0]
        if key not in shots:
            sys.exit(f'No shots for "{key}". Keys with shots: ' + ', '.join(shots))
        SHOTS = {key: shots[key]}
    else:
        SHOTS = dict(shots)
    sys.argv[1:] = []          # main() reads an optional filter from argv
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    lock = _lock(product_dir)      # one lock per product: every run uses the same ports
    try:
        main()
    finally:
        lock.unlink(missing_ok=True)
