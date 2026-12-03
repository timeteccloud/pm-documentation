#!/usr/bin/env python3
"""Build Sentritec's user guides with the shared builder.

    python build_guides.py            # every guide
    python build_guides.py add-user   # one guide

The builder and the look live in toolkit/user-guide/; Sentritec's sections
and brand colours are in products/sentritec/product.yml.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'toolkit' / 'user-guide'))
import build_guides  # noqa: E402  the shared builder

build_guides.run(HERE, sys.argv[1:])
