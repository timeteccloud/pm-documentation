#!/usr/bin/env python3
"""
Capture the Users SRS's export screenshot (Figure 4,
ui/users/01-export-spreadsheet.webp) from a REAL export.

    (build the prototype: screenshots: prototype: in product.yml)
    python products/sentritec/srs/capture_export_xlsx.py

What it does:
  1. Serves the static build and opens /user-admin/users in headless
     Chrome (the shared screenshot engine's CDP plumbing).
  2. Ticks the header checkbox (the first page of users) and clicks
     the bulk bar's Export button, so the app itself writes the .xlsx.
  3. Opens that file in Excel through COM automation (PowerShell),
     auto-fits the columns and copies the used range as a picture.
  4. Saves it as WebP where the generator reads it.

Because the rows come from the app's own export, the picture always
matches the current columns and values — never retype them by hand.

Requires: Windows with Excel installed, Chrome, Pillow.
"""
import base64
import json
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path
from urllib.error import URLError

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'toolkit' / 'screenshots'))
import capture as c  # noqa: E402  the shared screenshot engine
from PIL import Image  # noqa: E402

c.configure(HERE.parent, HERE / 'ui')
OUT = c.UI / 'users' / '01-export-spreadsheet.webp'

PS = r'''
$ErrorActionPreference = 'Stop'
$xlsx = '{xlsx}'
$png  = '{png}'
$excel = New-Object -ComObject Excel.Application
$excel.DisplayAlerts = $false
try {{
  $wb = $excel.Workbooks.Open($xlsx)
  $ws = $wb.Worksheets.Item(1)
  $used = $ws.UsedRange
  $used.Columns.AutoFit() | Out-Null
  # xlScreen CopyPicture only renders what the window can show, so the
  # app is made visible and maximised for the copy.
  $excel.Visible = $true
  $excel.WindowState = -4137
  $excel.ActiveWindow.Zoom = 100
  Start-Sleep -Milliseconds 600
  $used.CopyPicture(1, 2) | Out-Null
  $chart = $ws.ChartObjects().Add(0, 0, $used.Width + 4, $used.Height + 4)
  $chart.Chart.Paste() | Out-Null
  $chart.Chart.Export($png, 'PNG') | Out-Null
  $chart.Delete() | Out-Null
}} finally {{
  $wb.Close($false)
  $excel.Quit()
  [System.Runtime.InteropServices.Marshal]::ReleaseComObject($excel) | Out-Null
}}
'''


def export_xlsx(chrome: str, dl_dir: Path) -> Path:
    """Run the Users page's own export and return the downloaded file."""
    port = c.PORT + 2
    profile = tempfile.mkdtemp(prefix='srs-chrome-')
    proc = subprocess.Popen([
        chrome, '--headless=new', '--disable-gpu', '--no-first-run',
        '--no-default-browser-check', f'--user-data-dir={profile}',
        f'--window-size={c.VIEWPORT[0]},{c.VIEWPORT[1]}',
        f'--remote-debugging-port={port}',
        f'http://127.0.0.1:{c.PORT}/user-admin/users',
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ws = None
    try:
        ws_url = None
        for _ in range(120):
            try:
                with urllib.request.urlopen(f'http://127.0.0.1:{port}/json') as r:
                    page = next((t for t in json.load(r)
                                 if t.get('type') == 'page' and t.get('webSocketDebuggerUrl')), None)
                if page:
                    ws_url = page['webSocketDebuggerUrl']
                    break
            except (URLError, OSError, ValueError):
                pass
            time.sleep(0.25)
        if not ws_url:
            raise RuntimeError('Chrome debugging port never came up')
        ws = c.connect_ws(ws_url)
        c.send_cdp(ws, 1, 'Page.setDownloadBehavior',
                   {'behavior': 'allow', 'downloadPath': str(dl_dir)})
        time.sleep(5)  # let the SPA render
        c.send_cdp(ws, 2, 'Runtime.evaluate', {
            'expression': "document.querySelector('thead input[type=checkbox]').click()"})
        time.sleep(0.8)
        c.send_cdp(ws, 3, 'Runtime.evaluate', {
            'expression': "document.querySelector('button[aria-label^=\"Export\"]').click()"})
        for _ in range(60):
            files = [f for f in dl_dir.glob('*.xlsx')]
            if files:
                time.sleep(0.5)
                return files[0]
            time.sleep(0.25)
        raise RuntimeError('the export never downloaded')
    finally:
        if ws:
            ws.close()
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
        shutil.rmtree(profile, ignore_errors=True)


def main() -> None:
    if not (c.DIST / 'index.html').exists():
        sys.exit(f'No build at {c.DIST}. {c.BUILD_HINT}')
    chrome = c.find_chrome()
    work = Path(tempfile.mkdtemp(prefix='srs-export-'))
    srv = c.serve()
    try:
        xlsx = export_xlsx(chrome, work)
    finally:
        srv.shutdown()
    png = work / 'export.png'
    ps1 = work / 'shot.ps1'
    ps1.write_text(PS.format(xlsx=str(xlsx), png=str(png)), encoding='utf-8')
    subprocess.run(['powershell', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(ps1)],
                   check=True, timeout=180)
    Image.open(png).save(OUT, 'WEBP', quality=92, method=6)
    w, h = Image.open(OUT).size
    print(f'  {OUT.relative_to(c.ROOT)}  {w}x{h}  (from {xlsx.name})')
    shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    main()
