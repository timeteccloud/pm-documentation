"""Revision history for a confirmed SRS. Shared by every product.

A confirmed SRS logs every change to its content. A draft logs nothing.

Confirmed or draft, and the version, come from the page's entry in
the product's docs hub (products/<product>/index.html, beside the page's srs/
folder): confirmed unless it is marked `draft: true`, and the version from its
`version:`. Outside this repo there is no index.html, so a document is a
draft unless the run says otherwise with `--confirmed <version>`:
    python gen_users_srs.py users-srs.html --inline --confirmed v0.2

The log is changelog/<page>.json, in the folder of the page it describes. It
must be committed with the page: it holds the history and the text the
highlights are measured against.

How it works, each time a generator writes a confirmed SRS:

1. The content is cut into parts at its anchors: each section and subsection,
   FR, BR, data model and figure. The glossary is not a part: it is shared by
   every SRS, so a glossary change logs nothing.
2. Each part is compared with the text saved in changelog/<page>.json.
   The first run after a document is confirmed must say so with --baseline:
   it saves the text as the baseline and logs nothing. Without --baseline, a
   missing log stops the generator, so a lost log is never replaced silently.
3. If any part changed, the run needs a note saying why:
       python gen_users_srs.py org-admin-users-srs.html --inline --note "..."
   Without one, the generator lists the changed parts and stops without writing.
   The note is checked against the banned words, like the rest of the SRS.
4. The entry (date and time, changed parts, note) is saved. Entries not yet
   committed are one change in progress: the new entry is merged into them, so
   a commit adds one entry, with one note per part. A part changed twice
   before the commit keeps both notes, joined by "; ". The page then gets:
   - a Revision history side panel (button under Glossary) and, for print
     only, appendix A, both listing every entry, newest first,
     grouped by version;
   - on each part changed in the current version, the added
     or changed words highlighted and the removed words struck through, all
     measured against the part's text when the version started.
   The highlights clear when the document moves to a new version
   (new_version.py, or `version:` in the docs hub).

The page's styles, scripts and Last Updated line are not content: changing
them logs nothing.
"""
import datetime
import difflib
import hashlib
import html as _html
import json
import os
import re
import subprocess
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_PAGE_DIR = None    # the folder of the page being built; set by apply()
_INDEX = None       # the product's docs hub, beside that folder; set by apply()

# Anchors that start a part, in the order they appear in the page.
_ANCHOR = re.compile(r'<(\w+)[^>]*\sid="(s\d+|n\d+-\d+|frs|fr-\d+|br-\d+|ent-[a-z0-9-]+|fig-\d+)"[^>]*>')
_NON_CONTENT = re.compile(r'<script\b.*?</script>|<style\b.*?</style>', re.S)
_B64 = re.compile(r'(;base64,)([A-Za-z0-9+/=]{40,})')
_TOKEN = re.compile(r'<[^>]+>|[^<\s]+\s*|\s+')


# ---------------------------------------------------------------- reading the page
def _flag(name):
    """The value of --name=value or --name value, or '' when absent."""
    argv = sys.argv[1:]
    for i, a in enumerate(argv):
        if a.startswith(f'--{name}='):
            return a.split('=', 1)[1].strip()
        if a == f'--{name}' and i + 1 < len(argv):
            return argv[i + 1].strip()
    return ''


def _doc_status(page):
    """(is_draft, version) for a page: --confirmed, else its entry in the docs hub."""
    confirmed = _flag('confirmed')
    if confirmed:
        return False, confirmed
    if not os.path.exists(_INDEX):
        return True, None                      # outside the repo: a draft unless --confirmed
    text = open(_INDEX, encoding='utf-8').read()
    at = text.find(f"file: 'srs/{page}'")
    if at < 0:
        return True, None                      # not listed yet: a new SRS is a draft
    end = text.find('sections:', at)
    entry = text[at:end if end > 0 else at + 2000]
    m = re.search(r"\bversion:\s*'([^']+)'", entry)
    return bool(re.search(r'\bdraft:\s*true', entry)), (m.group(1) if m else 'v0.1')


def _text(fragment):
    return ' '.join(_html.unescape(re.sub(r'<[^>]+>', ' ', fragment)).split())


def _label(tag, aid, page_html, at):
    """A reader's name for a part: FR-05 Manage credentials, BR-05, Figure 5."""
    if aid.startswith('fig-'):
        return 'Figure ' + aid[4:]
    close = page_html.find(f'</{tag}>', at)
    name = _text(page_html[at:close if close > 0 else at + 300])[:80]
    if aid.startswith('ent-'):
        return name + ' (data model)'
    if aid.startswith('br-'):
        return aid.upper()
    return name


def _norm(chunk):
    """The part's content as stored: no scripts or styles, images as a hash."""
    chunk = _NON_CONTENT.sub('', chunk)
    return _B64.sub(lambda m: m.group(1) + '#' + hashlib.sha1(m.group(2).encode()).hexdigest()[:16], chunk)


def _content_end(page_html):
    """Where the document's last section closes. The Otus widget after it has
    sections of its own, so this is the last <section class="sec">, not the last
    </section> in the page."""
    last = page_html.rfind('<section class="sec')
    return -1 if last < 0 else page_html.find('</section>', last)


def _parts(page_html):
    """{anchor id: (label, stored content, start, end)} for every part."""
    start = page_html.find('id="s1"')
    end = _content_end(page_html)
    if start < 0 or end < 0:
        return {}
    marks = [(m.start(), m.group(1), m.group(2)) for m in _ANCHOR.finditer(page_html[:end], start - 40)]
    parts = {}
    for i, (at, tag, aid) in enumerate(marks):
        stop = marks[i + 1][0] if i + 1 < len(marks) else end
        parts[aid] = (_label(tag, aid, page_html, at), _norm(page_html[at:stop]), at, stop)
    return parts


def _drop_glossary(log):
    """Remove the glossary from a log written before it stopped being a part."""
    had = 'glossary' in log['parts'] or 'glossary' in log['base']['parts']
    log['parts'].pop('glossary', None)
    log['base']['parts'].pop('glossary', None)
    entries = []
    for e in log['entries']:
        kept = [c for c in e['changed'] if c[0] != 'glossary']
        had = had or len(kept) != len(e['changed'])
        if kept:
            entries.append(dict(e, changed=kept))
    log['entries'] = entries
    return had


def _stored(parts):
    return {k: [v[0], v[1]] for k, v in parts.items()}


# ---------------------------------------------------------------- the log
def _log_path(out):
    """changelog/<page>.json, in the folder of the page it describes."""
    out = os.path.abspath(out)
    return os.path.join(os.path.dirname(out), 'changelog', os.path.basename(out).replace('.html', '.json'))


def _save(out, log):
    os.makedirs(os.path.dirname(_log_path(out)), exist_ok=True)
    with open(_log_path(out), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(log, f, ensure_ascii=False, indent=1)
        f.write('\n')


def _committed(out):
    """The date and time of each entry in the log in git HEAD; None outside git."""
    path = _log_path(out)
    try:
        top = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=os.path.dirname(path),
                             capture_output=True, text=True, check=True).stdout.strip()
        rel = os.path.relpath(path, top).replace(os.sep, '/')
        r = subprocess.run(['git', 'show', f'HEAD:{rel}'], cwd=top,
                           capture_output=True, text=True, encoding='utf-8')
    except (OSError, subprocess.CalledProcessError):
        return None
    if r.returncode != 0:                       # the log is not committed yet
        return set()
    return {e['at'] for e in json.loads(r.stdout).get('entries', [])}


def _merge_pending(log, out, version):
    """Merge the entries not yet committed, of this version, into the last one."""
    done = _committed(out)
    if done is None:
        return
    pending = [e for e in log['entries'] if e['at'] not in done and e['version'] == version]
    if len(pending) < 2:
        return
    rows = {}
    for e in pending:
        for aid, label, note in e['changed']:
            if aid in rows:
                pieces = rows[aid][1].split('; ')
                pieces += [x for x in note.split('; ') if x not in pieces]
                rows[aid] = [label, '; '.join(pieces)]
            else:
                rows[aid] = [label, note]
    merged = {'at': pending[-1]['at'], 'version': version,
              'changed': [[aid, label, note] for aid, (label, note) in rows.items()]}
    log['entries'] = [e for e in log['entries'] if not any(e is p for p in pending)] + [merged]


def baseline(page_html, out, version):
    """Save page_html as the confirmed state of `version`. Use once, at confirmation."""
    parts = _stored(_parts(page_html))
    _save(out, {'base': {'version': version, 'parts': parts},
                                  'parts': parts, 'entries': []})


def _note_args():
    """Every --note value, in order."""
    argv, notes = sys.argv[1:], []
    for i, a in enumerate(argv):
        if a.startswith('--note='):
            notes.append(a[len('--note='):].strip())
        elif a == '--note' and i + 1 < len(argv):
            notes.append(argv[i + 1].strip())
    return [n for n in notes if n]


def _notes_for(changed):
    """{anchor id: note} for each changed part, or the parts left without one.

    `--note "BR-05: ..."` is the note for one part (named by its label or id);
    a note without a part name is the note for every part not named.
    """
    general, named = '', {}
    for n in _note_args():
        head, sep, rest = n.partition(': ')
        hit = [aid for aid, label in changed
               if sep and head.strip().lower() in (aid.lower(), label.lower())]
        if hit:
            named[hit[0]] = rest.strip()
        else:
            general = n
    notes = {aid: named.get(aid, general) for aid, _ in changed}
    return notes, [label for aid, label in changed if not notes[aid]]


def _style_check(note):
    sys.path.insert(0, _HERE)
    import srs_style
    for name, pattern, fix in srs_style.load_rules(_PAGE_DIR):   # the product's banned words
        m = re.search(pattern, note, re.I)
        if m:
            sys.exit(f'\nThe note has a banned word — the page was NOT written.\n'
                     f'  {name}: "{m.group(0)}"  ->  {fix}\n')


def apply(page_html, out, token=None):
    """Log a change to a confirmed SRS and mark it on the page.

    Returns the page with the highlights and appendix added. Once
    there is an entry, `token` (the Last Updated placeholder) is replaced by the
    latest entry's date and time, so the two always match.
    """
    global _PAGE_DIR, _INDEX
    _PAGE_DIR = os.path.dirname(os.path.abspath(out))
    _INDEX = os.path.join(_PAGE_DIR, '..', 'index.html')
    page = os.path.basename(out)
    draft, version = _doc_status(page)
    if draft:
        return page_html
    now = _parts(page_html)
    if not os.path.exists(_log_path(out)):
        if '--baseline' not in sys.argv:
            sys.exit(f'\n{page} is confirmed, but its revision log is missing:\n  {_log_path(out)}\n\n'
                     '  If the log should exist, restore it (for example from git) and re-run.\n'
                     '  If this document was only just confirmed, re-run with --baseline to start its log.\n'
                     '  The page was NOT written.\n')
        baseline(page_html, out, version)
        print(f'  changelog: baseline saved for {page}')
        return page_html
    log = json.load(open(_log_path(out), encoding='utf-8'))
    if _drop_glossary(log):
        _save(out, log)
    if log['base']['version'] != version:      # a new version starts from the last state
        log['base'] = {'version': version, 'parts': log['parts']}
        _save(out, log)

    old = log['parts']
    changed = [(aid, now[aid][0]) for aid in now if aid not in old or old[aid][1] != now[aid][1]]
    changed += [(aid, old[aid][0] + ' (removed)') for aid in old if aid not in now]
    if changed:
        notes, missing = _notes_for(changed)
        if missing:
            print('\nThis SRS is confirmed, and these parts changed:', file=sys.stderr)
            for aid, label in changed:
                print('  -', label, '' if notes[aid] else '  (no note)', file=sys.stderr)
            print('\nRe-run with  --note "what changed and why"  for all of them, or one\n'
                  '--note "<part>: what changed"  per part. The page was NOT written.\n',
                  file=sys.stderr)
            sys.exit(1)
        for n in set(notes.values()):
            _style_check(n)
        at = datetime.datetime.now().strftime('%d/%m/%Y, %I:%M %p')
        log['entries'].append({'at': at, 'version': version,
                               'changed': [[aid, label, notes[aid]] for aid, label in changed]})
        _merge_pending(log, out, version)
        log['parts'] = _stored(now)
        _save(out, log)
        print(f'  changelog: {len(changed)} part(s) logged')
    if token and log['entries']:                # Last Updated is the latest entry
        page_html = page_html.replace(token, log['entries'][-1]['at'])
        now = _parts(page_html)
    return _render(page_html, log, version, now)


# ---------------------------------------------------------------- marking the page
def _highlight(raw, base, aid=''):
    """raw with words added since `base` marked, and words removed struck through."""
    images = {}

    def keep(m):
        key = hashlib.sha1(m.group(2).encode()).hexdigest()[:16]
        images[key] = m.group(2)
        return m.group(1) + '#' + key
    new = _TOKEN.findall(_B64.sub(keep, raw))
    old = _TOKEN.findall(base)
    out, in_svg = [], 0
    marked_first = []

    def first():
        """id for the part's first highlight, so the panel can go straight to the change."""
        if marked_first or not aid:
            return ''
        marked_first.append(1)
        return f' id="chg-{aid}"'

    def text_run(tokens, cls, tag):
        """Wrap each run of words between tags; tags pass through unchanged."""
        nonlocal in_svg
        run = []
        for t in tokens + [None]:
            if t is None or t.startswith('<'):
                if run and ''.join(run).strip() and not in_svg:
                    out.append(f'<{tag} class="{cls}"{first()}>' + ''.join(run) + f'</{tag}>')
                elif run:
                    out.append(''.join(run))
                run = []
                if t is not None:
                    if tag == 'mark':                 # removed tags are not put back
                        out.append(t)
                        in_svg += t.startswith('<svg') - t.startswith('</svg')
            else:
                run.append(t)

    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if op == 'equal':
            for t in new[j1:j2]:
                out.append(t)
                if t.startswith('<'):
                    in_svg += t.startswith('<svg') - t.startswith('</svg')
            continue
        if op in ('delete', 'replace'):
            gone = _text(''.join(old[i1:i2]))
            if gone and not in_svg:
                out.append(f'<del class="chg-del"{first()}>{_html.escape(gone)}</del> ')
        if op in ('insert', 'replace'):
            text_run(new[j1:j2], 'chg', 'mark')
    marked = ''.join(out)
    return re.sub(r'(;base64,)#([0-9a-f]{16})', lambda m: m.group(1) + images.get(m.group(2), ''), marked)


_CSS = ('<style id="revCss">mark.chg{background:#FFE9A8;color:inherit;padding:0 1px;border-radius:2px}'
        'del.chg-del{color:#B42318;text-decoration:line-through;text-decoration-color:#B42318}'
        'table.rev td:first-child{width:22%;white-space:nowrap}table.rev td:nth-child(2){width:30%}'
        '.rev-ver{margin:18px 0 6px;font-weight:600;color:var(--ink)}'
        'a.rev-btn{text-decoration:none}'
        '.rev-count{display:inline-block;min-width:18px;margin-left:6px;padding:0 5px;border-radius:9px;'
        'background:#FFF1D6;border:1px solid #F0D49B;color:#7A4B00;font-size:11px;line-height:16px;text-align:center}'
        # Docked like Otus: the panel is a right rail and the page makes room for it.
        ':root{--rev-rail:420px}'
        '#revPanel{position:fixed;top:0;right:0;bottom:0;z-index:90;width:min(var(--rev-rail),100vw);max-height:none;'
        'margin:0;padding:0 20px 28px;border:0;border-left:1px solid #e6e8ec;border-radius:0;overflow:auto;'
        'box-shadow:none;animation:revIn .22s cubic-bezier(.2,.7,.3,1) both}'
        '@keyframes revIn{from{transform:translateX(28px);opacity:0}to{transform:none;opacity:1}}'
        # Panel: the same header as Otus's (toolkit/assistant/otus_panel.py), a legend bar,
        # then a timeline of changes.
        '.rev-head{position:sticky;top:0;z-index:1;display:flex;align-items:center;gap:10px;height:64px;'
        'margin:0 -20px;padding:0 14px 0 16px;background:#f6f7f9;border-bottom:1px solid #e6e8ec}'
        '.rev-ico{display:grid;place-items:center;flex:none;width:40px;height:40px;border-radius:50%;'
        'background:#e9eaf1;color:var(--ink)}.rev-ico svg{width:19px;height:19px}'
        '.rev-title{flex:1;min-width:0}.rev-title b{display:block;font-size:15px;font-weight:600;color:var(--ink)}'
        '.rev-title small{display:block;margin-top:1px;font-size:12.5px;color:var(--muted)}'
        '.rev-x{display:grid;place-items:center;width:34px;height:34px;padding:0;border:0;border-radius:8px;'
        'background:none;color:var(--ink);cursor:pointer}.rev-x svg{width:19px;height:19px}'
        '.rev-x:hover{background:#e9eaf1}'
        '.rev-bar{display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;'
        'margin:0 -20px;padding:10px 20px;border-bottom:1px solid var(--rule)}'
        '.rev-key{display:flex;gap:14px;margin:0;font-size:12px;color:var(--muted)}'
        '.rev-key mark,.rev-key del{margin-right:3px;font-size:12px}'
        '.rev-show{display:flex;align-items:center;gap:8px;font-size:12.5px;color:var(--ink-soft);cursor:pointer}'
        '.rev-show input{appearance:none;-webkit-appearance:none;position:relative;width:30px;height:18px;margin:0;'
        'border-radius:9px;background:#D5D3CD;cursor:pointer;transition:background .15s}'
        '.rev-show input::after{content:"";position:absolute;top:2px;left:2px;width:14px;height:14px;border-radius:50%;'
        'background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.2);transition:transform .15s}'
        '.rev-show input:checked{background:var(--chrome,#454B6B)}.rev-show input:checked::after{transform:translateX(12px)}'
        '.rev-show input:focus-visible{outline:2px solid var(--chrome-soft,#8389B5);outline-offset:2px}'
        '.rev-pver{margin:20px 0 10px;font:600 11px/1 "IBM Plex Mono",monospace;letter-spacing:.08em;'
        'text-transform:uppercase;color:var(--muted)}'
        '.rev-group{position:relative;margin:0 0 6px 5px;padding:0 0 4px 18px;border-left:2px solid var(--rule)}'
        '.rev-at{position:relative;margin:0 0 6px;font-size:12px;color:var(--muted)}'
        '.rev-at::before{content:"";position:absolute;left:-25px;top:3px;width:10px;height:10px;border-radius:50%;'
        'background:#fff;border:2px solid var(--chrome-soft,#8389B5)}'
        '.rev-item{position:relative;display:block;margin:0 0 8px;padding:10px 30px 10px 12px;border:1px solid var(--rule);'
        'border-radius:10px;background:#fff;color:var(--ink);text-decoration:none;transition:border-color .15s,background .15s}'
        '.rev-chev{position:absolute;right:9px;top:50%;margin-top:-9px;color:var(--chrome,#454B6B);'
        'opacity:0;transform:translateX(-3px);transition:opacity .15s,transform .15s}'
        'a.rev-item:hover .rev-chev,a.rev-item:focus-visible .rev-chev{opacity:1;transform:none}'
        'a.rev-item:hover{border-color:var(--chrome-soft,#8389B5);background:#FAFAFC}'
        '.rev-item b{display:block;font-size:13px;font-weight:600;color:var(--chrome,#454B6B)}'
        '.rev-item span{display:block;margin-top:3px;font-size:12.8px;line-height:1.5;color:var(--ink-soft)}'
        '.rev-points{margin:0;padding-left:18px}.rev-points li+li{margin-top:2px}'
        'body.rev-docked{margin-right:var(--rev-rail)}'
        'body.rev-docked .toc-bar,body.rev-docked .lightbox{right:var(--rev-rail)}'
        'body.rev-docked .gloss-fab,body.rev-docked .zoom-ctl{right:calc(var(--rev-rail) + 18px)}'
        # With Otus docked too, the two rails sit side by side.
        'body.ai-docked #revPanel{right:var(--ai-rail,440px)}'
        'body.ai-docked.rev-docked{margin-right:calc(var(--ai-rail,440px) + var(--rev-rail))}'
        'body.ai-docked.rev-docked .toc-bar,body.ai-docked.rev-docked .lightbox{right:calc(var(--ai-rail,440px) + var(--rev-rail))}'
        'body.ai-docked.rev-docked .gloss-fab,body.ai-docked.rev-docked .zoom-ctl{right:calc(var(--ai-rail,440px) + var(--rev-rail) + 18px)}'
        # Too narrow to share: the panel overlays the page instead.
        '@media (max-width:900px){body.rev-docked,body.ai-docked.rev-docked{margin-right:0}'
        'body.rev-docked .toc-bar,body.rev-docked .lightbox{right:0}body.ai-docked #revPanel{right:0}}'
        '@media screen{#changelog,.toc a[href="#changelog"]{display:none}}'
        # A printed or exported SRS has no revision history: no appendix, no panel,
        # and no change marks even when Show on page is on.
        '@media print{#revPanel,.rev-btn,#changelog,.toc a[href="#changelog"],del.chg-del{display:none!important}'
        'mark.chg{background:none!important;padding:0!important}body.rev-docked{margin-right:0}}'
        '.rev-hidden del.chg-del:not(.chg-key){display:none}'
        '.rev-hidden mark.chg:not(.chg-key){background:none;padding:0}'
        '@keyframes revFlash{0%,40%{box-shadow:0 0 0 3px #F0D49B;background-color:#FFF8E8}100%{box-shadow:0 0 0 3px transparent}}'
        '.rev-flash{animation:revFlash 2.2s ease-out;border-radius:4px}'
        '</style>')


# The chevron the document's carousel buttons use, so the panel matches the page.
_CHEVRON = ('<svg class="rev-chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>')


def _note_html(note):
    """A note; one made of several points ("a; b") is a bullet list."""
    points = [x for x in note.split('; ') if x]
    if len(points) < 2:
        return _html.escape(note)
    return '<ul class="rev-points">' + ''.join(f'<li>{_html.escape(x)}</li>' for x in points) + '</ul>'


def _changes(entry):
    """(anchor id, label, note) for each part an entry changed."""
    return [(c[0], c[1], c[2] if len(c) > 2 else entry.get('note', '')) for c in entry['changed']]


def _render(page_html, log, version, now):
    entries = log['entries']
    if not entries:
        return page_html
    # Parts changed in the current version, with their latest entry.
    latest = {}
    for n, e in enumerate(entries, 1):
        if e['version'] == version:
            for aid, *_ in e['changed']:
                if aid in now:
                    latest[aid] = (n, e['at'].split(',')[0])

    # Highlight from the end of the page back, so earlier positions hold.
    base = log['base']['parts']
    for aid in sorted(latest, key=lambda a: now[a][2], reverse=True):
        _, stored, start, stop = now[aid]
        raw = page_html[start:stop]
        if aid not in base or _NON_CONTENT.search(raw) or base[aid][1] == stored:
            continue
        page_html = page_html[:start] + _highlight(raw, base[aid][1], aid) + page_html[stop:]

    rows, current = [], None
    for n in range(len(entries), 0, -1):
        e = entries[n - 1]
        if e['version'] != current:
            if rows:
                rows.append('</tbody></table></div>')
            current = e['version']
            rows.append(f'<p class="rev-ver">{_html.escape(current)}</p><div style="overflow-x:auto">'
                        '<table class="sub rev"><thead><tr><th>Date</th><th>Changed</th><th>Note</th></tr></thead><tbody>')
        for k, (aid, label, note) in enumerate(_changes(e)):
            part = (f'<a href="#{aid}">{_html.escape(label)}</a>' if aid in now
                    else _html.escape(label))
            rid = f' id="chg-{n}"' if k == 0 else ''
            rows.append(f'<tr{rid}><td>{_html.escape(e["at"])}</td><td>{part}</td>'
                        f'<td>{_note_html(note)}</td></tr>')
    rows.append('</tbody></table></div>')
    # On screen the side panel holds the history; the appendix is for print and PDF only.
    appendix = ('<section class="sec" id="changelog"><h2><span class="num">A</span>Revision history</h2>'
                '<p class="body">Every change since this document was confirmed, newest first. '
                'In the current version, added or changed words '
                'are <mark class="chg chg-key">highlighted</mark>, and removed words are '
                '<del class="chg-del chg-key">struck through</del>.</p>'
                + ''.join(rows) + '</section>')
    end = _content_end(page_html) + len('</section>')
    page_html = page_html[:end] + '\n' + appendix + page_html[end:]
    page_html = page_html.replace('</nav>', '<a href="#changelog"><span class="k">A</span>Revision history</a></nav>', 1)
    # A button under Glossary that opens a summary: each entry links to the parts it changed.
    count = sum(len(e['changed']) for e in entries if e['version'] == version)
    pill = (f'<span class="rev-count" title="{count} change(s) in {_html.escape(version)}">{count}</span>'
            if count else '')
    button = (f'<button type="button" class="gloss-btn rev-btn" id="revBtn" data-ver="{_html.escape(version)}" data-count="{count}" aria-expanded="false" '
              'aria-controls="revPanel"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
              'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
              '<path d="M3.5 12a8.5 8.5 0 1 0 2.5-6"/><path d="M3.5 4v4.5H8"/><path d="M12 7.5V12l3 2"/></svg>'
              f'<span>Revision history</span>{pill}</button>')
    # The panel: a header, a bar with the legend and the switch, then a timeline.
    items, current, group = [], None, False
    for n in range(len(entries), 0, -1):
        e = entries[n - 1]
        if e['version'] != current:
            if group:
                items.append('</div>')
                group = False
            current = e['version']
            items.append(f'<p class="rev-pver">{_html.escape(current)}</p>')
        if group:
            items.append('</div>')
        items.append(f'<div class="rev-group"><p class="rev-at">{_html.escape(e["at"])}</p>')
        group = True
        for aid, label, note in _changes(e):
            body = f'<b>{_html.escape(label)}</b><span>{_note_html(note)}</span>'
            items.append(f'<a class="rev-item" href="#{aid}">{body}{_CHEVRON}</a>' if aid in now
                         else f'<div class="rev-item">{body}</div>')
    if group:
        items.append('</div>')
    noun = 'change' if count == 1 else 'changes'
    panel = ('<aside class="gloss-panel rev-panel" id="revPanel" aria-label="Revision history" hidden>'
             '<div class="rev-head"><span class="rev-ico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
             'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
             '<path d="M3.5 12a8.5 8.5 0 1 0 2.5-6"/><path d="M3.5 4v4.5H8"/><path d="M12 7.5V12l3 2"/></svg></span>'
             f'<div class="rev-title"><b>Revision history</b><small>{count} {noun} in {_html.escape(version)}</small></div>'
             '<button type="button" class="rev-x" id="revX" aria-label="Close revision history" title="Close panel">'
             '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M15 3v18"/><path d="m8 9 3 3-3 3"/></svg></button></div>'
             '<div class="rev-bar"><p class="rev-key"><span><mark class="chg chg-key">Aa</mark> Added or changed</span>'
             '<span><del class="chg-del chg-key">Aa</del> Removed</span></p>'
             '<label class="rev-show"><span>Show on page</span><input type="checkbox" role="switch" id="revShow" checked></label></div>'
             + ''.join(items) + '</aside>')
    page_html = page_html.replace('<div class="gloss-panel" id="glossPanel"', button + '\n  <div class="gloss-panel" id="glossPanel"', 1)
    page_html = page_html.replace('</body>', panel + _JS + '</body>', 1)
    return page_html.replace('</head>', _CSS + '</head>', 1)


_JS = '''<script>
(function(){
  var b=document.getElementById('revBtn'),p=document.getElementById('revPanel');
  if(!b||!p)return;
  function set(open){b.setAttribute('aria-expanded',open?'true':'false');p.hidden=!open;
    document.body.classList.toggle('rev-docked',open);}   /* the page makes room, like Otus docked */
  document.getElementById('revX').addEventListener('click',function(){set(false);b.focus();});
  /* Show changes: this reader's choice only, remembered per page and version. */
  var sw=document.getElementById('revShow'),key='srs.revhide:'+location.pathname+':'+(b.getAttribute('data-ver')||'');
  function show(on){document.documentElement.classList.toggle('rev-hidden',!on);sw.checked=on;}
  try{show(localStorage.getItem(key)!=='1');}catch(e){show(true);}
  sw.addEventListener('change',function(){show(sw.checked);try{sw.checked?localStorage.removeItem(key):localStorage.setItem(key,'1');}catch(e){}});
  /* Inside the docs hub the panel opens at the window's right edge, like Otus:
     the hub shows it, and sends clicks and the switch back here. */
  var hub=false;try{hub=window.self!==window.top;}catch(_){hub=true;}
  var css=document.getElementById('revCss');
  if(hub){
    /* The hub header has the button and the panel: hand the history over. */
    b.style.display='none';
    parent.postMessage({sentritecRev:'avail',html:p.innerHTML,css:css?css.textContent:'',show:sw.checked,
                        count:+(b.getAttribute('data-count')||0)},'*');
  }
  b.addEventListener('click',function(e){e.stopPropagation();set(p.hidden);});
  window.addEventListener('message',function(e){
    var d=e.data;if(!d||e.source!==parent)return;
    if(d.sentritecRevGo){var t=document.getElementById(d.sentritecRevGo);if(t)go(t);}
    if(typeof d.sentritecRevShow==='boolean'){show(d.sentritecRevShow);
      try{d.sentritecRevShow?localStorage.removeItem(key):localStorage.setItem(key,'1');}catch(_){}}
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!p.hidden){set(false);b.focus();}});
  /* Go to a changed part. Screenshots above it load lazily and would push it
     away after the jump, so load them first and settle the position again. */
  function go(t){
    /* The first highlighted change in the part, not the part's heading. */
    var hit=document.getElementById('chg-'+t.id);
    var box=hit?(hit.closest('tr,li,p,dd,figcaption')||hit):(t.closest('tr,.entity,figure,h2,h3,h4')||t);
    var bar=document.getElementById('toc-bar'),off=Math.max((bar&&bar.offsetHeight||0)+24,window.innerHeight*0.3);
    function place(){window.scrollTo(0,box.getBoundingClientRect().top+window.scrollY-off);}
    var imgs=[].slice.call(document.images).filter(function(i){
      return i.compareDocumentPosition(box)&Node.DOCUMENT_POSITION_FOLLOWING;});
    imgs.forEach(function(i){i.loading='eager';});
    place();
    var left=imgs.filter(function(i){return !i.complete;});
    left.forEach(function(i){i.addEventListener('load',place,{once:true});});
    setTimeout(place,400);setTimeout(place,1200);
    box.classList.remove('rev-flash');void box.offsetWidth;box.classList.add('rev-flash');
  }
  document.addEventListener('click',function(e){
    var a=e.target.closest('#revPanel a[href^="#"],#changelog a[href^="#"]');
    if(!a)return;
    var t=document.getElementById(a.getAttribute('href').slice(1));
    if(!t)return;
    e.preventDefault();
    if(window.innerWidth<=900)set(false);   /* the panel overlays narrow screens, so get it out of the way */
    try{history.replaceState(null,'',a.getAttribute('href'));}catch(_){}
    go(t);
  });
})();
</script>'''
