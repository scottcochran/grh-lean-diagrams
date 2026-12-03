"""What F5 and F6 share: the families' colours, numbers as text, and bars.

Taken from riemann-diagrams' tactics.py (Apache-2.0, same author), with the colours given to the nine families
that hold the most steps here."""
import grh
from lib import fill, text_width

# The families in the order drawn, each with its accent. The last four are drawn as one, "other", where a bar has
# room for ten parts only. The hues tell the families apart and carry no other meaning; they are not the folders'
# colours of the other posters.
FAMILY_ACCENT = {
    "structure": "grey", "simp": "teal", "rewriting": "blue", "order": "amber", "search": "green",
    "logic": "pink", "algebra": "violet", "analysis": "red", "combinators": "brown",
    "casts": "faint", "trust": "faint", "left-in": "faint", "unclassified": "faint",
}
MAIN = [f for f, a in FAMILY_ACCENT.items() if a != "faint"]
OTHER = [f for f, a in FAMILY_ACCENT.items() if a == "faint"]


def fmt(n):
    return f"{n:,}"


def pct(n, of):
    """n of `of` as a percentage to one decimal, rounded down; "0%" for none and "under 0.1%" for a trace."""
    if not n:
        return "0%"
    t = n * 1000 // of
    return f"{t // 10}.{t % 10}%" if t else "under 0.1%"


def source(p, edition, file, line=None):
    """A file of an edition at the pin, by its path from the top of the edition, as lean-tactics.json gives it."""
    return f"{grh.REPO_URL}/blob/{p.full}/{edition}/{file}" + (f"#L{line}" if line else "")


def bars(c, x, y, w, rows, labelw, size=13.5, rowh=30, mono=False, top=None, textw=330):
    """One bar per row, to scale against `top`, or the largest value. rows: (label, value, accent, text after the
    bar). Fails when a label or the text after a bar is wider than its room, since nothing wraps here. Returns
    the height."""
    top = top or max(r[1] for r in rows) or 1
    bw = w - labelw - textw
    for i, (label, value, accent, after) in enumerate(rows):
        cy = y + i * rowh
        lab = f"`{label}`" if mono else label
        if text_width(lab, size, bold=not mono) > labelw - 10 or text_width(after, size) > textw - 14:
            raise ValueError(f"tactics.bars: {label!r} or the text after its bar does not fit: widen labelw or textw")
        c.text(x, cy + rowh / 2 + size * 0.35, lab, size, "ink", bold=not mono)
        c.add(f'<rect x="{x + labelw:.1f}" y="{cy + 5:.1f}" width="{bw:.1f}" height="{rowh - 10}" rx="3" '
              f'{fill("line")}/>')
        if value:
            c.add(f'<rect x="{x + labelw:.1f}" y="{cy + 5:.1f}" width="{max(bw * value / top, 2):.1f}" '
                  f'height="{rowh - 10}" rx="3" {fill(accent)}/>', cy + rowh)
        c.text(x + labelw + bw + 14, cy + rowh / 2 + size * 0.35, after, size, "muted")
    return len(rows) * rowh


def stacked(c, x, y, w, rows, labelw, size=13.5, rowh=34, mono=False, textw=250):
    """One bar per row, each the whole width, cut by family. rows: (label, {family: steps}, text after the bar).
    Returns the height."""
    bw = w - labelw - textw
    for i, (label, fams, after) in enumerate(rows):
        cy = y + i * rowh
        lab = f"`{label}`" if mono else label
        if text_width(lab, size, bold=not mono) > labelw - 10 or text_width(after, size) > textw - 14:
            raise ValueError(f"tactics.stacked: {label!r} or the text after its bar does not fit")
        c.text(x, cy + rowh / 2 + size * 0.35, lab, size, "ink", bold=not mono)
        total = sum(fams.values())
        parts = [(f, fams.get(f, 0)) for f in MAIN] + [("other", sum(fams.get(f, 0) for f in OTHER))]
        cx = x + labelw
        for f, n in parts:
            pw = bw * n / total if total else 0
            if pw > 0:
                c.add(f'<rect x="{cx:.1f}" y="{cy + 5:.1f}" width="{pw:.1f}" height="{rowh - 10}" '
                      f'{fill(FAMILY_ACCENT.get(f, "faint"))}/>', cy + rowh)
            cx += pw
        c.text(x + labelw + bw + 14, cy + rowh / 2 + size * 0.35, after, size, "muted")
    return len(rows) * rowh


def swatches(c, x, y, size=13.5):
    """The key to a stacked bar: one swatch per part, in the order drawn. Returns the height."""
    cx = x
    for f in MAIN + ["other"]:
        lab = f if f != "other" else "other: " + ", ".join(OTHER)
        c.add(f'<rect x="{cx:.1f}" y="{y + 1:.1f}" width="26" height="{size + 3}" rx="3" '
              f'{fill(FAMILY_ACCENT.get(f, "faint"))}/>')
        c.text(cx + 34, y + size, lab, size, "muted")
        cx += 34 + text_width(lab, size) + 30
    c.ymax = max(c.ymax, y + size + 6)
    return size + 6


def mix(v):
    """An area's or an edition's steps by family, the unclassified among them."""
    return dict(v["families"], unclassified=v["unclassified"])
