"""
The internal-use notice: a slim footer on every page of the internal docs (the
main hub, the product hubs, the guide pages and the pages the hubs' tabs open).
The public help site leaves it out (build_public.py sets build_guides.NOTICE to '').
The SRS pages keep their own line at the end of each document (toolkit/srs/page_layout.py).

It stays at the bottom of the window as the page scrolls. It is the page's theme colour (--brand, the product's theme: brand), a little see-through;
a page sets --foot-bg to use another (the main hub: timeTec blue).

Change the wording here, then rebuild the hubs, the guides and the tab pages.
"""

TEXT = ('<b>For internal use only.</b> These documents are confidential to TimeTec. '
        'Do not share, forward or publish them outside the company.')

CSS = ('.internal-foot{position:sticky;bottom:0;z-index:15;flex:none;margin:0;padding:7px 16px;background:color-mix(in srgb,var(--foot-bg,var(--brand,#005aab)) 96%,transparent);'
       'font-size:12px;line-height:1.4;color:rgba(255,255,255,.82);text-align:center}'
       '.internal-foot b{color:#fff;font-weight:600}'
       '.embedded .internal-foot{display:none}')


def footer():
    """The footer, with its look, for the end of a page's <body>."""
    return f'<style>{CSS}</style><footer class="internal-foot">{TEXT}</footer>'
