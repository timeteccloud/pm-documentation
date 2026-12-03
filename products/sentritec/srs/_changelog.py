"""
The revision history of a confirmed SRS is shared by every product: toolkit/srs/changelog.py.

This file only points to it, under the name the confirmed SRSs' generators
import (`import _changelog`). Change it in the toolkit.
"""
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_root = _HERE
while not os.path.isdir(os.path.join(_root, 'toolkit')) and os.path.dirname(_root) != _root:
    _root = os.path.dirname(_root)
sys.path[:0] = [_HERE, os.path.join(_root, 'toolkit', 'srs')]

from changelog import *  # noqa: E402,F401,F403
