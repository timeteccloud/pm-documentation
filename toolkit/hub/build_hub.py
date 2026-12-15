#!/usr/bin/env python3
"""
Build a product's docs hub (products/<product>/index.html) from the shared
hub, toolkit/hub/hub.html.

    python toolkit/hub/build_hub.py products/sentritec

The hub's look, layout and scripts are shared: change them in hub.html, then
rebuild every product's hub. Each product's index.html keeps two blocks of
its own, which the build leaves exactly as they are:

  TEMPLATES   every document the hub lists. Edited by hand, by the agents and
              by toolkit/notifications/build_list.py.
  DOC_TYPES   the kinds of document and the line describing each.

A new product has no index.html yet: the build writes one with an empty
document list and the shared descriptions.

The rest comes from the product's product.yml:
  name                 the product's full name ("All <name> documents in one place")
  hub: name            the short name ("<name> Knowledge Hub"); defaults to name
  hub: logo            the hub's icon, a path inside the product's folder
  hub: icon            the browser tab's icon; hub: logo when not set
  theme: brand         the theme colour
  theme: link          links and the open tab or document; worked out from
                       the brand colour when not set, as on the guides
  theme: hub-soft      the light tint behind the Home drawing; worked out
                       from the brand colour when not set
  user_guide_header    the top bar, as on the user guides: logo (the hub's
                       icon and name when not set), login and ask (a Log In
                       or Ask button shows only when set)
  (and toolkit/hub/products.yml: the Products menu, the same on every hub)
  hub: style           shared (the default) or own. A product that keeps its own
                       hub style sets `own`: the build then leaves its index.html
                       alone, and changes to the shared hub do not reach it.
"""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from product import Product  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'user-guide'))
from build_guides import link_colour  # noqa: E402

SHELL = Path(__file__).with_name('hub.html')
BLOCKS = ('    const TEMPLATES = [', '    const DOC_TYPES = [')
END = '\n    ];'


def span(text, start):
    i = text.index(start)
    return i, text.index(END, i) + len(END)


def settings(product):
    def block(key):
        out = {}
        for line in product.block(key):
            k, _, v = re.sub(r'\s+#.*$', '', line).partition(':')
            if v.strip():
                out[k.strip()] = v.strip().strip('"').strip("'")
        return out
    name = re.search(r'^name:\s*(.+?)\s*(#.*)?$', product.yml, re.M).group(1)
    hub, theme = block('hub'), block('theme')
    if 'brand' not in theme:
        sys.exit(f'{product.yml_path}: set the theme colour (theme: brand)')
    if 'logo' not in hub:
        sys.exit(f'{product.yml_path}: set the hub icon (hub: logo)')
    return {
        '{{TOPBAR_BRAND}}': topbar_brand(product, hub.get('name', name), hub['logo']),
        '{{TOPBAR_ACTS}}': topbar_acts(product),
        '{{PRODUCT_NAME}}': name,
        '{{HUB_NAME}}': hub.get('name', name),
        '{{LOGO}}': hub['logo'],
        '{{ICON}}': hub.get('icon') or hub['logo'],
        '{{LINK}}': theme.get('link') or link_colour(theme['brand']),
        '{{BRAND}}': theme['brand'],
        '{{BRAND_SOFT}}': theme.get('hub-soft') or tint(theme['brand'], .88),
        '{{BRAND_TINT}}': tint(theme['brand'], .93),   # hover and focus, as the guides' brand-soft
        '{{PRODUCTS_MENU}}': products_menu(name),
    }


CHECK = ('<svg viewBox="0 0 20 20" aria-hidden="true"><path d="m4.5 10.5 3.5 3.5 7.5-8" fill="none" '
         'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def products_menu(current):
    """The Products menu's items, from toolkit/hub/products.yml: a heading per
    product, then a link per app's hub. This hub's app is marked; an app with
    no URL yet is greyed out."""
    out = []
    for line in (SHELL.parent / 'products.yml').read_text(encoding='utf-8').splitlines():
        text = re.sub(r'\s+#.*$', '', line).rstrip()
        if not text.strip() or text.lstrip().startswith('#'):
            continue
        name, _, url = text.strip().partition(':')
        name, url = name.strip(), url.strip()
        if not line.startswith(' '):
            out.append(f'<div class="pm-group">{html.escape(name)}</div>')
        elif name == current:
            out.append(f'<a class="pm-item on" href="./" role="menuitem" aria-current="page">'
                       f'{html.escape(name)}{CHECK}</a>')
        elif url:
            out.append(f'<a class="pm-item" href="{html.escape(url)}" role="menuitem">{html.escape(name)}</a>')
        else:
            out.append(f'<span class="pm-item off" role="menuitem" aria-disabled="true" '
                       f'title="Not published yet">{html.escape(name)}</span>')
    return ''.join(out)


def topbar_brand(product, hub_name, hub_logo):
    """The top bar's logo: the guides' logo (user_guide_header: logo) drawn
    inline as on the guides, else the hub's icon and name."""
    logo = product.setting('user_guide_header', 'logo')
    if logo and (product.dir / logo).exists():
        svg = (product.dir / logo).read_text(encoding='utf-8')
        svg = re.sub(r'<metadata>.*?</metadata>|<\?xml.*?\?>|<!--.*?-->', '', svg, flags=re.S)
        # Sized by the stylesheet, so the file's own width and height go.
        return re.sub(r'<svg[^>]*>', lambda m: re.sub(r'\s(width|height)="[^"]*"', '', m.group(0)),
                      svg.strip(), count=1)
    return f'<img src="{html.escape(hub_logo)}" alt=""><span>{html.escape(hub_name)} Knowledge Hub</span>'


def topbar_acts(product):
    """The Ask and Log In buttons, each only when product.yml sets its link."""
    ask = product.setting('user_guide_header', 'ask')
    login = product.setting('user_guide_header', 'login')
    out = ''
    if ask:
        out += (f'<a class="btn ask" href="{html.escape(ask)}"><svg viewBox="0 0 20 20" aria-hidden="true"><path '
                'd="M10 2c.6 3.9 2.1 5.4 6 6-3.9.6-5.4 2.1-6 6-.6-3.9-2.1-5.4-6-6 3.9-.6 5.4-2.1 6-6z" '
                'fill="currentColor"/></svg>Ask</a>')
    if login:
        out += f'<a class="btn login" href="{html.escape(login)}">Log In</a>'
    return out


def tint(hex_colour, white):
    h = hex_colour.lstrip('#')
    rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    return '#' + ''.join(f'{round(c + (255 - c) * white):02X}' for c in rgb)


def build(product_dir):
    product = Product(product_dir)
    out = product.dir / 'index.html'
    style = next((re.sub(r'\s+#.*$', '', l).partition(':')[2].strip().strip('"\'')
                  for l in product.block('hub') if l.strip().startswith('style:')), 'shared')
    if style == 'own':
        print(f'  {product.dir.name} keeps its own hub style (hub: style: own); index.html not changed')
        return
    if style != 'shared':
        sys.exit(f'{product.yml_path}: hub: style must be shared or own, not {style!r}')
    shell = SHELL.read_text(encoding='utf-8')
    crlf = False
    if out.exists():
        raw = out.read_bytes().decode('utf-8')
        crlf = '\r\n' in raw
        old = raw.replace('\r\n', '\n')
        for start in BLOCKS:                       # keep the product's own blocks
            i, j = span(old, start)
            a, b = span(shell, start)
            shell = shell[:a] + old[i:j] + shell[b:]
    for key, value in settings(product).items():
        shell = shell.replace(key, value)
    if '{{' in shell:
        sys.exit('hub.html has a placeholder build_hub.py does not fill: '
                 + re.search(r'\{\{\w+\}\}', shell).group(0))
    logo = product.dir / settings(product)['{{LOGO}}']
    if not logo.exists():
        print(f'  ! the hub icon {logo} does not exist yet')
    if crlf:
        shell = shell.replace('\n', '\r\n')
    out.write_bytes(shell.encode('utf-8'))
    print(f'  wrote {out}')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit('Usage: build_hub.py products/<product>')
    build(sys.argv[1])
