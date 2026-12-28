#!/usr/bin/env python3
"""Build the course web pages from the lecture notes, exercises and labs.

    python3 tools/build_site.py            # write index.html and one page per chapter
    python3 tools/build_site.py --check    # build everything in memory, report problems, write nothing

The pages are generated; edit the sources and run this again:

    calculus-N/lectures/*.md         the notes (one section per file in Calculus I and II,
                                     one chapter per file in Calculus III)
    calculus-N/exercises/*.md        problems and their solutions, paired by number
    calculus-N/worked_examples/*.md  the exam-review pages
    calculus-N/labs/*_solution.ipynb the Python labs (their output is kept by tools/run_labs.py)
    figures/*.svg                    drawn by tools/make_figures.py
    tools/site_data.py               chapter titles, introductions, which lab goes where
    assets/                          the stylesheet, the page script, KaTeX
    assets/social-card.jpg           the picture a link preview shows when the home page is shared

Needs:  pip install markdown-it-py beautifulsoup4
"""
from __future__ import annotations

import glob
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bs4 import BeautifulSoup, NavigableString, Tag  # noqa: E402
from markdown_it import MarkdownIt  # noqa: E402
from markdown_it.token import Token  # noqa: E402

import github_math  # noqa: E402
import site_data as SD  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = f'https://github.com/{SD.REPO}'
COLAB = f'https://colab.research.google.com/github/{SD.REPO}/blob/{SD.BRANCH}'
PROBLEMS: list[str] = []          # what --check reports


def warn(msg: str) -> None:
    PROBLEMS.append(msg)


def read(*parts: str) -> str:
    with open(os.path.join(ROOT, *parts), encoding='utf-8') as fh:
        return fh.read()


esc = html.escape

# =============================================================================
# Markdown -> HTML
# =============================================================================

MD = MarkdownIt('commonmark', {'typographer': True, 'html': False}).enable(['table', 'strikethrough', 'smartquotes'])


def _math_tokens(tokens: list[Token]) -> None:
    """Turn the two GitHub forms of mathematics into elements that KaTeX will fill:
    a fenced ```math block is a displayed formula, and a code span written $`...`$ is an inline one."""
    for tok in tokens:
        if tok.type == 'fence' and tok.info.strip() == 'math':
            tok.type = 'html_block'
            tok.content = f'<div class="eq"><div class="tex display">{esc(tok.content.strip(), quote=False)}</div></div>\n'
        elif tok.type == 'inline' and tok.children:
            kids, out, i = tok.children, [], 0
            while i < len(kids):
                kid = kids[i]
                if (kid.type == 'code_inline' and out and out[-1].type == 'text' and out[-1].content.endswith('$')
                        and i + 1 < len(kids) and kids[i + 1].type == 'text' and kids[i + 1].content.startswith('$')):
                    out[-1].content = out[-1].content[:-1]
                    kids[i + 1].content = kids[i + 1].content[1:]
                    span = Token('html_inline', '', 0)
                    span.content = f'<span class="tex">{esc(kid.content, quote=False)}</span>'
                    out.append(span)
                else:
                    out.append(kid)
                i += 1
            tok.children = out


def md_html(text: str) -> str:
    tokens = MD.parse(text)
    _math_tokens(tokens)
    return MD.renderer.render(tokens, MD.options, {})


def md_inline(text: str) -> str:
    """One line of Markdown (a heading, a title) as inline HTML."""
    out = md_html(text).strip()
    if out.startswith('<p>') and out.endswith('</p>'):
        out = out[3:-4]
    return out


def soup_of(markup: str) -> BeautifulSoup:
    return BeautifulSoup(markup, 'html.parser')


def text_of(markup: str) -> str:
    """Plain text of a piece of inline HTML, with formulas left as their TeX."""
    return soup_of(markup).get_text()


def slug(text: str) -> str:
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')


# ---------- tidying the HTML that Markdown produced ----------

PART_RE = re.compile(r'^\s*\(([a-z]|[ivx]+|\d+)\)\s')


def new_tag(soup: BeautifulSoup, name: str, cls: str | None = None, **attrs) -> Tag:
    tag = soup.new_tag(name)
    if cls:
        tag['class'] = cls.split()
    for k, v in attrs.items():
        tag[k.replace('_', '-')] = v
    return tag


def significant(node) -> list:
    return [c for c in node.children if not (isinstance(c, NavigableString) and not c.strip())]


def box_kind(label: str) -> str:
    for kind, words in SD.BOX_KINDS:
        if any(w.lower() in label.lower() for w in words):
            return kind
    return ''


def polish(soup: BeautifulSoup, figures: bool = True) -> None:
    """Rewrite plain Markdown output into the elements the stylesheet knows."""
    # a formula alone in its paragraph, written in display style, is a displayed formula
    for p in soup.find_all('p'):
        kids = significant(p)
        if len(kids) == 1 and isinstance(kids[0], Tag) and 'tex' in (kids[0].get('class') or []):
            tex = kids[0].get_text()
            if tex.lstrip().startswith('\\displaystyle'):
                eq = new_tag(soup, 'div', 'eq')
                inner = new_tag(soup, 'div', 'tex display')
                inner.string = tex.lstrip()[len('\\displaystyle'):].strip()
                eq.append(inner)
                p.replace_with(eq)

    # blockquote -> callout box, labelled by its bold lead-in
    for bq in soup.find_all('blockquote'):
        bq.name = 'div'
        label, kind = 'Note', ''
        first = bq.find('p')
        lead = first.find('strong') if first else None
        if lead and significant(first) and significant(first)[0] is lead:
            label = lead.get_text().strip().rstrip(':.').strip()
            kind = box_kind(label)
            named = re.match(r'^([^()]+?)\s*\((.+)\)$', label)        # "Theorem (Fubini)" -> "Theorem · Fubini"
            if named:
                label = f'{named.group(1)} · {named.group(2)}'
            lead.extract()
            if first.contents and isinstance(first.contents[0], NavigableString):
                first.contents[0].replace_with(first.contents[0].lstrip(' :'))
            if not first.get_text().strip() and not first.find(True):
                first.decompose()
        bq['class'] = ['box'] + ([kind] if kind else [])
        tag = new_tag(soup, 'span', 'tag')
        tag.string = label
        bq.insert(0, tag)

    # tables scroll sideways on a narrow screen instead of breaking the page
    for table in soup.find_all('table'):
        table['class'] = ['zoo']
        wrap = new_tag(soup, 'div', 'tablewrap')
        table.replace_with(wrap)
        wrap.append(table)

    # code listings
    for pre in soup.find_all('pre'):
        code = pre.find('code')
        if not code or pre.find_parent(class_='code'):
            continue
        lang = next((c[9:] for c in (code.get('class') or []) if c.startswith('language-')), '')
        del code['class']
        block = new_tag(soup, 'div', 'code')
        bar = new_tag(soup, 'div', 'code-bar')
        name = new_tag(soup, 'span', 'fname')
        name.append(new_tag(soup, 'b'))
        name.b.string = lang or 'text'
        btn = new_tag(soup, 'button', 'copy', type='button')
        btn.string = 'Copy'
        bar.append(name)
        bar.append(btn)
        pre.replace_with(block)
        block.append(bar)
        block.append(pre)

    # a picture followed by its "Figure." line -> a captioned figure on a board
    if figures:
        for img in soup.find_all('img'):
            src = img.get('src', '')
            if not src.endswith('.svg') or '/figures/' not in '/' + src:
                continue
            name = os.path.basename(src)[:-4]
            holder = img.parent if img.parent.name == 'p' and len(significant(img.parent)) == 1 else None
            fig = new_tag(soup, 'figure', data_live=name)
            board = new_tag(soup, 'div', 'board plot wide', data_fig=name)
            fig.append(board)
            target = holder or img
            cap = target.find_next_sibling()
            if cap is not None and cap.name == 'p':
                kids = significant(cap)
                if len(kids) == 1 and isinstance(kids[0], Tag) and kids[0].name == 'em' and kids[0].get_text().startswith('Figure.'):
                    caption = new_tag(soup, 'figcaption')
                    em = kids[0]
                    if em.contents and isinstance(em.contents[0], NavigableString):
                        em.contents[0].replace_with(re.sub(r'^Figure\.\s*', '', str(em.contents[0])))
                    for child in list(em.contents):
                        caption.append(child.extract())
                    fig.append(caption)
                    cap.decompose()
            target.replace_with(fig)

    # a list that Markdown split around a displayed formula is one list again
    for lst in soup.find_all(['ol', 'ul']):
        if lst.parent is None:
            continue
        while True:
            between, nxt = [], lst.next_sibling
            while nxt is not None and ((isinstance(nxt, NavigableString) and not nxt.strip())
                                       or (isinstance(nxt, Tag) and 'eq' in (nxt.get('class') or []))):
                between.append(nxt)
                nxt = nxt.next_sibling
            if not (isinstance(nxt, Tag) and nxt.name == lst.name and any(isinstance(b, Tag) for b in between)):
                break
            items = lst.find_all('li', recursive=False)
            if lst.name == 'ol':
                start = int(lst.get('start', 1))
                if int(nxt.get('start', 1)) != start + len(items):
                    break
            last = items[-1]
            for node in between:
                last.append(node.extract())
            for li in nxt.find_all('li', recursive=False):
                lst.append(li.extract())
            nxt.decompose()

    # lists of lettered parts, (a) (b) (c), carry their own labels: no bullets
    for ul in soup.find_all('ul'):
        items = ul.find_all('li', recursive=False)
        if items and all(PART_RE.match(li.get_text()) for li in items):
            ul['class'] = ['parts']

    # a parenthetical remark set wholly in italics reads as an aside
    for p in soup.find_all('p'):
        kids = significant(p)
        if len(kids) == 1 and isinstance(kids[0], Tag) and kids[0].name == 'em' and kids[0].get_text().startswith('('):
            p['class'] = ['aside']


def fragment(md_text: str, figures: bool = True) -> BeautifulSoup:
    soup = soup_of(md_html(md_text))
    polish(soup, figures)
    return soup


# =============================================================================
# Figures
# =============================================================================

_SVG: dict[str, str] = {}


def inline_svg(name: str, suffix: str = '', decorative: bool = False) -> str:
    """A drawn figure as inline SVG: styled by the page, and able to draw itself in."""
    if name not in _SVG:
        path = os.path.join(ROOT, 'figures', name + '.svg')
        if not os.path.exists(path):
            warn(f'figure not found: figures/{name}.svg')
            _SVG[name] = ''
        else:
            svg = read('figures', name + '.svg')
            svg = re.sub(r'<style>.*?</style>', '', svg, flags=re.S)
            svg = re.sub(r'\s(width|height)="[\d.]+"', '', svg, count=2)
            _SVG[name] = svg.strip()
    svg = _SVG[name]
    if suffix:
        svg = re.sub(r'\bid="([^"]+)"', lambda m: f'id="{m.group(1)}{suffix}"', svg)
        svg = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}{suffix})', svg)
    if decorative:
        svg = re.sub(r'<title>.*?</title>', '', svg, count=1, flags=re.S)
        svg = svg.replace('role="img"', 'aria-hidden="true"', 1)
    return svg


def place_figures(markup: str) -> str:
    """Fill each empty board with its drawing (done on the final text, so the SVG is not re-parsed)."""
    def fill(m):
        return m.group(0)[:-6] + inline_svg(m.group(1)) + '</div>'
    return re.sub(r'<div class="board plot wide" data-fig="([^"]+)"></div>', fill, markup)


# =============================================================================
# Lectures
# =============================================================================

META_RE = re.compile(r'^\*\*(Course|Author|License|Repository):\*\*')


def strip_front(text: str) -> tuple[str, str]:
    """Split a lecture file into its title line and its body, dropping the course/author/licence lines."""
    lines = text.split('\n')
    title = ''
    i = 0
    while i < len(lines) and not lines[i].strip():
        i += 1
    if i < len(lines) and lines[i].startswith('# '):
        title = lines[i][2:].strip()
        i += 1
    body = [ln for ln in lines[i:] if not META_RE.match(ln)]
    return title, '\n'.join(body)


def restructure(soup: BeautifulSoup, sid: str, top: int) -> None:
    """Headings of a lecture section: `top`-level ones become sub-headings, the next level
    become example blocks or minor headings; rules between them are dropped."""
    for hr in soup.find_all('hr'):
        hr.decompose()
    sub, minor = f'h{top}', f'h{top + 1}'
    for h in soup.find_all(sub):
        h.name = 'h3'
        h['class'] = ['sub']
        first = h.contents[0] if h.contents else None
        m = re.match(r'^(\d+)\.\s+', str(first)) if isinstance(first, NavigableString) else None
        if m:
            first.replace_with(str(first)[m.end():])
            num = new_tag(soup, 'span', 'n')
            num.string = m.group(1)
            h.insert(0, num)
            h['id'] = f'{sid}-{m.group(1)}'
    for h in soup.find_all(minor):
        h.name = 'h4'
        first = h.contents[0] if h.contents else None
        m = re.match(r'^(Example(?:\s+\d+)?)\s*[:.]?\s*', str(first)) if isinstance(first, NavigableString) else None
        if m:
            first.replace_with(str(first)[m.end():])
            num = new_tag(soup, 'span', 'n')
            num.string = m.group(1)
            h.insert(0, num)
            # the example runs to the next heading
            block = new_tag(soup, 'div', 'ex')
            node = h.next_sibling
            h.replace_with(block)
            block.append(h)
            while node is not None and not (isinstance(node, Tag) and node.name in ('h3', 'h4', sub, minor)):
                nxt = node.next_sibling
                block.append(node.extract())
                node = nxt


def apply_boxes(soup: BeautifulSoup, filename: str, sec: str = '') -> None:
    """Set off the statements listed in site_data.BOXES."""
    for (fname, needle), (kind, label, count) in SD.BOXES.items():
        if fname != filename:
            continue
        if needle.startswith('§'):          # the opening of a section rather than a heading inside it
            if needle[1:] != sec:
                continue
            head = None
            node = next((c for c in soup.children if isinstance(c, Tag) and c.name != 'hr'), None)
        else:
            head = next((h for h in soup.find_all(['h2', 'h3', 'h4']) if needle in h.get_text()), None)
            if head is None:
                if not sec:
                    warn(f'box: no heading containing {needle!r} in {filename}')
                continue
            node = head.next_sibling
        box = new_tag(soup, 'div', 'box' + (f' {kind}' if kind else ''))
        tag = new_tag(soup, 'span', 'tag')
        tag.string = label
        box.append(tag)
        anchor, taken = node, 0
        if anchor is not None:
            anchor.insert_before(box)
        while node is not None and taken < count:
            nxt = node.next_sibling
            if isinstance(node, Tag):
                if node.name in ('h2', 'h3', 'h4', 'hr') or node.find('img'):
                    break
                taken += 1
            box.append(node.extract())
            node = nxt
        if taken < count:
            warn(f'box: only {taken} of {count} blocks for {needle!r} in {filename}')


def figures_in(soup: BeautifulSoup) -> list[tuple[str, str]]:
    """(name, caption html) of each figure in a piece of a page."""
    out = []
    for fig in soup.find_all('figure'):
        if fig.get('data-live'):
            cap = fig.find('figcaption')
            out.append((fig['data-live'], cap.decode_contents() if cap else ''))
    return out


def lecture_sections(course: dict, ch: dict) -> list[dict]:
    """The sections of one chapter: [{'sec': '1.3', 'id': 's1-3', 'title': html, 'body': html, 'file': path}]."""
    folder = os.path.join(course['dir'], 'lectures')
    files = sorted(glob.glob(os.path.join(ROOT, folder, f'ch{ch["no"]:02d}_*.md')))
    out = []
    if course['key'] == 'calc3':
        for path in files:
            name = os.path.basename(path)
            _, body = strip_front(open(path, encoding='utf-8').read())
            parts = re.split(r'(?m)^## +', body)
            if parts[0].strip(' \n-'):
                warn(f'{name}: text before the first section is not shown')
            for part in parts[1:]:
                head, _, rest = part.partition('\n')
                m = re.match(r'^(\d+\.\d+)\s+(.*)$', head.strip())
                if not m:
                    warn(f'{name}: section heading without a number: {head[:50]}')
                    continue
                sec, sid = m.group(1), 's' + m.group(1).replace('.', '-')
                soup = soup_of(md_html(rest))
                apply_boxes(soup, name, sec)
                polish(soup)
                restructure(soup, sid, 3)
                out.append({'sec': sec, 'id': sid, 'title': md_inline(m.group(2)), 'body': str(soup), 'file': f'{folder}/{name}',
                            'figs': figures_in(soup)})
        return out
    for path in files:
        name = os.path.basename(path)
        title, body = strip_front(open(path, encoding='utf-8').read())
        m = re.search(r'Section (\d+\.\d+)\)?:\s*(.*)$', title)
        if not m:
            warn(f'{name}: cannot read the section number from its title')
            continue
        sec, sid = m.group(1), 's' + m.group(1).replace('.', '-')
        soup = soup_of(md_html(body))
        apply_boxes(soup, name, '')
        polish(soup)
        restructure(soup, sid, 2)
        out.append({'sec': sec, 'id': sid, 'title': md_inline(m.group(2)), 'body': str(soup), 'file': f'{folder}/{name}',
                    'own': sec.split('.')[0] == str(ch['no']), 'figs': figures_in(soup)})
    # a supplement borrowed from another chapter (5.8 inside chapter 8) goes last, as in the exercises
    out.sort(key=lambda s: (not s['own'], [int(x) for x in s['sec'].split('.')]))
    return out


# =============================================================================
# Exercises
# =============================================================================

NUM_RE = re.compile(r'^(\d+)\.(?:[ \t]+|$)')


def numbered_items(lines: list[str]) -> list[tuple[int, str]]:
    """Split text into its top-level numbered items; each item's text is de-indented."""
    items, cur, width = [], None, 0
    for line in lines:
        m = NUM_RE.match(line)
        if m:
            cur = [line[m.end():]]
            width = len(m.group(0)) if line[m.end():] else len(m.group(1)) + 2
            items.append((int(m.group(1)), cur))
            continue
        if cur is None:
            continue
        lead = len(line) - len(line.lstrip(' '))
        cur.append(line[min(lead, width):] if lead >= 3 else line)
    return [(n, '\n'.join(body).strip('\n')) for n, body in items]


SOL_RE = re.compile(r'^#{2,4}[ \t]+Exercise[ \t]+(\d+)[ \t]*$')


def solution_items(lines: list[str]) -> list[tuple[int, str]]:
    """Split a solutions file into its solutions.

    Each solution starts at a heading of its own, `### Exercise 7`, and runs to the next heading of any kind (the
    section headings that group the solutions belong to none of them).  A file with no such headings is in the
    older form, one numbered item for each solution, and is read as a numbered list.
    """
    if not any(SOL_RE.match(line) for line in lines):
        return numbered_items(lines)
    items, cur, fenced = [], None, False
    for line in lines:
        if line.startswith('```'):
            fenced = not fenced
        elif not fenced and line.startswith('#'):
            m = SOL_RE.match(line)
            cur = [] if m else None
            if m:
                items.append((int(m.group(1)), cur))
            continue
        if cur is not None:
            cur.append(line)
    return [(n, '\n'.join(body).strip('\n')) for n, body in items]


def exercises(course: dict, ch: dict, section_ids: set[str]) -> str:
    folder = os.path.join(course['dir'], 'exercises')
    base = f'ch{ch["no"]:02d}'
    ex_path = os.path.join(ROOT, folder, base + '_exercises.md')
    so_path = os.path.join(ROOT, folder, base + '_solutions.md')
    if not os.path.exists(ex_path):
        return ''
    ex_lines = open(ex_path, encoding='utf-8').read().split('\n')
    found = solution_items(open(so_path, encoding='utf-8').read().split('\n')) if os.path.exists(so_path) else []
    solutions = dict(found)
    for num in sorted({n for n, _ in found if sum(1 for m, _ in found if m == n) > 1}):
        warn(f'{base} ({course["name"]}): solution {num} appears more than once')

    # groups: (heading or None, lines)
    groups, note = [[None, []]], ''
    for line in ex_lines:
        if line.startswith('# '):
            m = re.search(r'\*\((.*?)\)\*\s*$', line)
            note = m.group(1) if m else ''
            continue
        if line.startswith('## '):
            groups.append([line[3:].strip(), []])
            continue
        groups[-1][1].append(line)

    parts, total, used = [], 0, set()
    for heading, lines in groups:
        items = numbered_items(lines)
        first = next((i for i, ln in enumerate(lines) if NUM_RE.match(ln)), len(lines))
        intro = '\n'.join(lines[:first]).strip()
        if not items and not intro:
            continue
        if heading:
            m = re.match(r'^Section (\d+\.\d+):\s*(.*?)(?:\s*\*\((.*?)\)\*)?\s*$', heading)
            sec, title, src = (m.group(1), m.group(2), m.group(3)) if m else ('', heading, None)
            meta = []
            if sec:
                sid = 's' + sec.replace('.', '-')
                meta.append(f'<a href="#{sid}">§{sec}</a>' if sid in section_ids else f'§{sec}')
            if items:
                a, b = items[0][0], items[-1][0]
                meta.append(f'Exercise {a}' if a == b else f'Exercises {a}–{b}')
            if src:
                meta.append(f'<span class="src">{esc(src)}</span>')
            parts.append(f'<div class="exgroup">\n  <h3>{md_inline(title)}</h3>\n  <p class="exmeta">{" · ".join(meta)}</p>\n</div>')
        if intro:
            parts.append(f'<p class="exnote">{md_inline(intro)}</p>')
        for num, body in items:
            total += 1
            used.add(num)
            prob = [f'<div class="prob" id="ex{num}">',
                    f'  <div class="prob-head"><span class="pn">Exercise {num}</span></div>',
                    f'  <div class="prob-body">{fragment(body, figures=False)}</div>']
            if num in solutions and solutions[num].strip():
                prob.append(f'  <details><summary>Show solution</summary>\n    <div class="sol">{fragment(solutions[num], figures=False)}</div>\n  </details>')
            else:
                warn(f'{base} ({course["name"]}): exercise {num} has no solution')
            prob.append('</div>')
            parts.append('\n'.join(prob))
    for num in sorted(set(solutions) - used):
        warn(f'{base} ({course["name"]}): solution {num} has no exercise')
    if not total:
        return ''
    src = f' The set is the {esc(note[0].lower() + note[1:])}.' if note else ''
    head = (f'<section class="section" id="exercises">\n<div class="measure">\n<div class="sec-no">Exercises</div>\n'
            f'<h2>Exercises</h2>\n<p>{total} problems, grouped by section. Work each one before opening its solution; '
            f'every solution is worked in full.{src}</p>\n'
            f'<div class="solbar"><button type="button" aria-pressed="false">Show every solution</button></div>\n')
    return head + '\n\n'.join(parts) + '\n</div>\n</section>'


# =============================================================================
# Python labs
# =============================================================================

def nb_markdown(text: str) -> str:
    """A notebook's Markdown cell uses $...$; rewrite it into the form the rest of the pipeline reads."""
    return github_math.normalize(text, warn=lambda m: None)


def code_block(label: str, source: str, output: str = '') -> str:
    out = f'<div class="out"><span class="lbl">Output</span>{esc(output, quote=False)}</div>' if output else ''
    return (f'<div class="code">\n  <div class="code-bar"><span class="fname">{label}</span>'
            f'<button class="copy" type="button">Copy</button></div>\n<pre><code>{esc(source, quote=False)}</code></pre>{out}\n</div>')


def lab_section(course: dict, lab: str, anchor: str) -> tuple[str, str]:
    """One lab as a page section.  Returns (title, html)."""
    folder = f'{course["dir"]}/labs'
    sol, stu = f'{folder}/{lab}_solution.ipynb', f'{folder}/{lab}_student.ipynb'
    nb = json.loads(read(sol))
    num = re.match(r'lab(\d+)_', lab).group(1)
    key = f'{course["key"]}-lab{num}'
    rec_path = os.path.join(ROOT, 'assets', 'labs', key + '.json')
    record = json.load(open(rec_path, encoding='utf-8'))['cells'] if os.path.exists(rec_path) else []
    if not record:
        warn(f'{key}: no recorded output (run tools/run_labs.py)')

    title, intro_md, panels, pending, ncode = f'Lab {num}', '', [], [], 0
    for cell in nb['cells']:
        src = ''.join(cell['source']) if isinstance(cell['source'], list) else cell['source']
        if cell['cell_type'] == 'markdown':
            lines = src.split('\n')
            if lines and lines[0].startswith('# '):
                m = re.search(r'Lab \d+:\s*(.*)$', lines[0])
                title = m.group(1).strip() if m else lines[0][2:].strip()
                intro_md = '\n'.join(ln for ln in lines[1:] if not META_RE.match(ln))
                continue
            m = re.match(r'^#{2,3}\s+(.*)$', lines[0]) if lines else None
            panels.append({'title': m.group(1).strip() if m else 'Notes', 'task': '\n'.join(lines[1:] if m else lines), 'code': []})
        elif cell['cell_type'] == 'code':
            ncode += 1
            out = record[ncode - 1] if ncode <= len(record) else {'text': '', 'images': [], 'stills': [], 'plotly': [], 'widget': False}
            item = (ncode, src, out)
            if panels:
                panels[-1]['code'].append(item)
            else:
                pending.append(item)

    def render_code(n: int, src: str, out: dict, label: str) -> str:
        bits = [code_block(label, src.rstrip('\n'), out.get('text', ''))]
        for img in out.get('images', []):
            bits.append(f'<img class="plot" src="assets/labs/{img}" alt="Plot produced by the code above" loading="lazy">')
        for k, still in enumerate(out.get('stills', [])):
            name = out['plotly'][k] if k < len(out.get('plotly', [])) else ''
            bits.append(f'<figure class="fig3d" data-fig3d="{name}"><img class="plot" src="assets/labs/{still}" '
                        f'alt="Still picture of the interactive 3-D figure produced by the code above" loading="lazy">'
                        f'<p class="plotcap">A still of the 3-D figure. In the notebook it can be turned with the mouse.</p></figure>')
        if out.get('plotly') and not out.get('stills'):
            bits.append('<p class="pynote">This cell draws an interactive 3-D figure; run the notebook to see and turn it.</p>')
        if out.get('widget'):
            bits.append('<p class="pynote">In the notebook this cell also shows sliders that redraw the picture as you move them.</p>')
        return '\n'.join(bits)

    body = [f'<section class="section" id="{anchor}">', '<div class="measure">',
            '<div class="sec-no">Python lab · optional</div>',
            f'<h2>Lab {num}: {md_inline(nb_markdown(title))}</h2>',
            '<p class="labintro">Nothing later in the course depends on this lab. Each panel below is one exercise of the lab, '
            'with a worked solution and the output that code produced when it was run. To try the lab yourself first, '
            'open the student notebook, which has the same exercises with the code left for you to write.</p>',
            '<div class="nblinks">'
            f'<a href="{COLAB}/{stu}">Student notebook in Colab</a>'
            f'<a href="{GH}/blob/{SD.BRANCH}/{stu}">Student notebook on GitHub</a>'
            f'<a href="{GH}/blob/{SD.BRANCH}/{sol}">Solution notebook</a></div>']
    if intro_md.strip():
        intro = fragment(nb_markdown(intro_md), figures=False)
        for h in intro.find_all(['h1', 'h2', 'h3']):
            h.name = 'h4'
        body.append(str(intro))
    short = f'lab{num}'
    for k, panel in enumerate(panels):
        inner = []
        if panel['task'].strip():
            inner.append(str(fragment(nb_markdown(panel['task']), figures=False)))
        if k == 0:
            for n, src, out in pending:
                inner.append(render_code(n, src, out, f'<b>{short}</b> — setup: run this first'))
        for n, src, out in panel['code']:
            inner.append(render_code(n, src, out, f'<b>{short}</b> — {esc(text_of(md_inline(nb_markdown(panel["title"]))).split(":")[0].lower())}'))
        body.append('<details class="pylab">\n<summary><span class="badge">Optional · Python</span>'
                    f'<span class="t">{md_inline(nb_markdown(panel["title"]))}</span></summary>\n<div class="pybody">\n'
                    + '\n'.join(inner) + '\n</div>\n</details>')
    body += ['</div>', '</section>']
    return title, '\n'.join(body)


# =============================================================================
# Pages
# =============================================================================

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&amp;'
         'family=Newsreader:ital,opsz,wght@0,6..72,400..700;1,6..72,400..700&amp;family=IBM+Plex+Mono:wght@400;500;600&amp;display=swap" rel="stylesheet">')

ARROW = ('<span class="arrowmark" aria-hidden="true"><svg width="64" height="40" viewBox="0 0 64 40">'
         '<path d="M4 20 L52 20" fill="none" stroke="var(--arrow)" stroke-width="1.8" stroke-linecap="round"/>'
         '<path d="M44 12 L52 20 L44 28" fill="none" stroke="var(--arrow)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
         '</svg></span>')


def jpeg_size(path: str) -> tuple[int, int]:
    """Width and height of a JPEG file, read from its frame header."""
    with open(path, 'rb') as fh:
        data = fh.read()
    if data[:2] != b'\xff\xd8':
        raise ValueError(f'not a JPEG file: {path}')
    i = 2
    while i + 9 <= len(data):
        if data[i] != 0xFF:
            raise ValueError(f'damaged JPEG file: {path}')
        marker = data[i + 1]
        if marker == 0xFF:                                   # a fill byte before a marker
            i += 1
        elif marker in (0xC0, 0xC1, 0xC2):                   # start of frame: baseline, extended, progressive
            return int.from_bytes(data[i + 7:i + 9], 'big'), int.from_bytes(data[i + 5:i + 7], 'big')
        elif marker == 0x01 or 0xD0 <= marker <= 0xD9:       # markers that stand alone
            i += 2
        else:                                                # every other segment says how long it is
            i += 2 + int.from_bytes(data[i + 2:i + 4], 'big')
    raise ValueError(f'no frame header in JPEG file: {path}')


def social_tags(title: str, description: str, file: str = '') -> str:
    """The tags that a link preview reads when the page is shared: title, description and the picture.

    A preview is made by a robot that fetches the page from outside, so every address has to be complete.
    """
    card = os.path.join(ROOT, SD.SOCIAL_CARD)
    if not os.path.exists(card):
        warn(f'{file or "index.html"}: the picture for link previews is missing: {SD.SOCIAL_CARD}')
        return ''
    width, height = jpeg_size(card)
    image = SD.SITE + SD.SOCIAL_CARD
    tags = [
        '<!-- What a link preview shows when this page is shared -->',
        '<meta property="og:type" content="website">',
        f'<meta property="og:url" content="{esc(SD.SITE + file)}">',
        f'<meta property="og:title" content="{esc(title)}">',
        f'<meta property="og:description" content="{esc(description)}">',
        f'<meta property="og:image" content="{esc(image)}">',
        '<meta property="og:image:type" content="image/jpeg">',
        f'<meta property="og:image:width" content="{width}">',
        f'<meta property="og:image:height" content="{height}">',
        f'<meta property="og:image:alt" content="{esc(SD.SOCIAL_CARD_ALT)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{esc(title)}">',
        f'<meta name="twitter:description" content="{esc(description)}">',
        f'<meta name="twitter:image" content="{esc(image)}">',
        f'<meta name="twitter:image:alt" content="{esc(SD.SOCIAL_CARD_ALT)}">',
    ]
    return '\n' + '\n'.join(tags)


def page(title: str, description: str, body: str, comment: str, home: bool = False, scripts: bool = True,
         social: str = '') -> str:
    tail = ('<script src="assets/katex/katex.min.js"></script>\n<script src="assets/config.js"></script>\n'
            '<script src="assets/graphs.js"></script>\n<script src="assets/course.js"></script>\n') if scripts else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<!-- {comment} -->
<!-- Generated by tools/build_site.py. Edit the sources (see that file), not this page. -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta name="author" content="{esc(SD.AUTHOR)}">{social}
{FONTS}
<link rel="stylesheet" href="assets/katex/katex.min.css">
<link rel="stylesheet" href="assets/course.css">
<script>document.documentElement.className += " js";</script>
</head>
<body{' class="home"' if home else ''}>

<div class="wrap">
{glue(ampersands(body))}
</div>
{tail}</body>
</html>
'''


ENV_RE = re.compile(r'\\begin\{([a-zA-Z]*matrix|array|cases|aligned)\}(.*?)\\end\{\1\}', re.S)


def est_width(tex: str) -> float:
    """A rough width of a formula, in characters."""
    def env(m):
        rows = [r.split('&') for r in m.group(2).split('\\\\') if r.strip()]
        ncol = max((len(r) for r in rows), default=1)
        widths = [max((est_width(r[c]) for r in rows if c < len(r)), default=0) for c in range(ncol)]
        return 'M' * int(round(sum(widths) + 1.6 * ncol + 1))
    s = ENV_RE.sub(env, tex)
    for _ in range(4):      # fractions take the width of their longer part
        s = re.sub(r'\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}', lambda m: max(m.group(1), m.group(2), key=len), s)
    s = re.sub(r'\\(qquad)\b', 'MMMM', s)
    s = re.sub(r'\\(quad|implies|iff|longrightarrow|xrightarrow)\b', 'MMM', s)
    s = re.sub(r'\\(text|mathbf|mathrm|mathcal|mathbb|operatorname|boxed|hat|sqrt|left|right|big|Big|bigg|Bigg|dfrac|tfrac|frac|displaystyle)\b', '', s)
    s = re.sub(r'\\[a-zA-Z]+', 'M', s)
    s = re.sub(r'[{}^_\\ ]', '', s)
    return float(len(s))


GLUE_RE = re.compile(r'([(\[“‘]*)<span class="tex">([^<]+)</span>([.,;:!?)\]’”]*)')


def glue(markup: str) -> str:
    """Keep formulas and the punctuation around them together, so that a line never begins
    with the full stop that ends a formula.  A short formula is not broken at all and holds
    on to the brackets and stops that touch it; a longer one may still be broken at its
    relation signs, and a stop that follows it is set as the last thing in the formula."""
    def fix(m):
        lead, tex, trail = m.group(1), m.group(2), m.group(3)
        if est_width(html.unescape(tex)) <= 16:
            return f'<span class="nb">{m.group(0)}</span>'
        stop = re.match(r'[.,;:]+', trail)
        if stop and not tex.rstrip().endswith(('.', ',', ';', ':')):
            marks = stop.group(0).replace(':', '\\colon ')          # a colon set by TeX as punctuation, not as a relation
            return f'{lead}<span class="tex">{tex}{marks}</span>{trail[stop.end():]}'
        return m.group(0)
    return GLUE_RE.sub(fix, markup)


AMP_RE = re.compile(r'(<h([1-4])\b[^>]*>)(.*?)(</h\2>)', re.S)


def ampersands(markup: str) -> str:
    """In headings, set "&" in the italic of the text face (the display face draws an eccentric one)."""
    def fix(m):
        parts = re.split(r'(<span class="tex">.*?</span>)', m.group(3), flags=re.S)
        inner = ''.join(p if p.startswith('<span class="tex">') else p.replace('&amp;', '<span class="amp">&amp;</span>') for p in parts)
        return m.group(1) + inner + m.group(4)
    return AMP_RE.sub(fix, markup)


def accent(title: str, part: str) -> str:
    t = esc(title, quote=False)
    p = esc(part, quote=False)
    return t.replace(p, f'<span class="q">{p}</span>', 1) if p and p in t else t


def chapter_file(course: dict, ch: dict) -> str:
    return f'{course["key"]}-ch{ch["no"]:02d}-{ch["slug"]}.html'


def worked_file(course: dict) -> str:
    return f'{course["key"]}-worked-examples.html'


def sequence() -> list[dict]:
    """Every page after the index, in reading order."""
    seq = []
    for course in SD.COURSES:
        for ch in course['chapters']:
            seq.append({'kind': 'chapter', 'course': course, 'ch': ch, 'file': chapter_file(course, ch),
                        'label': f'{course["name"]} · Chapter {ch["no"]}', 'title': ch['title'], 'blurb': ch['lede']})
        seq.append({'kind': 'worked', 'course': course, 'file': worked_file(course),
                    'label': f'{course["name"]} · Worked examples', 'title': 'Worked Examples from Past Exams',
                    'blurb': course['worked_blurb']})
    return seq


def pager(seq: list[dict], i: int) -> str:
    nxt = seq[i + 1] if i + 1 < len(seq) else None
    prev = seq[i - 1] if i > 0 else None
    out = []
    if nxt:
        out.append(f'<div class="next">\n  {ARROW}\n  <div>\n    <span class="ntag">Coming next · {esc(nxt["label"])}</span>\n'
                   f'    <h3><a href="{nxt["file"]}">{esc(nxt["title"])}</a></h3>\n    <p>{esc(nxt["blurb"])}</p>\n  </div>\n</div>')
    left = f'<a href="{prev["file"]}">← {esc(prev["label"])}</a>' if prev else '<a href="index.html">← All chapters</a>'
    mid = '<a href="index.html">All chapters</a>' if prev else ''
    right = f'<a href="{nxt["file"]}">{esc(nxt["label"])} →</a>' if nxt else '<a href="index.html">All chapters →</a>'
    out.append(f'<nav class="pager" aria-label="Chapter navigation">{left}{mid}{right}</nav>')
    return '\n'.join(out)


def footer(where: str) -> str:
    return (f'<footer>Open-Source Calculus · {esc(where)}<br>{esc(SD.AUTHOR)} · text CC BY 4.0 · code MIT · '
            f'<a href="{GH}" style="color:inherit">source on GitHub</a></footer>')


GALLERY: list[dict] = []          # every figure met while building the chapters, in reading order


def chapter_page(seq: list[dict], i: int) -> str:
    entry = seq[i]
    course, ch = entry['course'], entry['ch']
    sections = lecture_sections(course, ch)
    for s in sections:
        for name, caption in s['figs']:
            GALLERY.append({'name': name, 'caption': caption, 'course': course, 'href': f'{entry["file"]}#{s["id"]}',
                            'where': f'{course["name"]} · §{s["sec"]}'})
    if not sections:
        warn(f'{entry["file"]}: no lecture sections found')
    ids = {s['id'] for s in sections}
    labs = [lab_section(course, lab, f'lab{k + 1}' if len(ch['labs']) > 1 else 'lab') for k, lab in enumerate(ch['labs'])]
    ex = exercises(course, ch, ids)
    nch, pos = len(course['chapters']), course['chapters'].index(ch) + 1

    toc = [f'<li><a href="#{s["id"]}"><span class="n">§{s["sec"]}</span><span>{s["title"]}</span></a></li>' for s in sections]
    for k, (title, _) in enumerate(labs):
        anchor = f'lab{k + 1}' if len(labs) > 1 else 'lab'
        toc.append(f'<li><a href="#{anchor}"><span class="n">Lab</span><span>{md_inline(nb_markdown(title))} <span class="opt">optional</span></span></a></li>')
    if ex:
        toc.append('<li><a href="#exercises"><span class="n">Ex.</span><span>Exercises, with solutions</span></a></li>')

    body = [f'''<nav class="topnav measure" aria-label="Course">
  <a href="index.html">← All chapters</a>
  <button class="pytoggle" type="button" aria-pressed="false">Python lab: closed</button>
</nav>

<header class="hero measure">
  <div class="crumbs"><a href="index.html">Open-Source Calculus</a> · {esc(course["name"])} · <b>Chapter {pos} of {nch}</b></div>
  <div class="eyebrow">{esc(course["name"])} <span class="dot">·</span> Chapter {ch["no"]:02d}</div>
  <h1>{accent(ch["title"], ch["accent"])}</h1>
  <p class="lede">{esc(ch["lede"], quote=False)}</p>
  <figure class="hero-diagram"><div class="board plot wide">{inline_svg(ch["hero"], "-hero", True)}</div></figure>
  <nav class="toc{" one" if len(toc) < 5 or max(len(text_of(x)) for x in toc) > 62 else ""}" aria-label="In this chapter">
    <span class="tag">In this chapter</span>
    <ul>
      {(chr(10) + "      ").join(toc)}
    </ul>
  </nav>
  <p class="dl">The notes on this page are also kept as plain Markdown: <a href="{GH}/tree/{SD.BRANCH}/{course["dir"]}/lectures">lectures</a> · <a href="{GH}/tree/{SD.BRANCH}/{course["dir"]}/exercises">exercises</a> · <a href="{GH}/tree/{SD.BRANCH}/{course["dir"]}/labs">labs</a></p>
</header>

<main>''']
    for s in sections:
        body.append(f'<section class="section" id="{s["id"]}">\n<div class="measure">\n<div class="sec-no">§ {s["sec"]}</div>\n'
                    f'<h2>{s["title"]}</h2>\n{s["body"]}\n</div>\n</section>')
    body += [html_ for _, html_ in labs]
    if ex:
        body.append(ex)
    body.append(f'<section class="section">\n<div class="measure">\n{pager(seq, i)}\n</div>\n</section>')
    body.append('</main>\n\n' + footer(f'{course["name"]}, Chapter {ch["no"]}'))
    markup = place_figures('\n\n'.join(body))
    return page(f'{ch["title"]} — {course["name"]}, Chapter {ch["no"]}', ch['lede'], markup,
                f'Open-Source Calculus — {course["name"]}, Chapter {ch["no"]}: {ch["title"]}')


def worked_page(seq: list[dict], i: int) -> str:
    entry = seq[i]
    course = entry['course']
    name = course['worked']
    title, text = strip_front(read(course['dir'], 'worked_examples', name))
    chunks = re.split(r'(?m)^### +', text)
    probs, toc = [], []
    for chunk in chunks[1:]:
        head, _, rest = chunk.partition('\n')
        m = re.match(r'^Example (\d+):\s*(.*?)(?:\s*\*\((.*?)\)\*)?\s*$', head.strip())
        num, ttl, src = (m.group(1), m.group(2), m.group(3)) if m else ('', head.strip(), None)
        rest = re.sub(r'(?m)^-{3,}\s*$', '', rest).strip('\n')
        parts = re.split(r'(?m)^\*\*Solution:?\*\*:?[ \t]*', rest, maxsplit=1)
        chip = f'<span class="tier">{esc(src)}</span>' if src else ''
        block = [f'<div class="prob" id="example{num}">',
                 f'  <div class="prob-head"><span class="pn">Example {num}</span>{chip}</div>',
                 f'  <h3>{md_inline(ttl)}</h3>']
        if len(parts) == 2:
            problem = re.sub(r'^\s*\*\*Problem:?\*\*:?[ \t]*', '', parts[0].strip('\n'))
            block.append(f'  <div class="prob-body">{fragment(problem, figures=False)}</div>')
            block.append(f'  <details><summary>Show solution</summary>\n    <div class="sol">{fragment(parts[1], figures=False)}</div>\n  </details>')
        else:
            block.append(f'  <div class="prob-body">{fragment(rest, figures=False)}</div>')
        block.append('</div>')
        probs.append('\n'.join(block))
        toc.append(f'<li><a href="#example{num}"><span class="n">{num}</span><span>{md_inline(ttl)}</span></a></li>')
    if not probs:
        warn(f'{name}: no examples found')
    body = f'''<nav class="topnav measure" aria-label="Course">
  <a href="index.html">← All chapters</a>
</nav>

<header class="hero measure">
  <div class="crumbs"><a href="index.html">Open-Source Calculus</a> · {esc(course["name"])} · <b>Worked examples</b></div>
  <div class="eyebrow">{esc(course["name"])} <span class="dot">·</span> Exam review</div>
  <h1>Worked Examples from <span class="q">Past Exams</span></h1>
  <p class="lede">{esc(course["worked_blurb"], quote=False)}</p>
  <nav class="toc one" aria-label="On this page">
    <span class="tag">On this page</span>
    <ul>
      {(chr(10) + "      ").join(toc)}
    </ul>
  </nav>
  <p class="dl">Also kept as plain Markdown: <a href="{GH}/blob/{SD.BRANCH}/{course["dir"]}/worked_examples/{name}">{esc(name)}</a></p>
</header>

<main>
<section class="section" id="examples">
<div class="measure">
<div class="sec-no">Worked examples</div>
<h2>{len(probs)} problems, worked in full</h2>
<p>Try each problem before opening its solution. Where a problem and its solution run together, as in the original answer keys, they are shown together.</p>
<div class="solbar"><button type="button" aria-pressed="false">Show every solution</button></div>
{(chr(10) * 2).join(probs)}
</div>
</section>
<section class="section">
<div class="measure">
{pager(seq, i)}
</div>
</section>
</main>

{footer(course["name"] + ", worked examples")}'''
    return page(f'Worked Examples from Past Exams — {course["name"]}', course['worked_blurb'], body,
                f'Open-Source Calculus — {course["name"]}: worked examples from past exams')


def figures_page() -> str:
    """Every figure on one page, each with a link to the section it belongs to."""
    seen, parts = {}, []
    for item in GALLERY:
        if item['name'] in seen:
            seen[item['name']]['also'].append(item)
        else:
            item['also'] = []
            seen[item['name']] = item
    for course in SD.COURSES:
        figs = [it for it in seen.values() if it['course'] is course]
        if not figs:
            continue
        block = [f'<section class="section" id="{course["key"]}">\n<div class="measure">\n<div class="sec-no">{esc(course["name"])}</div>\n'
                 f'<h2>{len(figs)} figures</h2>']
        for it in figs:
            links = ' · '.join(f'<a href="{x["href"]}">{esc(x["where"])}</a>' for x in [it] + it['also'])
            block.append(f'<figure data-live="{it["name"]}" id="{it["name"]}"><div class="board plot wide" data-fig="{it["name"]}"></div>'
                         f'<figcaption>{it["caption"]} <span class="where">{links}</span></figcaption></figure>')
        block.append('</div>\n</section>')
        parts.append('\n'.join(block))
    jump = ''.join(f'<a href="#{c["key"]}">{esc(c["name"])}</a>' for c in SD.COURSES)
    body = f'''<nav class="topnav measure" aria-label="Course">
  <a href="index.html">← All chapters</a>
</nav>

<header class="hero measure">
  <div class="crumbs"><a href="index.html">Open-Source Calculus</a> · <b>Figures</b></div>
  <div class="eyebrow">All three courses <span class="dot">·</span> {len(seen)} figures</div>
  <h1>The <span class="q">Figures</span></h1>
  <p class="lede">Every figure in the course on one page. Each caption ends with the section the figure belongs to.</p>
  <nav class="jump" aria-label="Courses">{jump}</nav>
</header>

<main>
<div id="livecheck" hidden></div>
{(chr(10) * 2).join(parts)}
</main>

{footer("figures")}'''
    return page('The Figures — Open-Source Calculus', 'Every figure of the Open-Source Calculus course on one page.',
                place_figures(body), 'Open-Source Calculus — all figures')


HERO_MARK = '''<div class="hero-mark" aria-hidden="true">
    <svg viewBox="0 0 360 170">
      <path d="M18 142 H342 M40 160 V14" fill="none" stroke="#5A5D66" stroke-width="1.1"/>
      <path d="M40 142 L40 118 C90 96 120 40 170 36 C215 33 235 78 262 92 L262 142 Z" fill="#2A3FA6" fill-opacity=".12"/>
      <path d="M40 118 C90 96 120 40 170 36 C215 33 235 78 262 92 C290 106 312 100 338 78" fill="none" stroke="#2A3FA6" stroke-width="2.2" stroke-linecap="round"/>
      <path d="M45 122 L170 14.2" fill="none" stroke="#8F5212" stroke-width="1.7" stroke-linecap="round" stroke-dasharray="6 5"/>
      <circle cx="105" cy="70.25" r="4" fill="#8F5212"/>
      <path d="M262 142 V92" fill="none" stroke="#2A3FA6" stroke-width="1.2"/>
      <text x="180" y="24" font-family="Newsreader, Georgia, serif" font-style="italic" font-size="16" fill="#8F5212">f ′(a)</text>
      <text x="128" y="118" font-family="Newsreader, Georgia, serif" font-style="italic" font-size="16" fill="#2A3FA6">∫ f(x) dx</text>
    </svg>
  </div>'''


def index_page(seq: list[dict]) -> str:
    cards = []
    for course in SD.COURSES:
        chs = course['chapters']
        cards.append(f'<div class="part" id="{course["key"]}"><b>{esc(course["name"])}</b> · {esc(course["code"])} · {esc(course["tagline"])}</div>')
        for ch in chs:
            chips = ''.join(f'<span>{esc(t, quote=False)}</span>' for t in ch['topics'])
            if ch['labs']:
                chips += '<span class="py">python lab</span>'
            cards.append(f'''<a class="card" href="{chapter_file(course, ch)}">
        <span class="no">Chapter {ch["no"]:02d}</span>
        <span class="go">read →</span>
        <h2>{esc(ch["title"], quote=False)}</h2>
        <p class="blurb">{esc(ch["lede"], quote=False)}</p>
        <div class="topics">{chips}</div>
      </a>''')
        cards.append(f'''<a class="card review" href="{worked_file(course)}">
        <span class="no">Exam review</span>
        <span class="go">read →</span>
        <h2>Worked Examples from Past Exams</h2>
        <p class="blurb">{esc(course["worked_blurb"], quote=False)}</p>
      </a>''')
    nchap = sum(len(c['chapters']) for c in SD.COURSES)
    nlab = sum(len(ch['labs']) for c in SD.COURSES for ch in c['chapters'])
    jump = ''.join(f'<a href="#{c["key"]}">{esc(c["name"])}</a>' for c in SD.COURSES)
    body = f'''<header class="hero measure">
  <div class="eyebrow">Three courses <span class="dot">·</span> {nchap} chapters · open source</div>
  <h1>Open-Source <span class="q">Calculus</span></h1>
  <p class="lede">Calculus I, II and III, from limits to Stokes’ theorem: lecture notes with figures that draw themselves, exercises with every solution worked, and optional Python labs.</p>
  <nav class="jump" aria-label="Courses">{jump}</nav>
  {HERO_MARK}
</header>

<main>
<section class="section">
  <div class="measure">
    <div class="sec-no">The courses</div>
    <p class="intro">These are the online calculus courses that {esc(SD.AUTHOR)} wrote and taught at Bakersfield College (Math B6A, B6B and B6C), brought back from the original lecture archive and Maple worksheets. Each chapter is one page: the notes, section by section, with worked examples and figures; then a set of exercises, each with a full solution hidden until you ask for it. <strong>No programming is required.</strong> For readers who know some Python, most chapters also carry an optional lab in which the chapter’s ideas are computed and plotted, and every output shown was produced by the code shown.</p>

    <nav class="cards" aria-label="Chapters">
      {(chr(10) + "      ").join(cards)}
    </nav>

    <div class="how">
      <span class="tag">How to use these pages</span>
      <p><strong>With pencil and paper.</strong> Every chapter can be read from start to finish without a computer. Do the exercises before opening their solutions; the “Show every solution” button is there for checking a whole set afterwards.</p>
      <p><strong>With Python, if you like.</strong> The labs are folded away at the end of a chapter; the button at the top of a chapter page opens or closes them. All {nlab} labs are Jupyter notebooks in the repository, each in a student version and a solution version, and each can be opened in Colab from its chapter page.</p>
      <p><strong>The pictures.</strong> All the figures are gathered on <a href="figures.html">one page</a>, each with a link to the section it comes from.</p>
      <p><strong>As plain files.</strong> The notes, exercises and solutions are also kept as Markdown, readable directly on <a href="{GH}">GitHub</a>. Text is licensed CC BY 4.0 and code MIT, so the material may be reused and adapted with credit.</p>
    </div>
  </div>
</section>
</main>

<footer>Open-Source Calculus · index<br>{esc(SD.AUTHOR)} · text CC BY 4.0 · code MIT · <a href="{GH}" style="color:inherit">source on GitHub</a></footer>'''
    title = 'Open-Source Calculus I, II & III'
    description = ('Calculus I, II and III as an open course: lecture notes with figures, exercises with worked solutions, '
                   'and optional Python labs.')
    return page(title, description, body, 'Open-Source Calculus I, II and III — course index', home=True, scripts=False,
                social=social_tags(title, description))


# =============================================================================
# Checks
# =============================================================================

def check_pages(pages: dict[str, str]) -> None:
    for name, markup in pages.items():
        soup = soup_of(re.sub(r'<svg.*?</svg>', '', markup, flags=re.S))
        ids = [t['id'] for t in soup.find_all(id=True)]
        for dup in sorted({i for i in ids if ids.count(i) > 1}):
            warn(f'{name}: id used twice: {dup}')
        for a in soup.find_all('a', href=True):
            href = a['href']
            if href.startswith('#'):
                if href[1:] not in ids:
                    warn(f'{name}: link to a missing anchor {href}')
            elif not re.match(r'^[a-z]+:', href):
                target = href.split('#')[0]
                if target not in pages and not os.path.exists(os.path.join(ROOT, target)):
                    warn(f'{name}: link to a missing page {href}')
        for img in soup.find_all('img', src=True):
            if not os.path.exists(os.path.join(ROOT, img['src'])):
                warn(f'{name}: missing picture {img["src"]}')
        for node in soup.find_all(string=re.compile(r'\$`|`\$|\$\$')):
            if not node.find_parent(['code', 'pre', 'script']) and not node.find_parent(class_='tex'):
                warn(f'{name}: mathematics left unconverted near: {str(node)[:70]!r}')
        for board in soup.find_all(class_='board'):
            if 'plot' in board.get('class', []) and board.get('data-fig') and not re.search(
                    r'data-fig="' + re.escape(board['data-fig']) + r'"><svg', markup):
                warn(f'{name}: figure {board["data-fig"]} was not drawn in')
        empty = [t for t in soup.find_all(class_='tex') if not t.get_text().strip()]
        if empty:
            warn(f'{name}: {len(empty)} empty formulas')
        check_social(name, soup)


def check_social(name: str, soup: BeautifulSoup) -> None:
    """A page that names a picture for link previews must name one that exists, with its true size."""
    tag = soup.find('meta', attrs={'property': 'og:image'})
    if tag is None:
        if name == 'index.html':
            warn(f'{name}: no picture for link previews (og:image)')
        return
    meta = {m.get('property') or m.get('name'): m.get('content', '') for m in soup.find_all('meta')}
    image = meta['og:image']
    if not image.startswith(SD.SITE):
        warn(f'{name}: the link-preview picture needs a complete address under {SD.SITE}, not {image}')
        return
    local = os.path.join(ROOT, image[len(SD.SITE):])
    if not os.path.exists(local):
        warn(f'{name}: the link-preview picture is missing: {image[len(SD.SITE):]}')
        return
    width, height = jpeg_size(local)
    if (meta.get('og:image:width'), meta.get('og:image:height')) != (str(width), str(height)):
        warn(f'{name}: the link-preview picture is {width} x {height}, but the page says otherwise')
    if width < 1200 or not 1.85 <= width / height <= 1.95:
        warn(f'{name}: the link-preview picture should be at least 1200 wide and about 1.91 times as wide as high '
             f'(1200 x 630); it is {width} x {height}')
    if os.path.getsize(local) > 600 * 1024:
        warn(f'{name}: the link-preview picture is over 600 KB, which some services refuse')
    for key in ('og:url', 'og:title', 'og:description', 'twitter:card', 'twitter:image'):
        if not meta.get(key):
            warn(f'{name}: link-preview tag missing: {key}')
    if meta.get('twitter:image') != image:
        warn(f'{name}: og:image and twitter:image disagree')
    if not meta.get('og:url', '').startswith(SD.SITE):
        warn(f'{name}: og:url should be a complete address under {SD.SITE}')


def main(argv: list[str]) -> int:
    check_only = '--check' in argv
    seq = sequence()
    pages = {'index.html': index_page(seq)}
    for i, entry in enumerate(seq):
        pages[entry['file']] = chapter_page(seq, i) if entry['kind'] == 'chapter' else worked_page(seq, i)
    pages['figures.html'] = figures_page()
    check_pages(pages)
    stats = []
    for name, markup in pages.items():
        if not check_only:
            with open(os.path.join(ROOT, name), 'w', encoding='utf-8') as fh:
                fh.write(markup)
        stats.append((name, markup.count('class="tex'), markup.count('<figure'), markup.count('class="prob"'), len(markup) // 1024))
    print(f'{"page":58s} formulas figures problems   KB')
    for row in stats:
        print(f'{row[0]:58s} {row[1]:8d} {row[2]:7d} {row[3]:8d} {row[4]:4d}')
    print(f'{len(pages)} pages {"checked" if check_only else "written"}; '
          f'{sum(r[1] for r in stats)} formulas, {sum(r[3] for r in stats)} problems')
    for msg in PROBLEMS:
        print('  !', msg)
    print(f'{len(PROBLEMS)} problems found')
    return 1 if PROBLEMS else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
