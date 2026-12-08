#!/usr/bin/env python3
"""
Split a long guide into an overview page and one sub-page per task group.

    python toolkit/user-guide/split_guide.py products/<product>/user-guide <slug>

Each `## ` task group of src/<slug>.md becomes src/<group-slug>.md, a sub-page
with `parent: <slug>`: the group's tasks,
each heading one level up (a task becomes `##`), and the guide's `permission:`.
src/<slug>.md becomes the overview: the guide's opening and a list of its
sub-pages. Links are rewritten wherever they point: inside the guide, and in
every other guide that links to one of its tasks. The sub-pages are added to
the product's docs hub under the guide. The text itself is moved, never
rewritten; read the result, then build.
"""
import re
import sys
from pathlib import Path


def slugify(text):
    return re.sub(r'[^a-z0-9]+', '-', re.sub(r'\*|`', '', text).lower()).strip('-')


def split_sections(body):
    """[(heading or None, lines)] at each top-level `## ` line outside code."""
    out, cur, fence = [(None, [])], None, False
    for line in body:
        if line.lstrip().startswith('```'):
            fence = not fence
        if not fence and line.startswith('## '):
            out.append((line[3:].strip(), []))
            continue
        out[-1][1].append(line)
    return out


def promote(lines):
    """Every heading one level up: ### -> ##, #### -> ### (indented too)."""
    out, fence = [], False
    for line in lines:
        if line.lstrip().startswith('```'):
            fence = not fence
        m = None if fence else re.match(r'^(\s*)(#{3,4})(\s.*)$', line)
        out.append(f'{m.group(1)}{m.group(2)[1:]}{m.group(3)}' if m else line)
    return out


def headings(lines):
    return [slugify(m.group(1)) for line in lines
            if (m := re.match(r'^\s*#{2,4}\s+(.*)$', line))]


def task_titles(lines):
    return [line[3:].strip() for line in lines if line.startswith('### ')]


def sentence(tasks):
    """'Add a door' -> 'Add a door.'; several -> 'A, b and c.'"""
    words = [t[0].lower() + t[1:] for t in tasks]
    text = words[0] if len(words) == 1 else ', '.join(words[:-1]) + ' and ' + words[-1]
    return text[0].upper() + text[1:] + '.'


def main():
    guide_dir, slug = Path(sys.argv[1]), sys.argv[2]
    src = guide_dir / 'src' / f'{slug}.md'
    text = src.read_text(encoding='utf-8')
    _, front, body = text.split('---', 2)
    meta = dict(l.split(':', 1) for l in front.strip().split('\n') if ':' in l)
    meta = {k.strip(): v.strip() for k, v in meta.items()}
    sections = split_sections(body.strip('\n').split('\n'))
    intro = sections[0][1]
    groups = sections[1:]
    if len(groups) < 2:
        sys.exit(f'{slug} has fewer than two task groups; keep it one page.')

    # Which page each heading's anchor lives on after the split.
    where = {}
    pages = []
    for order, (title, lines) in enumerate(groups, 1):
        child = slugify(title)
        for h in headings(lines):
            where.setdefault(h, child)
        pages.append((child, title, lines, order))

    def relink(lines, here):
        """Point #anchor and <slug>.html#anchor links at the page that has them."""
        def fix(m):
            page, anchor = m.group(1), m.group(2)
            if page in ('', f'{slug}.html') and anchor in where:
                target = where[anchor]
                return f'](#{anchor})' if target == here else f']({target}.html#{anchor})'
            return m.group(0)
        return [re.sub(r'\]\(([a-z0-9-]*(?:\.html)?)#([a-z0-9-]+)\)', fix, l) for l in lines]

    for child, title, lines, order in pages:
        tasks = task_titles(lines)
        head = ['---', f'title: {title}', f'portal: {meta["portal"]}', f'section: {meta["section"]}',
                f'parent: {slug}', f'order: {order}', f'summary: {sentence(tasks) if tasks else title + "."}'] + (
                [f'permission: {meta["permission"]}'] if meta.get('permission') else []) + [
                '---', '']
        page = head + relink(promote(lines), child)
        (guide_dir / 'src' / f'{child}.md').write_text('\n'.join(page).rstrip() + '\n', encoding='utf-8')
        print(f'wrote src/{child}.md ({len(tasks)} tasks)')

    listing = ['## The pages in this guide', '']
    for child, title, lines, _ in pages:
        tasks = task_titles(lines)
        listing.append(f'- [{title}]({child}.html): ' + ' · '.join(tasks) if tasks else f'- [{title}]({child}.html)')
    overview = (['---'] + front.strip('\n').split('\n') + ['---']
                + relink(intro, slug) + listing)
    src.write_text('\n'.join(overview).rstrip() + '\n', encoding='utf-8')
    print(f'wrote src/{slug}.md (the overview)')
    if any(l.startswith('> **Important:** Prerequisites') for l in intro):
        print('\nThe overview has a "Prerequisites:" box. Move anything only one task needs into')
        print("that task's own box, so a reader who lands on the sub-page sees it.\n")

    # Links from the other guides.
    for other in (guide_dir / 'src').glob('*.md'):
        if other.stem in [p[0] for p in pages] or other.stem == slug:
            continue
        t = other.read_text(encoding='utf-8')
        new = re.sub(rf'\]\({re.escape(slug)}\.html#([a-z0-9-]+)\)',
                     lambda m: f']({where.get(m.group(1), slug)}.html#{m.group(1)})', t)
        if new != t:
            other.write_text(new, encoding='utf-8')
            print(f'relinked src/{other.name}')

    # The docs hub: the sub-pages under the guide.
    hub = guide_dir.parent / 'index.html'
    if hub.exists():
        h = hub.read_text(encoding='utf-8')
        anchor = f"file: 'user-guide/{slug}.html',"
        if anchor in h and f"parent: 'user-guide/{slug}.html'" not in h:
            start = h.index(anchor)
            end = h.index('\n      },', start) + len('\n      },')
            category = re.search(r"category: '([^']*)'", h[h.rfind('{', 0, start):start]).group(1)
            def js(value):
                """A value inside a single-quoted JavaScript string."""
                return value.replace('\\', '\\\\').replace("'", "\\'")
            entries = ''.join(
                "\n      {\n        folder: 'user-guide',\n"
                f"        category: '{js(category)}',\n"
                f"        parent: 'user-guide/{slug}.html',\n"
                f"        file: 'user-guide/{child}.html',\n"
                f"        label: '{js(title)}',\n        draft: true,\n"
                f"        description: '{js(sentence(task_titles(lines)) if task_titles(lines) else title)}',\n      }},"
                for child, title, lines, _ in pages)
            hub.write_text(h[:end] + entries + h[end:], encoding='utf-8')
            print(f'added {len(pages)} sub-pages to {hub.name}')


if __name__ == '__main__':
    main()
