"""F8 — What is adapted from Mathlib: the declarations ATTRIBUTION.md lists, by folder here and by area there.

ATTRIBUTION.md is the repository's own list of the declarations that adapt or closely follow a definition, statement
or proof of Mathlib, each with the Mathlib declaration and file, and of the copyright and author lines of those
files. This diagram draws both tables whole and counts the first: by the folder of the proof (BY_FOLDER), by the
area of Mathlib, the first directory under `Mathlib/` (TOP), and by how many files each side has (COUNTS). Each
declaration is looked for in its file by name, and the ones not found are recorded (UNRESOLVED). No file of Mathlib
was read: that a declaration adapts another is the document's statement, and nothing here compared the two."""
import collections
import re

import grh
from cards import band
from grh import code, linked, rich
from lib import Canvas, fill

ID, SLUG = "F8", "mathlib"

W = 3400
S = 13

# The rows of ATTRIBUTION.md's first table; the files of the proof they name; the Mathlib files they name; the rows
# of its second table, which must be those Mathlib files. The build fails if the document has other counts.
COUNTS = (126, 95, 116, 116)
# The rows by the folder of the proof's file: (rows, files).
BY_FOLDER = {
    "Lib/Adelic": (12, 10),
    "Lib/Analytic": (7, 5),
    "Lib/CM": (3, 3),
    "Lib/ClassField": (9, 8),
    "Lib/Cohomology": (7, 5),
    "Lib/Cyclotomic": (2, 2),
    "Lib/DiscreteSeries": (4, 3),
    "Lib/GLn": (1, 1),
    "Lib/GaloisRep": (4, 2),
    "Lib/General": (39, 25),
    "Lib/LocalGL": (1, 1),
    "Lib/PadicComparison": (3, 3),
    "Lib/PadicHodge": (7, 4),
    "Lib/Shimura": (10, 8),
    "Lib/SiegelWeil": (1, 1),
    "Lib/Weil": (3, 3),
    "New/Congruences": (6, 5),
    "New/Derivatives": (1, 1),
    "New/Reduction": (1, 1),
    "New/Spanning": (4, 3),
    "New/UpperBound": (1, 1),
}
# The Mathlib files named by the rows, by the first directory under `Mathlib/`, most first, then by name; a row
# that names files of two areas is counted in both.
TOP = [
    ("RingTheory", 24),
    ("NumberTheory", 23),
    ("LinearAlgebra", 15),
    ("Algebra", 13),
    ("MeasureTheory", 10),
    ("Analysis", 9),
    ("AlgebraicGeometry", 8),
    ("GroupTheory", 7),
    ("Topology", 6),
    ("CategoryTheory", 3),
    ("Data", 3),
    ("FieldTheory", 2),
    ("Order", 2),
    ("RepresentationTheory", 2),
    ("Geometry", 1),
    ("Probability", 1),
]
# The rows whose declaration this reading does not find in the file: (file, the name as the document writes it).
# The document says "Names may omit a namespace"; a name is found when the file declares exactly one declaration
# of that name, or of a name that ends with it after a dot.
UNRESOLVED = [
    ("Lib/General/Geometry/GeometricPoints", "Flat (fromSpecStalk Z s)"),
    ("Lib/PadicHodge/PeriodRings/AxTheorem", "IsDomain (PreTilt R p)"),
    ("Lib/Shimura/AbelianScheme/Basic", "New.AddObj"),
]


def build():
    p = grh.load()
    rows, lines = p.adapted, p.mathlib_lines
    here = sorted({r["file"] for r in rows})
    there = sorted({m for r in rows for m in r["mathlib_files"]})
    counts = (len(rows), len(here), len(there), len(lines))
    if counts != COUNTS:
        raise ValueError(f"F8: ATTRIBUTION.md gives {counts} rows, files of the proof, Mathlib files and rows of "
                         f"its second table; the diagram says COUNTS {COUNTS}")
    if there != sorted(lines):
        raise ValueError("F8: the Mathlib files of ATTRIBUTION.md's first table are not those of its second: "
                         f"{sorted(set(there) ^ set(lines))[:6]}")
    tally = collections.defaultdict(lambda: [0, set()])
    for r in rows:
        t = tally[p.folder(r["file"])]
        t[0] += 1
        t[1].add(r["file"])
    by_folder = {f: (tally[f][0], len(tally[f][1])) for f in sorted(tally)}
    if by_folder != BY_FOLDER:
        raise ValueError("F8: the rows by folder and BY_FOLDER differ for "
                         f"{sorted(f for f in set(by_folder) | set(BY_FOLDER) if by_folder.get(f) != BY_FOLDER.get(f))}")
    for m in there:
        if not m.startswith("Mathlib/") or m.count("/") < 2:
            raise ValueError(f"F8: ATTRIBUTION.md names {m}, which is not a file in a directory of Mathlib/")
    area = collections.Counter(a for r in rows for a in sorted({m.split("/")[1] for m in r["mathlib_files"]}))
    top = sorted(area.items(), key=lambda t: (-t[1], t[0]))
    if top != TOP:
        raise ValueError(f"F8: the rows by area of Mathlib are {top}, the diagram says TOP")
    unresolved = [(r["file"], r["name"]) for r in rows if r["decl"] is None]
    if unresolved != UNRESOLVED:
        raise ValueError(f"F8: the declarations not found in their files are {unresolved}, the diagram says "
                         "UNRESOLVED")
    kinds = collections.Counter(r["decl"].kind for r in rows if r["decl"])
    n_lib = sum(1 for r in rows if r["file"].startswith("Lib/"))
    two = sum(1 for r in rows if len(r["mathlib"]) > 1)
    per_file = collections.Counter(r["file"] for r in rows)
    most = sorted(per_file.items(), key=lambda t: (-t[1], t[0]))[0]
    pin = p.main["mathlib"]
    a, b = p.attribution_commits
    url = p.doc_url("ATTRIBUTION.md")

    c = Canvas(ID, f"What is adapted from Mathlib: the {len(rows)} declarations the proof's attribution lists",
               f"`ATTRIBUTION.md` lists {len(rows)} declarations of the proof, in {len(here)} of its "
               f"{len(p.files)} files, that in its words adapt or closely follow a definition, statement or proof "
               f"of Mathlib, each with the Mathlib declaration and file; and the copyright and author lines of the "
               f"{len(there)} Mathlib files named. This diagram draws both tables whole and counts the first by "
               "the folder of the proof and by the area of Mathlib. **The list is the document's**: this diagram "
               "read no file of Mathlib and compared no declaration with the one it is said to adapt. It found "
               f"{len(rows) - len(unresolved)} of the {len(rows)} declarations in their files by name. "
               "**No Lean was built.** The proof uses far more of Mathlib than this list: every file imports it, "
               "and the list is of what was adapted, not of what is used.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): `ATTRIBUTION.md`, its two "
               "tables quoted whole and its opening paragraph; the Lean files under `src` for the line and keyword "
               "of each declaration; `lakefile.toml` for the Mathlib commit. The counts are the diagram's own.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1

    # ---------------------------------------------------------------------------------- band 1: the counts
    y = band(c, X0, c.y, "1 · How much, and where",
             f"{linked(url, '`ATTRIBUTION.md`')} opens: “{rich(p.attribution_said)}”")
    fw = [250, 150, 110]
    frows = [{"cells": [f"`{f}`", str(n), str(k)], "accent": grh.accent(f + "/x")}
             for f, (n, k) in sorted(by_folder.items(), key=lambda t: (-t[1][0], t[0]))]
    frows.append({"cells": ["all", str(len(rows)), str(len(here))], "accent": "grey"})
    c.text(X0, y + 15, "By folder of the proof", 15, "muted", bold=True)
    hf = c.table(X0, y + 30, [("Folder", fw[0]), ("Declarations", fw[1]), ("Files", fw[2])], frows, size=S)
    tx = X0 + sum(fw) + 50
    tw = 820
    c.text(tx, y + 15, "By area of Mathlib: the rows that name a file under each directory", 15, "muted", bold=True)
    dy = y + 40
    peak = top[0][1]
    barw = tw - 330
    for name, n in top:
        c.text(tx, dy + 14, f"Mathlib/{name}", S, "muted")
        c.add(f'<rect x="{tx + 270}" y="{dy + 2}" width="{barw * n / peak:.1f}" height="15" rx="2" {fill("blue")}/>',
              dy + 17)
        c.text(tx + 270 + barw * n / peak + 8, dy + 14, str(n), S, "ink")
        dy += 23
    kx = tx + tw + 50
    hk = c.card(kx, y + 30, X1 - kx, "Reading the counts", [
        f"**`Lib` and the argument.** {n_lib} of the {len(rows)} declarations are in `Lib`, and "
        f"{len(rows) - n_lib} in the folders of the argument. The file with the most is `{most[0]}`, with {most[1]}.",
        "**What kind of declaration.** Of the " + str(len(rows) - len(unresolved)) + " found in their files: "
        + ", ".join(f"{kinds[k]} {k}{'s' if kinds[k] != 1 and k != 'class' else ''}" for k in grh.KINDS if kinds[k])
        + ".",
        f"**One or two sources.** {two} rows name two Mathlib declarations; the other {len(rows) - two} name one. "
        f"The rows name {len(there)} Mathlib files, in {len(top)} directories of `Mathlib/`.",
        (f"**Not found by name.** {len(unresolved)} rows name a declaration this reading does not find in the file: "
         + "; ".join(f"`{n}` in `{q}`" for q, n in unresolved) + ". Two of the three are written as the type "
         "of an instance that has no name, and the third is a `class abbrev`, a keyword this repository's reader "
         "does not take a declaration from (`UNRESOLVED`: re-read this sentence if the list changes).")
        if unresolved else "**Every declaration was found** in its file by name.",
        f"**The Mathlib commit.** The document gives its Mathlib names and files at `{a[:10]}` and says they also "
        f"occur at `{b[:10]}`. `lakefile.toml` pins Mathlib at `{pin[:10]}`, "
        + ("the first of the two." if pin == a else "the second of the two." if pin == b else
           "which is neither of the two.") + " No Mathlib file is linked: the posters link only to the proof's "
        "repository at its pin.",
        "**What this is not.** It is not a measure of what the proof takes from Mathlib, and not a check of the "
        "attribution. Whether a declaration adapts another was not compared here.",
    ], "grey", size=13.5, tint=False)
    y += 30 + max(hf, dy - y - 30, hk) + 60

    # ---------------------------------------------------------------------------------- band 2: the table
    y = band(c, X0, y, f"2 · The {len(rows)} declarations",
             "The first table of `ATTRIBUTION.md`, whole and in its order, under the folder of each file: the "
             "declaration, linked to its line where it was found; the file; and the Mathlib declarations and files "
             "as the document names them. A long name is set on two lines, broken after a dot, a slash or an "
             "underscore; the break is not in the name. Read down the first column, then the second.")
    flat, prev = [], None
    for r in rows:
        fo = p.folder(r["file"])
        if fo != prev:
            flat.append(("group", fo, None))
            prev = fo
        flat.append(("row", fo, r))
    ncol, gap = 2, 36
    colw = (X1 - X0 - (ncol - 1) * gap) / ncol
    cw = [round(colw * s) for s in (0.25, 0.28, 0.24)]
    cw.append(colw - sum(cw))
    per = -(-len(flat) // ncol)
    bottom = y

    def broken(name, n):
        """A long name as code runs that may wrap after a dot or an underscore."""
        if len(name) <= n:
            return f"`{name}`"
        out, cur = [], ""
        for part in re.split(r"(?<=[._/])", name):
            if cur and len(cur) + len(part) > n:
                out.append(cur)
                cur = ""
            cur += part
        return " ".join(f"`{x}`" for x in out + [cur])

    for i in range(ncol):
        chunk = flat[i * per:(i + 1) * per]
        trows = []
        if chunk and chunk[0][0] == "row":
            trows.append({"group": f"`{chunk[0][1]}`, continued", "accent": grh.accent(chunk[0][1] + "/x")})
        for kind, fo, r in chunk:
            if kind == "group":
                trows.append({"group": f"`{fo}`", "accent": grh.accent(fo + "/x")})
                continue
            d = r["decl"]
            name = (linked(p.decl_url(d), code(r["name"], 46)) + f" · {d.kind}, line {d.line}") if d \
                else broken(r["name"], 46) + " · not found by name"
            trows.append([name, f"`{r['file']}`", ", ".join(broken(m, 48) for m in r["mathlib"]),
                          ", ".join(broken(m, 50) for m in r["mathlib_files"])])
        h = c.table(X0 + i * (colw + gap), y, [("Declaration", cw[0]), ("File", cw[1]),
                                               ("Mathlib declaration", cw[2]), ("Mathlib file", cw[3])],
                    trows, size=12.5)
        bottom = max(bottom, y + h)
    y = bottom + 60

    # ---------------------------------------------------------------------------------- band 3: the Mathlib files
    y = band(c, X0, y, f"3 · The {len(lines)} Mathlib files, with their copyright and author lines",
             "The second table of `ATTRIBUTION.md`, whole and in its order: the lines are the document's quotation "
             "of each Mathlib file's head, and were not read from Mathlib here. The last column counts the rows of "
             "band 2 that name the file.")
    uses = collections.Counter(m for r in rows for m in r["mathlib_files"])
    flat = list(lines.items())
    per = -(-len(flat) // ncol)
    lw = [round(colw * 0.36), round(colw * 0.25), 0, 70]
    lw[2] = colw - lw[0] - lw[1] - lw[3]
    for i in range(ncol):
        trows = [[broken(m, 68), rich(cp), rich(au), str(uses[m])] for m, (cp, au) in flat[i * per:(i + 1) * per]]
        c.table(X0 + i * (colw + gap), y, [("Mathlib file", lw[0]), ("Copyright", lw[1]), ("Authors", lw[2]),
                                           ("Rows", lw[3])], trows, size=12.5)
    return c
