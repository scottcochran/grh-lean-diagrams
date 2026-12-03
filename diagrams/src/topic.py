"""A folder poster: every file of one folder of the proof as a card, laid out from the folder's own import lines.

The layout is computed (cards.layers): a file's row is below the rows of the files it imports, as high as they
allow, so the files that import nothing drawn are at the top and the last file is at the foot. The arrows are the `import`
lines between the drawn files, and the build fails if they are not exactly the module's EXPECTED. An import that
another chain of imports already implies is drawn thin. The table at the foot lists the files outside the folder
that the drawn files import, which must be the module's OUTSIDE.

`build` draws a folder with a title, subtitle and legend its module writes (R3). `folder_poster` draws a folder
alone, with the title the guide gives its topic and a subtitle filled from the guide's sections and the import
lines (R4 to R7). FOLDER_POSTER says which poster draws which folder: R2 links a folder's card by it."""
import collections

import grh
import lib
from cards import arrows as draw_arrows
from cards import band, columns, layers, lean_block, node
from grh import abridge, code, linked, rich
from lib import Canvas

W = 3400
G = 64
VG = 96
S = 13.5
NCOLS = 5
# The folder each folder poster draws. A module whose id is not its folder's here fails the build.
FOLDER_POSTER = {"New/Reduction": "R3", "New/Derivatives": "R4", "New/Determinant": "R5", "New/OneLift": "R6",
                 "New/Appendix": "R7"}


def file_card(p, q, w, inside, outside_of, users_in, users_out):
    """The card for one file: its title, the signature of its last theorem, the opening of its head, and its
    imports. `inside`: the drawn files, in order."""
    f = p.files[q]
    kinds = collections.Counter(d.kind for d in f.decls)
    theorems = [d for d in f.decls if d.kind == "theorem"]
    formula, shown = [], None
    if theorems:
        shown = theorems[-1]
        formula = lean_block("\n".join(shown.sig), columns(w), 7)
    paras = f.paragraphs()
    say = abridge(rich(paras[0]), 420) if paras else None
    bullets = []
    if theorems:
        bullets.append(f"**Theorems** ({len(theorems)}) " + grh.names([d.written for d in theorems], 6))
    elif f.decls:
        bullets.append("The file marks none of its declarations as a `theorem`.")
    if f.title is None:
        bullets.append("The file has no head: it is one of the two a reader is asked to read whole.")
    imp_in = [i for i in inside if i in f.imports]
    out = outside_of[q]
    foot = ["**Imports** " + (grh.names(imp_in, 12) if imp_in else "no file drawn here")
            + (" · and from outside: " + ", ".join(f"`{k}` {n}" for k, n in out) if out else "")]
    foot.append("**Imported by** " + (grh.names(users_in[q], 12) if users_in[q] else "no file drawn here")
                + (f" · and {users_out[q]} file{'s' if users_out[q] != 1 else ''} outside" if users_out[q] else ""))
    count = ", ".join(f"{kinds[k]} {k}{'s' if kinds[k] != 1 and k != 'class' else ''}" for k in grh.KINDS if kinds[k])
    foot.append(f"**Declarations** {count or 'none'} · the longest chain of imports below it has {p.depth(q) + 1} files")
    if shown:
        foot.append(f"**Lean panel** the file's last theorem, {linked(p.decl_url(shown), code(shown.name, 60))}, "
                    f"line {shown.line}")
    foot.append(linked(p.file_url(q), code(f"{grh.EDITION}/src/{q}.lean", 70)))
    parts = q.split("/")
    sub = parts[2] if len(parts) > 3 else ("top" if len(parts) < 3 else "—")
    pill = (f"{sub} · " if sub not in ("—", "top") else "") + f"{f.code_lines:,} lines"
    return dict(anchor=f.module, name=rich(f.title) if f.title else f"{q}.lean", accent=grh.accent(q), pill=pill,
                formula=formula, say=say, bullets=bullets, foot=foot, title_mono=f.title is None)


def build(ident, folder, also, expected, outside, title, subtitle, legend):
    """The poster of `folder`, with the files of `also` drawn beside its own."""
    p = grh.load()
    inside = p.under(folder) + [q for q in also]
    for q in inside:
        if q not in p.files:
            raise ValueError(f"{ident} draws {q}, which the tree does not have")
    drawn = set(inside)
    edges = [(i, q) for q in inside for i in inside if i in p.files[q].imports]
    if set(edges) != set(expected):
        raise ValueError(f"{ident}: the arrows and the import lines differ: {sorted(set(edges) ^ set(expected))}")
    # the files outside that the drawn files import, with their importers among the drawn
    out_files = collections.defaultdict(list)
    for q in inside:
        for i in p.files[q].imports:
            if i not in drawn:
                out_files[i].append(q)
    if sorted(out_files) != sorted(outside):
        raise ValueError(f"{ident}: the files imported from outside {folder} and OUTSIDE differ: "
                         f"{sorted(set(out_files) ^ set(outside))}")
    outside_of = {}
    for q in inside:
        cnt = collections.Counter(p.folder(i) for i in p.files[q].imports if i not in drawn)
        outside_of[q] = sorted(cnt.items(), key=lambda t: (-t[1], t[0]))
    users_in = {q: [u for u in inside if q in p.files[u].imports] for q in inside}
    users_out = {q: sum(1 for u in p.importers[q] if u not in drawn) for q in inside}
    # an import another chain of imports implies
    succ = collections.defaultdict(set)
    for a, b in edges:
        succ[a].add(b)

    def reaches(a, b, skip):
        seen, todo = set(), [x for x in succ[a] if (a, x) != skip]
        while todo:
            x = todo.pop()
            if x == b:
                return True
            if x not in seen:
                seen.add(x)
                todo.extend(succ[x])
        return False

    thin = {(a, b) for a, b in edges if reaches(a, b, (a, b))}

    c = Canvas(ident, title, subtitle, W,
               f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): for every drawn file, its head "
               "(title and opening), its `import` lines, the signature of its last theorem and the keywords of its "
               "declarations; `CONTENTS.md` for the order. The layout, the counts and the abridgements are the "
               "diagram's own, computed or cut as marked.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1
    CW = (X1 - X0 - (NCOLS - 1) * G) / NCOLS

    def colx(i):
        return X0 + i * (CW + G)

    order = {q: i for i, q in enumerate(inside)}
    rows = layers(inside, edges, NCOLS, order.__getitem__)
    y = band(c, X0, c.y, f"1 · The files of `{folder}`, each below the files it imports",
             "**Read it from the top down**: a file is drawn below every drawn file it imports, as high as they "
             "allow, so the files in the first row import nothing drawn here. **An arrow from A to B**: B has "
             "the line `import A`. A thin arrow is an import that a chain of other drawn imports already implies. "
             "The title is the title in the file's head, the line in italics the opening of that head, the Lean "
             "panel the signature of the last declaration the file marks as a `theorem`.")
    y += c.legend(X0, y, legend + [("arrow", "muted", "A → B: B imports A (the arrow takes A's colour)"),
                                   ("arrow", "muted", "thin: implied by other imports drawn here", None, 1.1)],
                  title="Legend") + 26
    pos, rowof = {}, {}
    for r, row in enumerate(rows):
        items = [(q, col, file_card(p, q, CW, inside, outside_of, users_in, users_out)) for q, col in row]
        hh = max(node(c, 0, 0, CW, draw=False, **kw) for _, _, kw in items)
        for q, col, kw in items:
            node(c, colx(col), y, CW, h=hh, **kw)
            pos[q], rowof[q] = (colx(col), y, CW, hh), r
        y += hh + VG
    y -= VG
    draw_arrows(c, pos, rowof, edges, grh.accent, VG, G, X0, X1, NCOLS, colx, thin=thin)

    # ---------------------------------------------------------------------------------- the foot: what comes in
    y += 60
    y = band(c, X0, y, f"2 · What the drawn files import from outside `{folder}`",
             f"{len(out_files)} files, each with its title as its own head gives it and the drawn files that "
             "import it. These are where the rest of the proof enters the folder.")
    tw = [560, 1100, 130]
    tw.append(X1 - X0 - sum(tw))
    trows = []
    for i in sorted(out_files, key=lambda i: (list(grh.FOLDER_ACCENT).index(p.folder(i))
                                              if p.folder(i) in grh.FOLDER_ACCENT else 99, i)):
        f = p.files[i]
        trows.append({"cells": [f"`{i}`", rich(f.title or "no head"), f"{f.code_lines:,}",
                                ", ".join(f"`{q}`" for q in out_files[i])],
                      "accent": grh.accent(i)})
    c.table(X0, y, [("File", tw[0]), ("Title, from its head", tw[1]), ("Lines of code", tw[2]),
                    ("Imported by, among the drawn files", tw[3])], trows, size=S)
    return c


def folder_poster(ident, folder, expected, outside):
    """The poster of one folder of the argument, alone. The title is the title of the guide's topic; the subtitle
    is filled from the guide's sections of it and from the import lines."""
    p = grh.load()
    if FOLDER_POSTER.get(folder) != ident:
        raise ValueError(f"{ident} draws {folder}, which topic.FOLDER_POSTER gives to {FOLDER_POSTER.get(folder)}")
    topics = [t for t in p.topics if t["folder"] == folder]
    if len(topics) != 1:
        raise ValueError(f"{ident}: GUIDE.md has {len(topics)} topics for {folder}; re-read its list of topics")
    t = topics[0]
    files = p.under(folder)
    drawn = set(files)
    users = sorted({u for q in files for u in p.importers[q] if u not in drawn})
    by = collections.Counter(p.folder(u) for u in users)
    by = sorted(by.items(), key=lambda kv: (-kv[1], kv[0]))
    secs = "; ".join(f"{s['title']} ({', '.join(f'`{n}`' for n in s['names'])})" for s in t["subs"])
    n = len(t["subs"])
    others = sorted(i for i in FOLDER_POSTER.values() if i != ident)
    subtitle = (
        f"`{folder}` is the topic \"{t['title']}\" of the proof's guide, `GUIDE.md`, which gives it "
        f"{n} section{'s' if n != 1 else ''}: {secs}. This diagram draws its {len(files)} files, "
        f"{p.code_lines(files):,} lines of code, one card each, in the order their `import` lines give. "
        f"The {len(outside)} files outside the folder that they import are listed at the foot. "
        + (f"{len(users)} files outside the folder import one of its files: "
           + ", ".join(f"{k} of `{f}`" for f, k in by) + ". " if users else
           "No file outside the folder imports one of its files. ")
        + f"Diagram R2 draws the folders, and {', '.join(others[:-1])} and {others[-1]} draw other folders the "
        "same way. **No Lean was built** for this diagram: an arrow is an `import` line, which says that a file "
        "may use another, not what it uses, and a card says what a file's head and its last theorem state, not "
        "that anything is proved.")
    return build(ident, folder, [], expected, outside, f"{t['title']}, file by file: the files of `{folder}`",
                 subtitle, [("box", grh.FOLDER_ACCENT[folder], f"`{folder}`")])
