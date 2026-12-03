"""Sentritec's product.yml, for scripts in srs/ and user-guide/.

A shim over the shared reader in toolkit/product.py.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent          # products/sentritec/
sys.path.insert(0, str(HERE.parents[1] / 'toolkit'))
from product import REPO, Product  # noqa: E402

_P = Product(HERE)
source = _P.source
prototype_frontend = _P.prototype_frontend
