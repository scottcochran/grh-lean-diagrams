"""Drawing a card and the arrows between cards.

Taken from riemann-diagrams' bp.py (Apache-2.0, same author): the Lean panel, the card, and the arrow router of a
grid. What a card says is the caller's; nothing here reads the proof.

  lean_block(sig, cols)      a Lean signature wrapped to a column count, for the formula panel
  node(canvas, ...)          a card: title, pill, Lean panel, a quotation in italics, bullets, footer
  arrows(canvas, ...)        the arrows between cards, routed through the lanes and gutters of a grid
  layers(keys, edges, ncols) rows for the cards of a graph: nothing above what it uses
"""
import collections
from xml.sax.saxutils import escape

import lib
from lib import MONO, MONO_EM, fill, fs, render_line, wrap


def band(c, x, y, title, sub=None):
    """A band's heading, with a paragraph under it. Returns the y below."""
    c.text(x, y + 22, title, 22, "ink", bold=True)
    if sub:
        return y + 40 + c.para(x, y + 36, c.x1 - x, sub, 14.5, "muted") + 14
    return y + 54


# ------------------------------------------------------------------------------------------------ Lean
def cells(s):
    """The width of s in cells of the code face: one per character it has, more for a symbol drawn from Noto
    Sans Math, which is wider than the cell."""
    return lib.em(s, "m") / MONO_EM


def lean_block(sig, cols, max_lines=9):
    """A Lean signature as formula lines (indent, text, is_comment), wrapped at `cols` cells (see cells()). A
    wrapped line continues four columns in from the line it came from."""
    out = []
    for src in sig.splitlines():
        src = src.rstrip()
        if not src:
            continue
        ind = len(src) - len(src.lstrip(" "))
        line, cur, cont = [], ind, ind
        words = []
        for w in src.strip().split(" "):          # an identifier longer than the panel is broken where it must be
            while len(w) > cols - ind - 4:
                words.append(w[:cols - ind - 4])
                w = w[cols - ind - 4:]
            words.append(w)
        for w in words:
            if line and cur + 1 + cells(w) > cols:
                out.append((cont, " ".join(line), False))
                cont = ind + 4
                line, cur = [w], cont + cells(w)
            else:
                cur += (1 if line else 0) + cells(w)
                line.append(w)
        out.append((cont, " ".join(line), False))
    if len(out) > max_lines:
        rest = len(out) - (max_lines - 1)
        out = out[:max_lines - 1] + [(out[max_lines - 1][0], f"… {rest} more lines", True)]
    return out


def lean_lines(lines, cols, max_lines=12):
    return lean_block("\n".join(lines), cols, max_lines)


def columns(w, pad=16, fpad=11, fsize=13.5):
    """How many monospace characters fit the formula panel of a card of width w."""
    return int((w - 2 * pad - 2 * fpad) / (MONO_EM * fsize))

# ------------------------------------------------------------------------------------------------ drawing
def mono_width(s, size, bold=False):
    return lib.mono_width(s, size, bold)


def mono_line(x, y, s, size, color="ink", bold=False, italic=False):
    """A line of code-font text. Registers itself for the overlap check."""
    lib.TEXT_BOXES.append((x, y - size * 0.75, x + mono_width(s, size, bold), y + size * 0.2, s))
    b = ' font-weight="bold"' if bold else ""
    it = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{MONO}" font-size="{size}"{b}{it} '
            f'xml:space="preserve" {fill(color)}>{escape(s)}</text>')


def formula_width(formula, size):
    return max(mono_width(" " * ind + t, size) for ind, t, _ in formula) if formula else 0


def node(c, x, y, w, name, accent, formula, pill=None, say=None, bullets=(), foot=(), h=None, draw=True,
         size=13.5, fsize=13.5, tsize=17, pad=16, dash=None, title_mono=False, anchor=None, href=None):
    """A card. formula: lean_block() output. say: a rich string set in italics. bullets and foot: rich strings.
    anchor: a declaration's full name, a file's module name or a word's slug, set as the id of a group around the
    card, so that poster.svg#id lands on it.
    href: a poster of the set; the card's frame, title and pill become a link to it (not the body, whose id
    runs are links of their own: SVG does not nest <a>).
    Returns the height; draw=False measures only."""
    inner = w - 2 * pad
    lead, flead, fpad = round(size * 1.42, 1), round(fsize * 1.5, 1), 11
    pw = lib.text_width(pill, 11.5, bold=True) + 18 + 12 if pill else 0
    while True:                 # a long title is set smaller, down to 15 px, then wrapped to two lines, then fails
        if title_mono:
            tlines = [[(name, "b", None)]]
            tw = mono_width(name, tsize, bold=True) + pw
        else:
            tlines = wrap(name, inner - pw, tsize, bold=True)
            tw = max(lib.line_width(ln, tsize) for ln in tlines) + pw
        if tw <= inner + 0.5 and len(tlines) <= 2:
            break
        if tsize <= 15:
            raise ValueError(f"node {name}: the title needs {tw:.0f} px or {len(tlines)} lines, the card has {inner:.0f}")
        tsize -= 1
    theight = tsize + (tsize + 4) * (len(tlines) - 1)
    need = formula_width(formula, fsize) + 2 * fpad
    if need > inner + 0.5:
        raise ValueError(f"node {name}: formula needs {need:.0f} px, the card has {inner:.0f}")
    say_lines = wrap(say, inner - 4, size, italic=True) if say else []
    blines = [wrap(b, inner - lib.width("•  ", size), size) for b in bullets]
    flines = [wrap(f, inner, size - 1) for f in foot]
    panel_h = len(formula) * flead + 2 * fpad - 5 if formula else 0
    hh = pad + theight + 12 + (panel_h + 12 if formula else 0)
    if say_lines:
        hh += len(say_lines) * lead + 8
    for ls in blines:
        hh += len(ls) * lead + 3
    if flines:
        hh += 10 + sum(len(ls) * round((size - 1) * 1.42, 1) + 2 for ls in flines)
    hh += pad - 6
    if h is not None:
        hh = max(h, hh)
    if not draw:
        return hh
    if anchor:
        c.add(f'<g id="{anchor}">')
        c.anchors.append(anchor)
        c.out.append(lib.halo(x, y, w, hh, accent))     # the frame shown when a link opens this card
    c.blocks.append((x, y, x + w, y + hh, "node " + name))
    if href:
        c.add(f'<a href="{href}">')
    c.rect(x, y, w, hh, accent, dash=dash)
    if title_mono:
        c.add(mono_line(x + pad, y + pad + tsize - 3, name, tsize, accent, bold=True))
    else:
        for i, ln in enumerate(tlines):
            c.add(render_line(x + pad, y + pad + tsize - 3 + i * (tsize + 4), ln, tsize, accent, bold=True))
    if pill:
        c.pill(x + w - pad, y + pad - 3, pill, accent, 11.5, anchor="end", solid=True)
    if href:
        c.add("</a>")
    cy = y + pad + theight + 12
    if formula:
        c.add(f'<rect x="{x + pad:.1f}" y="{cy:.1f}" width="{inner:.1f}" height="{panel_h:.1f}" rx="6" '
              f'{fs("bg", "line")} stroke-width="1"/>')
        for i, (ind, t, is_comment) in enumerate(formula):
            ly = cy + fpad + fsize - 1 + i * flead
            lx = x + pad + fpad + ind * MONO_EM * fsize
            c.add(mono_line(lx, ly, t, fsize, "faint" if is_comment else "ink", italic=is_comment))
        cy += panel_h + 12
    if say_lines:
        for ln in say_lines:
            c.add(render_line(x + pad + 2, cy + size - 1, ln, size, "muted", italic=True))
            cy += lead
        cy += 8
    for ls in blines:
        for i, ln in enumerate(ls):
            if i == 0:
                c.add(render_line(x + pad, cy + size - 1, [("•", "b", None)], size, accent))
            c.add(render_line(x + pad + lib.width("•  ", size), cy + size - 1, ln, size, "ink"))
            cy += lead
        cy += 3
    if flines:
        fy = y + hh - pad + 6 - sum(len(ls) * round((size - 1) * 1.42, 1) + 2 for ls in flines)
        c.line(x + pad, fy - 6, x + w - pad, fy - 6, "line", sw=1)
        for ls in flines:
            for ln in ls:
                c.add(render_line(x + pad, fy + size - 2, ln, size - 1, "muted"))
                fy += round((size - 1) * 1.42, 1)
            fy += 2
    if anchor:
        c.add("</g>")
    return hh


# ------------------------------------------------------------------------------------------------ arrows
def arrows(c, pos, rowof, edges, accent, vg, g, x0, x1, ncols, colx, dashed=(), labels=None, thin=()):
    """Draw every (a, b) of `edges` as an arrow from the bottom (or top) of card a to the top of card b: a is
    drawn above b, or in the same row. Adjacent cards in a row are joined across the gutter; other pairs in a row
    go over the lane above; cards one row apart go through the lane between; farther pairs drop through a free
    gutter, or round a margin. Edges sharing a lane or a gutter are staggered. `labels`: (a, b) -> text set on
    the arrow's lane segment. `dashed`: the edges drawn dashed, in amber. `thin`: the edges drawn thin."""
    labels = labels or {}
    rows = {}
    for k, r in rowof.items():
        rows.setdefault(r, []).append(k)
    top = {r: min(pos[k][1] for k in ks) for r, ks in rows.items()}
    bot = {r: max(pos[k][1] + pos[k][3] for k in ks) for r, ks in rows.items()}

    def cx(k):
        return pos[k][0] + pos[k][2] / 2

    outs, ins = {}, {}
    for a, b in edges:
        outs.setdefault(a, []).append(b)
        ins.setdefault(b, []).append(a)

    def spread(k, others):
        srt = sorted(set(others), key=lambda o: (cx(o), o))
        x, _, w, _ = pos[k]
        return {o: x + w * (i + 1) / (len(srt) + 1) for i, o in enumerate(srt)}

    ex = {a: spread(a, bs) for a, bs in outs.items()}
    en = {b: spread(b, as_) for b, as_ in ins.items()}

    gutter_x = [colx(i) - g / 2 for i in range(1, ncols)]

    def gutter_free(gx, r):
        return all(not (pos[k][0] < gx < pos[k][0] + pos[k][2]) for k in rows.get(r, []))

    plans = []                 # (kind, a, b, data)
    lane_use, gutter_use = {}, {}
    for a, b in edges:
        ra, rb = rowof[a], rowof[b]
        if ra > rb:
            raise ValueError(f"arrow {a} -> {b}: {a} is drawn below {b}")
        if ra == rb:
            xa, _, wa, _ = pos[a]
            xb, _, wb, _ = pos[b]
            if abs(xa + wa + g - xb) < 1 or abs(xb + wb + g - xa) < 1:
                plans.append(("across", a, b, None))
            else:
                lane_use.setdefault(ra - 1, []).append((a, b))
                plans.append(("over", a, b, ra - 1))
        elif rb == ra + 1:
            lane_use.setdefault(ra, []).append((a, b))
            plans.append(("down", a, b, ra))
        else:
            free = [gx for gx in gutter_x if all(gutter_free(gx, r) for r in range(ra + 1, rb))]
            free += [x0 - 28, x1 + 28]
            gx = min(free, key=lambda v: abs(v - ex[a][b]))
            lane_use.setdefault(ra, []).append((a, b))
            lane_use.setdefault(rb - 1, []).append((a, b))
            gutter_use.setdefault(gx, []).append((a, b))
            plans.append(("drop", a, b, gx))

    def lane_y(r, a, b):
        es = sorted(lane_use[r], key=lambda e: (ex[e[0]][e[1]], e))
        i, n = es.index((a, b)), len(es)
        if r < 0 or r not in bot:
            base = top[r + 1] - vg
        else:
            base = bot[r]
        return base + vg * (i + 1) / (n + 1)

    def gx_of(gx, a, b):
        es = sorted(gutter_use[gx])
        i, n = es.index((a, b)), len(es)
        return gx + (i - (n - 1) / 2) * min(10, 56 / n)

    for kind, a, b, data in plans:
        acc = "amber" if (a, b) in dashed else accent(a)
        dash = "7 5" if (a, b) in dashed else None
        sw = 1.1 if (a, b) in thin else 2
        lab = {"label": labels[(a, b)], "lpos": 0.5} if (a, b) in labels else {}
        lab["sw"] = sw
        xa, ya, wa, ha = pos[a]
        xb, yb, wb, hb = pos[b]
        if kind == "across":
            yy = ya + 100
            pts = [(xa + wa, yy), (xb, yy)] if xa < xb else [(xa, yy), (xb + wb, yy)]
            c.arrow(pts, acc, dash=dash, **lab)
        elif kind == "over":
            ly = lane_y(data, a, b)
            c.arrow([(ex[a][b], ya), (ex[a][b], ly), (en[b][a], ly), (en[b][a], yb)], acc, dash=dash, **lab)
        elif kind == "down":
            ly = lane_y(data, a, b)
            if abs(ex[a][b] - en[b][a]) < 2:
                c.arrow([(ex[a][b], ya + ha), (en[b][a], yb)], acc, dash=dash, **lab)
            else:
                c.arrow([(ex[a][b], ya + ha), (ex[a][b], ly), (en[b][a], ly), (en[b][a], yb)], acc, dash=dash,
                        **lab)
        else:
            gx = gx_of(data, a, b)
            l1, l2 = lane_y(rowof[a], a, b), lane_y(rowof[b] - 1, a, b)
            c.arrow([(ex[a][b], ya + ha), (ex[a][b], l1), (gx, l1), (gx, l2), (en[b][a], l2), (en[b][a], yb)], acc,
                    dash=dash, **lab)


# ------------------------------------------------------------------------------------------------ layout
def layers(keys, edges, ncols, order):
    """-> rows: a list of lists of (key, column). `edges` are (used, user) pairs between `keys`. A card's row is as
    high as what it uses allows: the cards that use nothing drawn are in the first row, and every other card is
    below all it uses. A row wider than the grid sends the cards with the most slack downward, never to the row of
    a card that uses them, and is cut into rows of `ncols` if it is still too wide. A card's column follows the
    cards it uses. `order`: key -> its place in the source's own order, the tie-break."""
    users = {k: set() for k in keys}
    uses = {k: set() for k in keys}
    for a, b in edges:
        users[a].add(b)
        uses[b].add(a)
    rowno = {}

    def d(k):                               # the longest chain of drawn cards above k
        if k not in rowno:
            rowno[k] = 0 if not uses[k] else 1 + max(d(a) for a in sorted(uses[k], key=order))
        return rowno[k]

    for k in keys:
        d(k)
    last = max(rowno.values())
    count = collections.Counter(rowno.values())
    for r in range(last + 1):
        while count[r] > ncols:
            movable = []
            for k in keys:
                if rowno[k] != r:
                    continue
                hi = min([rowno[b] for b in users[k]] + [last + 1]) - 1
                dest = [q for q in range(r + 1, hi + 1) if count[q] < ncols]
                if dest:
                    movable.append((hi - r, order(k), k, dest[0]))
            if not movable:
                break
            movable.sort(key=lambda t: (-t[0], t[1]))
            _, _, k, q = movable[0]
            count[r] -= 1
            count[q] += 1
            rowno[k] = q
    logical = collections.defaultdict(list)
    for k in keys:
        logical[rowno[k]].append(k)
    rows, col = [], {}
    for r in sorted(logical):                        # from the top down, so what a card uses is placed first
        ks = logical[r]

        def bary(k):
            us = [col[a] for a in sorted(uses[k], key=order) if a in col]
            return sum(us) / len(us) if us else None

        ks.sort(key=order)
        for i in range(0, len(ks), ncols):
            chunk = ks[i:i + ncols]
            free = (ncols - len(chunk)) // 2         # a short row with nothing above it is centred
            want = {k: bary(k) for k in chunk}
            taken, row = set(), []
            for j, k in enumerate(sorted(chunk, key=lambda k: (want[k] is None, want[k] or 0, order(k)))):
                w = round(want[k]) if want[k] is not None else free + j
                w = max(0, min(ncols - 1, w))
                cands = [w] + [x for step in range(1, ncols) for x in (w + step, w - step)]
                c_ = next(x for x in cands if 0 <= x < ncols and x not in taken)
                taken.add(c_)
                col[k] = c_
                row.append((k, c_))
            rows.append(sorted(row, key=lambda t: t[1]))
    return rows
