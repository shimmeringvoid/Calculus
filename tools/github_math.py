#!/usr/bin/env python3
"""Make the mathematics in the course's Markdown files render on GitHub.

GitHub's Markdown viewer typesets math, but only if the math is written in
the one form it cannot damage. Written the usual way, with single and double
dollar signs, a formula passes through the Markdown rules before it reaches
the math typesetter, and those rules quietly change it:

  * a backslash before punctuation is removed, so the thin space ``\\,``
    arrives as a comma, ``\\{`` as ``{``, ``\\!`` as ``!``, and the row break
    ``\\\\`` as a single backslash (matrices and cases collapse to one row);
  * ``<`` and ``>`` are escaped twice and reach the typesetter as ``&lt;``;
  * a formula inside ``*italics*``, one that ends in ``)`` just before a
    closing parenthesis, one followed directly by a letter (``$n$th``), and
    one whose subscripts happen to pair up as emphasis are not recognised at
    all, and appear as raw text.

This script rewrites every formula into the protected form:

  inline    $`x^2`$                  (dollar, backtick ... backtick, dollar)
  display   a fenced block           ```math ... ```

and, inside them, writes ``\\lt`` and ``\\gt`` for the two comparison signs.
In table rows a bare ``|`` inside a formula becomes ``\\vert``.

It also gives the pages room to breathe: a long chain of equalities is set
one step per line, list items are separated by blank lines, and every
heading, displayed formula, table and quotation gets a blank line on each
side.

Usage
-----
    python3 tools/github_math.py            # rewrite every .md file in the repository
    python3 tools/github_math.py --check    # change nothing; exit 1 if a file needs rewriting
    python3 tools/github_math.py FILE ...   # only these files

The script is idempotent: running it twice changes nothing the second time.
Run it after adding or editing lecture text that contains formulas.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ----------------------------------------------------------------------------
# TeX helpers
# ----------------------------------------------------------------------------

RELATIONS = ('=', r'\approx', r'\implies', r'\iff', r'\le', r'\ge', r'\lt', r'\gt',
             r'\neq', r'\leq', r'\geq', r'\equiv', r'\sim')


def tex_tokens(tex: str):
    """Yield (position, token, depth) for a TeX string; depth counts braces,
    \\left...\\right pairs, environments and round/square brackets."""
    i, n, depth = 0, len(tex), 0
    while i < n:
        c = tex[i]
        if c == '\\':
            m = re.match(r'\\([A-Za-z]+|.)', tex[i:], flags=re.S)
            tok = m.group(0)
            if tok in (r'\left', r'\bigl', r'\Bigl', r'\biggl', r'\Biggl'):
                depth += 1
            elif tok in (r'\right', r'\bigr', r'\Bigr', r'\biggr', r'\Biggr'):
                depth -= 1
            elif tok == r'\begin':
                depth += 1
            elif tok == r'\end':
                depth -= 1
            yield i, tok, depth
            i += len(tok)
            # the delimiter after \left / \right is part of the pair, not a bracket
            if tok in (r'\left', r'\right', r'\bigl', r'\Bigl', r'\biggl', r'\Biggl',
                       r'\bigr', r'\Bigr', r'\biggr', r'\Biggr', r'\big', r'\Big',
                       r'\bigg', r'\Bigg'):
                m2 = re.match(r'\s*(\\[A-Za-z]+|\\.|.)', tex[i:], flags=re.S)
                if m2:
                    i += len(m2.group(0))
            continue
        if c in '{([':
            depth += 1
            yield i, c, depth
        elif c in '})]':
            depth -= 1
            yield i, c, depth
        else:
            yield i, c, depth
        i += 1


def split_chain(tex: str, min_len: int = 88) -> str:
    """Set a long chain  a = b = c = d  one step per line with `aligned`.

    Only top-level relations are used as break points, and a formula that is
    already multi-line, or that is short, or whose brackets do not balance
    (an interval such as [0, 1), say), is returned unchanged."""
    t = tex.strip()
    if len(t) < min_len or r'\begin' in t or '\\\\' in t or r'\qquad' in t or r'\quad' in t \
            or r'\text{and}' in t or r'\text{ and }' in t or r'\text{or}' in t:
        return tex
    toks = list(tex_tokens(t))
    if not toks or toks[-1][2] != 0 or any(d < 0 for _, _, d in toks):
        return tex
    eq, imp = [], []
    for pos, tok, depth in toks:
        if depth != 0:
            continue
        if tok in ('=', r'\approx'):
            # skip := or the = of  \le= style doubles, and a leading =
            if pos > 0:
                eq.append((pos, tok))
        elif tok in (r'\implies', r'\iff'):
            imp.append((pos, tok))
    # a comma at top level means several statements: leave such lines alone
    for pos, tok, depth in toks:
        if depth == 0 and tok == ',':
            return tex

    def pieces(points):
        out, last = [], 0
        for pos, tok in points:
            out.append(t[last:pos].strip())
            last = pos
        out.append(t[last:].strip())
        return out

    if len(imp) >= 2 or (len(imp) >= 1 and len(t) >= 110):
        parts = pieces(imp)
        if any(len(p) < 3 for p in parts):
            return tex
        body = []
        for k, p in enumerate(parts):
            lead = '& ' if k == 0 else '&'
            # a long step is itself broken at its later relations
            inner = [(pos, tok) for pos, tok, depth in tex_tokens(p)
                     if depth == 0 and tok in ('=', r'\approx') and pos > 0]
            if len(p) > 96 and len(inner) >= 3:
                cut = [0] + [pos for pos, _ in inner[1:]] + [len(p)]
                segs = [p[a:b].strip() for a, b in zip(cut, cut[1:])]
                body.append(lead + segs[0])
                body += ['&\\qquad ' + s for s in segs[1:]]
            else:
                body.append(lead + p)
    elif len(eq) >= 3 and not imp:
        parts = pieces(eq)
        if any(len(p) < 2 for p in parts) or not parts[0]:
            return tex
        first = parts[0]
        # parts[1] begins with the relation itself
        rel1 = re.match(r'(=|\\approx)\s*', parts[1])
        body = [f'{first} &{rel1.group(1)} {parts[1][rel1.end():]}']
        for p in parts[2:]:
            r = re.match(r'(=|\\approx)\s*', p)
            body.append(f'&{r.group(1)} {p[r.end():]}')
    else:
        return tex
    return '\\begin{aligned}\n' + ' \\\\\n'.join(body) + '\n\\end{aligned}'


def safe_tex(tex: str, in_table: bool = False) -> str:
    """Rewrite the few characters GitHub cannot pass through to the typesetter."""
    s = tex
    s = re.sub(r'[ \t]*(?<!\\)<[ \t]*', r' \\lt ', s)
    s = re.sub(r'[ \t]*(?<![\\-])>[ \t]*', r' \\gt ', s)
    if in_table:
        s = s.replace(r'\left|', r'\left\lvert ').replace(r'\right|', r'\right\rvert ')
        s = s.replace(r'\|', r'\Vert ')
        s = re.sub(r'(?<!\\)\|', r'\\vert ', s)
    if '\n' not in s:
        s = re.sub(r' {2,}', ' ', s).strip()
    return s


# ----------------------------------------------------------------------------
# Inline math
# ----------------------------------------------------------------------------

class Promote(Exception):
    """An inline formula that must be displayed (it contains an environment)."""


def scan_inline(text: str, in_table: bool, warn):
    """Return a list of ('text', s) / ('math', tex) / ('display', tex) pieces."""
    out, buf, i, n = [], [], 0, len(text)

    def flush():
        if buf:
            out.append(('text', ''.join(buf)))
            buf.clear()

    while i < n:
        c = text[i]
        if c == '\\' and i + 1 < n:
            buf.append(text[i:i + 2])
            i += 2
            continue
        if text.startswith('$`', i):
            j = text.find('`$', i + 2)
            if j != -1:
                flush()
                out.append(('math', text[i + 2:j]))
                i = j + 2
                continue
        if c == '`':
            m = re.match(r'(`+)', text[i:])
            ticks = m.group(1)
            j = text.find(ticks, i + len(ticks))
            if j != -1:
                buf.append(text[i:j + len(ticks)])
                i = j + len(ticks)
                continue
            buf.append(c)
            i += 1
            continue
        if text.startswith('$$', i):
            j = text.find('$$', i + 2)
            if j != -1:
                flush()
                out.append(('display', text[i + 2:j]))
                i = j + 2
                continue
        if c == '$':
            j = i + 1
            while j < n:
                if text[j] == '\\':
                    j += 2
                    continue
                if text[j] == '$':
                    break
                j += 1
            if j < n and j > i + 1 and not text[i + 1].isspace() and not text[j - 1].isspace():
                flush()
                out.append(('math', text[i + 1:j]))
                i = j + 1
                continue
            warn(f'unpaired $ in: {text.strip()[:90]}')
        buf.append(c)
        i += 1
    flush()
    return out


def render_inline(pieces, in_table: bool) -> str:
    s = []
    for kind, val in pieces:
        if kind == 'text':
            s.append(val)
        elif kind == 'math':
            s.append('$`' + safe_tex(val, in_table) + '`$')
        else:  # a displayed formula that shares its line with text
            s.append('$`\\displaystyle ' + safe_tex(val, in_table) + '`$')
    line = ''.join(s)
    # a formula must not sit directly against a closing *, _ or ]( : GitHub then
    # fails to recognise it.  Close the emphasis first.
    line = re.sub(r'([ \t]+)(\$`[^`]*`\$)(\*(?!\*)|_(?![_A-Za-z0-9]))(?=[\s.,;:!?)]|$)', r'\3\1\2', line)
    return line


def needs_display(tex: str) -> bool:
    if tex.lstrip().startswith(r'\displaystyle') and r'\begin{' not in tex:
        return False
    return r'\begin{' in tex or '\\\\' in tex or '&' in tex.replace(r'\&', '')


# ----------------------------------------------------------------------------
# Line-level rewriting
# ----------------------------------------------------------------------------

PREFIX_RE = re.compile(r'^((?:[ \t]*>[ \t]?)*[ \t]*)(.*)$', re.S)
ITEM_RE = re.compile(r'^([*+-]|\d{1,3}[.)])([ \t]+)')
FENCE_RE = re.compile(r'^(`{3,}|~{3,})(.*)$')


def split_prefix(line: str):
    m = PREFIX_RE.match(line)
    return m.group(1), m.group(2)


def content_prefix(prefix: str, body: str) -> str:
    """The prefix that continuation lines of this line's block must carry."""
    m = ITEM_RE.match(body)
    if m:
        return prefix + ' ' * len(m.group(0))
    return prefix


def fence(prefix: str, tex: str, chain: bool = True) -> list[str]:
    tex = safe_tex(tex.strip('\n'))
    if chain:
        tex = split_chain(tex)
    lines = [prefix + '```math']
    lines += [prefix + ln if ln.strip() else prefix.rstrip() for ln in tex.strip('\n').split('\n')]
    lines.append(prefix + '```')
    return lines


def convert_math(text: str, warn) -> str:
    """Rewrite the formulas of one file.

    A displayed formula inside a list item needs special care.  GitHub turns a
    fenced math block into typeset math at the top level of a page, but not
    inside a list whose items also contain inline formulas (it is shown as a
    code listing instead).  So a displayed formula in a first-level list item
    is moved out to the top level: the list stops before it and resumes after
    it, keeping its numbering.  In a nested item, where moving it out would
    flatten the nesting, it is written as an inline formula in display style
    on a line of its own."""
    src = text.split('\n')
    out: list[str] = []
    i, n = 0, len(src)
    deindent = None  # width of the list item a displayed formula was moved out of
    items: list[tuple[int, int]] = []  # enclosing list items: (marker column, content column)

    def is_spaces(p: str) -> bool:
        return p != '' and p.strip(' ') == ''

    def track(line: str):
        """Keep `items` in step with the list items that enclose `line`."""
        if not line.strip() or '>' in split_prefix(line)[0]:
            return
        ind = len(line) - len(line.lstrip(' '))
        m = ITEM_RE.match(line[ind:])
        if m:
            while items and items[-1][0] >= ind:
                items.pop()
            items.append((ind, ind + len(m.group(0))))
        else:
            while items and items[-1][1] > ind:
                items.pop()

    def emit_display(prefix: str, tex: str):
        nonlocal deindent
        nested = sum(1 for _, col in items if col <= len(prefix)) > 1
        if is_spaces(prefix) and not nested:
            out.extend([''] + fence('', tex) + [''])
            deindent = len(prefix)
            items.clear()
        elif is_spaces(prefix):
            body = safe_tex(tex.strip())
            if '&' in body.replace(r'\&', '') or '\\\\' in body or '\n' in body:
                warn('displayed formula with rows inside a nested list item: ' + body[:60])
            out.extend(['', prefix + '$`\\displaystyle ' + ' '.join(body.split()) + '`$', ''])
        else:
            blank = prefix.rstrip()
            out.extend([blank] + fence(prefix, tex) + [blank])

    while i < n:
        line = src[i]
        if deindent is not None and line.strip():
            ind = len(line) - len(line.lstrip(' '))
            if ind >= deindent:
                line = line[deindent:]
            else:
                deindent = None
        track(line)
        prefix, body = split_prefix(line)
        fm = FENCE_RE.match(body)
        if fm:  # a fenced block: copy it through (math fences get the safe rewrite)
            ticks, info = fm.group(1), fm.group(2).strip()
            j = i + 1
            block = []
            while j < n:
                raw = src[j]
                if deindent is not None and raw.strip():
                    raw = raw[deindent:] if raw.startswith(' ' * deindent) else raw.lstrip(' ')
                b2 = split_prefix(raw)[1]
                if b2.startswith(ticks) and not b2[len(ticks):].strip():
                    break
                block.append(raw)
                j += 1
            if info == 'math':
                inner = '\n'.join(b[len(prefix):] if b.startswith(prefix) else b.lstrip() for b in block)
                if is_spaces(prefix):
                    emit_display(prefix, inner)
                else:
                    out.extend(fence(prefix, inner, chain=False))
            else:
                out.append(line)
                out.extend(block)
                if j < n:
                    out.append(prefix + ticks)
            i = j + 1
            continue
        stripped = body.strip()
        # ---- displayed formula on its own line(s) --------------------------
        if stripped == '$$':
            j = i + 1
            block = []
            while j < n and split_prefix(src[j])[1].strip() != '$$':
                block.append(split_prefix(src[j])[1])
                j += 1
            emit_display(prefix, '\n'.join(block))
            i = j + 1
            continue
        m = re.match(r'^\$\$(.+)\$\$$', stripped, flags=re.S)
        if m and '$$' not in m.group(1):
            emit_display(prefix, m.group(1))
            i += 1
            continue
        # ---- ordinary line: inline formulas ----------------------------------
        if '$' not in body:
            out.append(line)
            i += 1
            continue
        in_table = stripped.startswith('|')
        pieces = scan_inline(body, in_table, warn)
        if not in_table and any(k == 'math' and needs_display(v) for k, v in pieces):
            # a formula containing an environment is promoted to a displayed block
            cprefix = content_prefix(prefix, body)
            unnest = is_spaces(cprefix) and sum(1 for _, col in items if col <= len(cprefix)) <= 1
            tprefix = '' if unnest else cprefix
            cur: list[tuple[str, str]] = []
            first = True
            for kind, val in pieces + [('end', '')]:
                if kind == 'end' or (kind == 'math' and needs_display(val)):
                    s = render_inline(cur, False)
                    cur = []
                    if not first:
                        s = re.sub(r'^[ \t]*[.,;:][ \t]*', '', s)
                    if s.strip():
                        out.append(prefix + s.rstrip() if first else tprefix + s.strip())
                    first = False
                    if kind != 'end':
                        emit_display(cprefix, val)
                else:
                    cur.append((kind, val))
        else:
            out.append(prefix + render_inline(pieces, in_table))
        i += 1
    return '\n'.join(out)


# ----------------------------------------------------------------------------
# White space
# ----------------------------------------------------------------------------

def classify(body: str) -> str:
    s = body.strip()
    if not s:
        return 'blank'
    if re.match(r'^#{1,6}\s', s):
        return 'heading'
    if re.match(r'^(-{3,}|\*{3,}|_{3,})$', s):
        return 'rule'
    if FENCE_RE.match(s):
        return 'fence'
    if s.startswith('|'):
        return 'table'
    if ITEM_RE.match(s):
        return 'item'
    return 'text'


def add_whitespace(text: str, loosen_lists: bool = True) -> str:
    src = text.split('\n')
    out: list[str] = []
    in_fence = None
    prev_kind = 'blank'
    prev_prefix = ''
    prev_quote = False

    def blank(prefix_for_quote: str = ''):
        if out and out[-1].strip('> \t') != '':
            out.append(prefix_for_quote)

    for line in src:
        prefix, body = split_prefix(line)
        quote = '>' in prefix
        qprefix = prefix.rstrip() if quote else ''
        if in_fence is not None:
            out.append(line)
            if body.strip().startswith(in_fence) and not body.strip()[len(in_fence):].strip():
                in_fence = None
                prev_kind = 'fence-end'
            continue
        kind = classify(body)
        if quote and not body.strip():
            kind = 'blank'
        if kind == 'fence':
            blank(qprefix)
            out.append(line)
            in_fence = FENCE_RE.match(body.strip()).group(1)
            prev_kind, prev_prefix, prev_quote = 'fence', prefix, quote
            continue
        if kind == 'blank':
            if out and out[-1].strip('> \t') == '' and (('>' in out[-1]) == quote):
                continue  # collapse runs of blank lines
            out.append(prefix.rstrip() if quote else '')
            prev_kind = 'blank'
            continue
        if prev_quote != quote and prev_kind != 'blank':
            blank('')
            prev_kind = 'blank'
        if kind in ('heading', 'rule'):
            blank(qprefix)
            out.append(line)
        elif kind == 'table':
            if prev_kind != 'table':
                blank(qprefix)
            out.append(line)
        elif kind == 'item':
            if prev_kind in ('fence-end', 'heading', 'rule', 'table'):
                blank(qprefix)
            elif loosen_lists and prev_kind in ('item', 'text'):
                blank(qprefix)
            out.append(line)
        else:  # text
            if prev_kind in ('fence-end', 'heading', 'rule', 'table'):
                blank(qprefix)
            out.append(line)
        prev_kind, prev_prefix, prev_quote = kind, prefix, quote
    res = '\n'.join(out)
    res = re.sub(r'\n{3,}', '\n\n', res)
    return res.strip('\n') + '\n'


# ----------------------------------------------------------------------------
# Driver
# ----------------------------------------------------------------------------

def normalize(text: str, path: str = '', warn=lambda m: None) -> str:
    text = text.replace('\r\n', '\n')
    text = convert_math(text, warn)
    is_readme = os.path.basename(path).lower().startswith(('readme', 'changelog'))
    text = add_whitespace(text, loosen_lists=not is_readme)
    return text


def leftover_dollars(text: str) -> list[str]:
    """Lines that still contain a dollar sign outside the protected forms."""
    bad, in_fence = [], False
    for line in text.split('\n'):
        b = split_prefix(line)[1]
        if FENCE_RE.match(b.strip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        t = re.sub(r'\$`[^`]*`\$', '', b)
        t = re.sub(r'`[^`]*`', '', t)
        t = t.replace('\\$', '')
        if '$' in t:
            bad.append(line.strip()[:100])
    return bad


def main(argv):
    check = '--check' in argv
    files = [a for a in argv if not a.startswith('--')]
    if not files:
        res = subprocess.run(['git', 'ls-files', '*.md'], cwd=ROOT, capture_output=True, text=True)
        files = [os.path.join(ROOT, f) for f in res.stdout.split('\n') if f.strip()]
    changed, problems = 0, 0
    for f in files:
        old = open(f, encoding='utf-8').read()
        warnings: list[str] = []
        new = normalize(old, f, warnings.append)
        rel = os.path.relpath(f, ROOT)
        for w in warnings:
            print(f'  warning  {rel}: {w}')
        for b in leftover_dollars(new):
            problems += 1
            print(f'  stray $  {rel}: {b}')
        if new != old:
            changed += 1
            if check:
                print(f'  would rewrite {rel}')
            else:
                open(f, 'w', encoding='utf-8').write(new)
    print(f'{len(files)} files; {changed} {"need rewriting" if check else "rewritten"}; '
          f'{problems} stray dollar signs')
    return 1 if (check and changed) or problems else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
