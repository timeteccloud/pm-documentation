"""
The style gate is shared by every product: toolkit/srs/srs_style.py.

This file only points to it, under the name the confirmed SRSs' generators
and _changelog.py import (`import _srs_style`). It adds nothing of its own:
change the gate in the toolkit, and the banned words in
products/sentritec/house-style/srs.md.
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_root = _HERE
while not os.path.isdir(os.path.join(_root, 'toolkit')) and os.path.dirname(_root) != _root:
    _root = os.path.dirname(_root)
# The repo keeps the gate in toolkit/srs/; the skill zip keeps it beside this file.
sys.path[:0] = [_HERE, os.path.join(_root, 'toolkit', 'srs')]

from srs_style import ALLOW, check, load_rules  # noqa: E402,F401

RULES = load_rules(_HERE)        # the banned words, for _changelog.py's note check
