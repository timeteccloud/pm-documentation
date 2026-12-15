#!/usr/bin/env python3
"""
Capture a product's user guide screenshots from its prototype's build. Copy
this file unchanged into products/<product>/user-guide/ while the product has
no live app; live shots are captured in the browser instead.

Each guide's shot list is in shots/<guide>.py (shared helpers in
shots/_helpers.py). The engine is shared: toolkit/screenshots/capture.py,
headless Chrome over a static build of the prototype named in
products/<product>/product.yml.

    (build the prototype: screenshots: prototype: in product.yml)
    python capture_guide_ui.py                           # every guide
    python capture_guide_ui.py manage-devices            # one guide
    python capture_guide_ui.py manage-devices rename-a-device   # one task

A module guide's shots go to ui/<guide>/<task>/; a Getting started guide has
one key, named after the guide, and its shots go to ui/<guide>/. Name files
NN-what-it-shows.webp, where NN is the step number in the guide.
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHOTS_DIR = HERE / 'shots'
# The shared engine; shot lists may also import CLICK_TEXT / CLICK from it.
sys.path.insert(0, str(HERE.parents[2] / 'toolkit' / 'screenshots'))
# The product's own helpers (shots/_helpers.py), if it has any.
sys.path.insert(0, str(SHOTS_DIR))
import capture as engine  # noqa: E402


def guide_shots(guide):
    """The SHOTS dict of shots/<guide>.py."""
    path = SHOTS_DIR / f'{guide}.py'
    if not path.exists():
        sys.exit(f'No shot list shots/{guide}.py. Guides with shots: '
                 + ', '.join(sorted(p.stem for p in SHOTS_DIR.glob('[!_]*.py'))))
    spec = importlib.util.spec_from_file_location(f'shots_{guide}', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SHOTS


def out_dir(guide, shots):
    # A Getting started guide's single key is the guide itself: its shots sit
    # directly in ui/<guide>/. A module guide's keys are tasks under it.
    return HERE / 'ui' if list(shots) == [guide] else HERE / 'ui' / guide


def main(args):
    guides = [args[0]] if args else sorted(p.stem for p in SHOTS_DIR.glob('[!_]*.py'))
    for guide in guides:
        shots = guide_shots(guide)
        engine.run(HERE.parent, shots, out_dir(guide, shots), args[1:2])


if __name__ == '__main__':
    main(sys.argv[1:])
