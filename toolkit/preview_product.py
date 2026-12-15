"""
The neutral product the skills' template previews are built in.

    from preview_product import make
    make(product_dir)          # writes product.yml, index.html and logo.svg there

Both previews (toolkit/user-guide/build_template_preview.py and
toolkit/srs/build_template_preview.py) use it, so they show the same page
around their template: a placeholder logo, a grey theme, the hub's tabs, and
nothing of any one product.
"""
from pathlib import Path

PRODUCT = """name: Product name
owner: Owner
top_admin_role: Top admin role
user_guide_sections:
  - Getting started
theme:
  brand: "#4b5563"
hub:
  name: Product
user_guide_header:
  logo: logo.svg
"""

# One document of each kind, so the tabs row shows SRS and User Guide.
INDEX = """    const TEMPLATES = [
      {
        folder: 'srs',
        file: 'srs/template.html',
        label: 'SRS template',
      },
      {
        folder: 'user-guide',
        file: 'user-guide/template.html',
        label: 'User guide template',
      },
    ];
    const DOC_TYPES = [
      { id: 'srs', name: 'SRS' },
      { id: 'user-guide', name: 'User Guide' },
    ];
"""

# Where a product's logo goes: a grey box reading "Logo".
LOGO = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 32" role="img" aria-label="Logo">'
        '<rect x="1" y="1" width="118" height="30" rx="6" fill="#f3f4f6" stroke="#9ca3af" stroke-dasharray="4 3"/>'
        '<text x="60" y="21" text-anchor="middle" font-family="sans-serif" font-size="13" fill="#6b7280">Logo</text></svg>')


def make(product_dir):
    """Write the neutral product's settings, hub list and logo into product_dir."""
    d = Path(product_dir)
    d.mkdir(parents=True, exist_ok=True)
    (d / 'product.yml').write_text(PRODUCT, encoding='utf-8')
    (d / 'index.html').write_text(INDEX, encoding='utf-8')
    (d / 'logo.svg').write_text(LOGO, encoding='utf-8')
