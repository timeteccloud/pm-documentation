"""Fills in an SRS's Last Updated date and time when its generator writes it.
Shared by every product.

The byline holds TOKEN where the date goes. stamp() replaces TOKEN with the
current date and time, unless the page is unchanged since the last run: then
it keeps the date already in the file, so re-running a generator does not make
an untouched SRS look edited.

    BYLINE = 'Prepared (by Siti Aisyah) 22/09/2026; Last Updated ' + LAST_UPDATED
    ...
    html = _last_updated.stamp(html, out)
"""
import datetime
import os
import re

TOKEN = '@@LAST_UPDATED@@'
_STAMP = re.compile(r'Last Updated (\d{2}/\d{2}/\d{4}, \d{1,2}:\d{2} [AP]M)')
_CODE = re.compile(r'<script\b.*?</script>|<style\b.*?</style>', re.S)   # not content


def stamp(html, out):
    """Return html with TOKEN replaced by the Last Updated date and time.

    A change to the page's scripts or styles only (the Otus widget, the shell's
    CSS) is not a content change, so it keeps the date.
    """
    if os.path.exists(out):
        old = open(out, encoding='utf-8').read()
        m = _STAMP.search(old)
        if m and _CODE.sub('', html.replace(TOKEN, m.group(1))) == _CODE.sub('', old):
            return html.replace(TOKEN, m.group(1))   # content unchanged: keep its date
    now = datetime.datetime.now().strftime('%d/%m/%Y, %I:%M %p')
    return html.replace(TOKEN, now)
