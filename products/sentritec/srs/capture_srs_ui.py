#!/usr/bin/env python3
"""
Capture a product's SRS screenshots from its prototype's build. Copy this
file unchanged into products/<product>/srs/.

The SRS method says screenshots come from the real application, never
from a mock-up. The engine is shared (toolkit/screenshots/capture.py):
headless Chrome over a static build of the prototype named in
product.yml, cropped to the region that matters, written as WebP into
products/<product>/srs/ui/<module>/. Each module's shot list is in
shots/<module>.py.

    (build the prototype: screenshots: prototype: in product.yml)
    python capture_srs_ui.py            # every module
    python capture_srs_ui.py admins     # modules whose name contains "admins"

The shot fields (file, route, crop, crop_el, mark, click, then_click,
steps, wait, viewport) are described at the top of the engine. Re-run after
a UI change and commit the result. A confirmed SRS's screenshots are frozen:
capture only the modules whose SRS is a draft, unless the product's owner
names it.

Requires: Chrome, Pillow. No Playwright/Puppeteer.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHOTS_DIR = HERE / 'shots'
# The shared engine; shot lists may also import CLICK_TEXT / CLICK from it.
sys.path.insert(0, str(HERE.parents[2] / 'toolkit' / 'screenshots'))
import capture as engine  # noqa: E402


def module_shots(module):
    """The SHOTS dict of shots/<module>.py."""
    path = SHOTS_DIR / f'{module}.py'
    spec = importlib.util.spec_from_file_location(f'srs_shots_{module}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SHOTS


def main(args):
    # A module is picked by part of its name: "admins" picks "admins-roles".
    only = args[0] if args else None
    modules = sorted(p.stem for p in SHOTS_DIR.glob('[!_]*.py'))
    picked = [m for m in modules if not only or only in m]
    if not picked:
        sys.exit(f'No shots for "{only}". Modules with shots: ' + ', '.join(modules))
    shots = {}
    for module in picked:
        shots.update(module_shots(module))
    engine.run(HERE.parent, shots, HERE / 'ui', [])


if __name__ == '__main__':
    main(sys.argv[1:])
