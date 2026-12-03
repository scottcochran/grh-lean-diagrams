"""A folder poster: every file of one folder of the proof as a card, laid out from the folder's own import lines.

The layout is computed (cards.layers): a file's row is below the rows of the files it imports, as high as they
allow, so the files that import nothing drawn are at the top and the last file is at the foot. The arrows are the `import`
lines between the drawn files, and the build fails if they are not exactly the module's EXPECTED. An import that
another chain of imports already implies is drawn thin. The table at the foot lists the files outside the folder
that the drawn files import, which must be the module's OUTSIDE.

`build` draws a folder with a title, subtitle and legend its module writes (R3). `folder_poster` draws a folder
alone, with the title the guide gives its topic and a subtitle filled from the guide's sections and the import
lines (R4 to R7). `section_poster` draws a folder too large for a card per file: a card for each section of
the guide with its files listed, and a table of the import lines between the sections (R8 to R10). FOLDER_POSTER
says which poster draws which folder: R2 links a folder's card by it."""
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
                 "New/Appendix": "R7", "New/UpperBound": "R8", "New/Spanning": "R9", "New/Congruences": "R10"}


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
    others = sorted((i for i in FOLDER_POSTER.values() if i != ident), key=lambda i: int(i[1:]))
    subtitle = (
        f"`{folder}` is the topic \"{t['title']}\" of the proof's guide, `GUIDE.md`, which gives it "
        f"{n} section{'s' if n != 1 else ''}: {secs}. This diagram draws its {len(files)} files, "
        f"{p.code_lines(files):,} lines of code, one card each, in the order their `import` lines give. "
        f"The {len(outside)} files outside the folder that they import are listed at the foot. "
        + (f"{len(users)} files outside the folder import one of its files: "
           + ", ".join(f"{k} of `{f}`" for f, k in by) + ". " if users else
           "No file outside the folder imports one of its files. ")
        + f"Diagram R2 draws the folders, and {', '.join(others[:-1])} and {others[-1]} draw the other folders, "
        "file by file or section by section. **No Lean was built** for this diagram: an arrow is an `import` line, which says that a file "
        "may use another, not what it uses, and a card says what a file's head and its last theorem state, not "
        "that anything is proved.")
    return build(ident, folder, [], expected, outside, f"{t['title']}, file by file: the files of `{folder}`",
                 subtitle, [("box", grh.FOLDER_ACCENT[folder], f"`{folder}`")])


def _topic(p, ident, folder):
    if FOLDER_POSTER.get(folder) != ident:
        raise ValueError(f"{ident} draws {folder}, which topic.FOLDER_POSTER gives to {FOLDER_POSTER.get(folder)}")
    topics = [t for t in p.topics if t["folder"] == folder]
    if len(topics) != 1:
        raise ValueError(f"{ident}: GUIDE.md has {len(topics)} topics for {folder}; re-read its list of topics")
    return topics[0]


def section_poster(ident, folder, files_expected, imports_expected, outside):
    """The poster of a folder by the sections the guide gives its topic: a card for each section with its files,
    a table of the `import` lines between the sections, and the files imported from outside. A section is named
    by the one subfolder or file the guide names for it."""
    p = grh.load()
    t = _topic(p, ident, folder)
    files = p.under(folder)
    drawn = set(files)
    short, sec_of, members = {}, {}, collections.defaultdict(list)
    for s in t["subs"]:
        if len(s["names"]) != 1:
            raise ValueError(f"{ident}: GUIDE.md names {s['names']} for the section {s['title']!r}, not one name")
        short[s["title"]] = s["names"][0]
    for q in files:
        title = p.contents[q]["section"][0]
        if title not in short:
            raise ValueError(f"{ident}: CONTENTS.md puts {q} in the section {title!r}, which GUIDE.md does not have")
        if not (q + "/").startswith(f"{folder}/{short[title]}/"):
            raise ValueError(f"{ident}: {q} is in the section {title!r} and not under {folder}/{short[title]}")
        sec_of[q] = short[title]
        members[short[title]].append(q)
    order = [short[s["title"]] for s in t["subs"]]
    got_files = {k: len(members[k]) for k in order}
    if got_files != files_expected or list(got_files) != list(files_expected):
        raise ValueError(f"{ident}: the sections and their files are {got_files}, the diagram says FILES "
                         f"{files_expected}")
    cross = {k: collections.Counter() for k in order}
    within = collections.Counter()
    out_files = collections.defaultdict(collections.Counter)
    out_by = {k: collections.Counter() for k in order}
    for q in files:
        for i in p.files[q].imports:
            if i not in drawn:
                out_files[i][sec_of[q]] += 1
                out_by[sec_of[q]][p.folder(i)] += 1
            elif sec_of[i] == sec_of[q]:
                within[sec_of[q]] += 1
            else:
                cross[sec_of[q]][sec_of[i]] += 1
    got = {k: dict(sorted(cross[k].items())) for k in order}
    if got != imports_expected:
        raise ValueError(f"{ident}: the import lines between sections and IMPORTS differ for "
                         f"{[k for k in order if got[k] != imports_expected.get(k)]}")
    if sorted(out_files) != sorted(outside):
        raise ValueError(f"{ident}: the files imported from outside {folder} and OUTSIDE differ: "
                         f"{sorted(set(out_files) ^ set(outside))}")
    users_out = {k: sorted({u for q in members[k] for u in p.importers[q] if u not in drawn}) for k in order}
    users = sorted({u for k in order for u in users_out[k]})
    by = collections.Counter(p.folder(u) for u in users)
    by = sorted(by.items(), key=lambda kv: (-kv[1], kv[0]))
    others = sorted((i for i in FOLDER_POSTER.values() if i != ident), key=lambda i: int(i[1:]))
    n_cross = sum(sum(v.values()) for v in got.values())
    both = [(a, b) for i, a in enumerate(order) for b in order[i + 1:] if b in got[a] and a in got[b]]
    acc = grh.FOLDER_ACCENT[folder]

    c = Canvas(ident, f"{t['title']}, section by section: the files of `{folder}`",
               f"`{folder}` is the topic \"{t['title']}\" of the proof's guide, `GUIDE.md`, which gives it "
               f"{len(order)} sections. The folder has {len(files)} files and {p.code_lines(files):,} lines of code, "
               "too many for a card each, so this diagram draws a card for each section, with the title of every "
               "file in it, and counts the `import` lines: inside a section, between sections, and from outside "
               f"the folder. The {len(outside)} files outside the folder that its files import are listed at the "
               "foot. "
               + (f"{len(users)} files outside the folder import one of its files: "
                  + ", ".join(f"{k} of `{f}`" for f, k in by) + ". " if users else
                  "No file outside the folder imports one of its files. ")
               + f"Diagram R2 draws the folders, and {', '.join(others[:-1])} and {others[-1]} draw the other "
               "folders, file by file or section by section. **No Lean was built** for this diagram: an `import` "
               "line says that a file may use another, not what it uses, and a title says what a file's head says "
               "the file holds, not that anything is proved.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): `GUIDE.md` for the topic "
               "and its sections, `CONTENTS.md` for the files of each section, their order, titles and lines of "
               "code, and the `import` lines of every file. The counts are the diagram's own.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1
    ncols = 3
    CW = (X1 - X0 - (ncols - 1) * G) / ncols
    anchor = {k: f"{folder}/{k}".replace("/", ".") for k in order}
    c.aliases.update(anchor)

    def counted(cnt):
        return ", ".join(f"`{k}` {n}" for k, n in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])))

    y = band(c, X0, c.y, f"1 · The {len(order)} sections of `{folder}`, in the guide's order",
             "**A card is a section**: its title as `GUIDE.md` and `CONTENTS.md` give it, the subfolder or file "
             "that holds it, and its files in the order of `CONTENTS.md`, each with the title in its head and its "
             "lines of code. A file's path links to the file in the proof's repository. **The footer counts "
             "`import` lines**: those between two files of the section, those that name a file of another section "
             "or of another folder, and the files elsewhere that import one of the section's.")
    y += c.legend(X0, y, [("box", acc, f"a section of `{folder}`")], title="Legend") + 26
    cards = []
    for s in t["subs"]:
        k = short[s["title"]]
        qs = members[k]
        imported_by = collections.Counter(a for a in order for b in got[a] if b == k for _ in range(got[a][k]))
        foot = [f"**Imports inside the section** {within[k]} `import` line{'s' if within[k] != 1 else ''}",
                "**Imports from other sections** " + (counted(cross[k]) or "none"),
                "**Imports from outside the folder** " + (counted(out_by[k]) or "none"),
                "**Imported by** " + (counted(imported_by) or "no other section")
                + (f" · and {len(users_out[k])} file{'s' if len(users_out[k]) != 1 else ''} outside the folder"
                   if users_out[k] else "")]
        cards.append(dict(anchor=anchor[k], name=s["title"], accent=acc, formula=[], say=None,
                          pill=f"{k} · {len(qs)} file{'s' if len(qs) != 1 else ''} · {p.code_lines(qs):,} lines",
                          bullets=[f"`{q}` · {rich(p.files[q].title)} · {p.files[q].code_lines:,}" for q in qs],
                          foot=foot))
    for r in range(0, len(cards), ncols):
        row = cards[r:r + ncols]
        hh = max(node(c, 0, 0, CW, draw=False, **kw) for kw in row)
        for i, kw in enumerate(row):
            node(c, X0 + i * (CW + G), y, CW, h=hh, **kw)
        y += hh + 40

    y += 30
    y = band(c, X0, y, "2 · Which section imports which",
             "A row is a section, a column a section it imports; a cell counts the `import` lines of the row's "
             "files that name a file of the column's section. The diagonal counts the lines inside a section. The "
             "last column adds up the row's imports from outside the folder.")
    cw0, cwn = 230, 170
    mrows = [{"cells": [k] + [str(within[k]) if a == k else (str(got[k][a]) if a in got[k] else "") for a in order]
              + [str(sum(out_by[k].values()) or "")], "accent": acc} for k in order]
    mh = c.table(X0, y, [("imports →", cw0, {"mono": True})] + [(a, cwn) for a in order] + [("outside the folder", cwn)],
                 mrows, size=S)
    kx = X0 + cw0 + cwn * (len(order) + 1) + 60
    c.card(kx, y, X1 - kx, "Reading the table", [
        f"**Inside and between.** Of the {sum(within.values()) + n_cross} `import` lines between files of the "
        f"folder, {sum(within.values())} stay inside a section and {n_cross} cross from one section to another.",
        (f"**The sections are not layers.** {len(both)} of the {len(order) * (len(order) - 1) // 2} pairs of "
         "sections import each other both ways: " + ", ".join(f"`{a}` and `{b}`" for a, b in both)
         + ". So the sections cannot be drawn with every arrow pointing down, and this diagram draws a table.")
        if both else
        "**No two sections import each other both ways.** The table is drawn in place of arrows all the same, "
        "as on the other diagrams of this kind.",
        "**Imports of a later section.** A section that imports one the guide places after it: "
        + (", ".join(f"`{a}` imports `{b}`" for i, a in enumerate(order) for b in order[i + 1:] if b in got[a])
           or "none does here") + ".",
        "**An import is between files.** A count says how many files of one section name a file of another on "
        "an `import` line, not how much of it they use.",
    ], "grey", size=S, tint=False, h=mh)
    y += mh + 70

    y = band(c, X0, y, f"3 · What the files import from outside `{folder}`",
             f"{len(out_files)} files, each with its title as its own head gives it and the sections whose files "
             "import it, with the count of `import` lines. These are where the rest of the proof enters the folder.")
    tw = [620, 1300, 130]
    tw.append(X1 - X0 - sum(tw))
    trows = []
    for i in sorted(out_files, key=lambda i: (list(grh.FOLDER_ACCENT).index(p.folder(i))
                                              if p.folder(i) in grh.FOLDER_ACCENT else 99, i)):
        f = p.files[i]
        trows.append({"cells": [f"`{i}`", rich(f.title or "no head"), f"{f.code_lines:,}",
                                ", ".join(f"`{k}` {out_files[i][k]}" for k in order if out_files[i][k])],
                      "accent": grh.accent(i)})
    c.table(X0, y, [("File", tw[0]), ("Title, from its head", tw[1]), ("Lines of code", tw[2]),
                    ("Imported by, section and lines", tw[3])], trows, size=S)
    return c
