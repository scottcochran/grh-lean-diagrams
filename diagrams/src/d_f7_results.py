"""F7 — The results: the proof as INDEX.md sorts it, into steps of the argument, known results and general lemmas.

INDEX.md is the repository's own list of what its files hold: 81 steps of the argument, each with related work, 235
results it classes as known, each with its sources, and 45 files of general lemmas. It calls the sorting "a working
classification". This diagram draws the two tables whole, in the document's order and under the folder of each row's
file, and counts them: by folder (BY_FOLDER), by how many files of the tree the document names (FILES), and the rows
that name the most files (TOP). The classification is the document's. Nothing here compared a result with a source,
and no Lean was built."""
import collections

import grh
from cards import band
from grh import linked, rich
from lib import Canvas

ID, SLUG = "F7", "results"

W = 3400
S = 13

# The rows of INDEX.md's tables "Steps of the argument" and "Known results", and the files its table "General
# lemmas" lists. The build fails if the document has other counts.
COUNTS = [81, 235, 45]
# By the folder of a row's file (the column "file"): steps of the argument, known results, files of general lemmas.
BY_FOLDER = {
    "Lib/Adelic": [5, 27, 8],
    "Lib/Analytic": [0, 9, 0],
    "Lib/CM": [1, 23, 0],
    "Lib/ClassField": [1, 13, 0],
    "Lib/Cohomology": [0, 10, 0],
    "Lib/Cyclotomic": [1, 4, 0],
    "Lib/DiscreteSeries": [5, 18, 1],
    "Lib/GLn": [1, 5, 0],
    "Lib/GaloisRep": [0, 12, 0],
    "Lib/General": [1, 26, 31],
    "Lib/LocalGL": [1, 7, 0],
    "Lib/PadicComparison": [0, 10, 0],
    "Lib/PadicHodge": [0, 10, 0],
    "Lib/Shimura": [1, 17, 0],
    "Lib/SiegelWeil": [4, 14, 3],
    "Lib/Weil": [3, 22, 2],
    "New/Appendix": [2, 0, 0],
    "New/Congruences": [15, 2, 0],
    "New/Derivatives": [3, 0, 0],
    "New/Determinant": [6, 0, 0],
    "New/Main": [0, 1, 0],
    "New/OneLift": [7, 0, 0],
    "New/Reduction": [4, 2, 0],
    "New/Spanning": [10, 2, 0],
    "New/UpperBound": [10, 1, 0],
}
# The files of the tree that the document names: in a row of the steps (the columns "file" and "further files"),
# in a row of the known results, in both, among the general lemmas, in none of the three tables; and the files of
# the tree.
FILES = (204, 438, 28, 45, 144, 803)
# The rows that name the most files, most first, then by file: (table, file, files named).
TOP = [
    ("known", "Lib/Weil/MixedModel/ZeroTerm", 23),
    ("step", "New/Spanning/MainTerm/EnergyEstimate", 21),
    ("known", "Lib/ClassField/Places/LocalFields", 16),
    ("step", "New/UpperBound/Seesaw/SeesawIdentity", 14),
    ("known", "Lib/PadicHodge/Kisin/PeriodMatrixFrame", 13),
    ("known", "Lib/Shimura/Uniformisation/AppellHumbert", 13),
    ("known", "Lib/Cohomology/Etale/FilteredLimits", 11),
    ("known", "Lib/Weil/DualPair/ThetaLiftConvergence", 11),
    ("known", "Lib/GaloisRep/Main/OddRank", 10),
    ("known", "Lib/PadicComparison/HodgeTate/PeriodMap", 10),
]


def build():
    p = grh.load()
    steps, known, general = p.steps, p.known, p.general
    counts = [len(steps), len(known), len(general)]
    if counts != COUNTS:
        raise ValueError(f"F7: INDEX.md has {counts} steps, known results and files of general lemmas; the diagram "
                         f"says {COUNTS}: re-read its three tables")
    tally = collections.defaultdict(lambda: [0, 0, 0])
    for i, rows in enumerate((steps, known)):
        for r in rows:
            tally[p.folder(r["file"])][i] += 1
    for q in general:
        tally[p.folder(q)][2] += 1
    by_folder = {f: tally[f] for f in sorted(tally)}
    if by_folder != BY_FOLDER:
        raise ValueError("F7: the rows by folder and BY_FOLDER differ for "
                         f"{sorted(f for f in set(by_folder) | set(BY_FOLDER) if by_folder.get(f) != BY_FOLDER.get(f))}")
    in_steps = {q for r in steps for q in [r["file"]] + r["further"]}
    in_known = {q for r in known for q in [r["file"]] + r["further"]}
    in_gen = set(general)
    unnamed = [q for q in p.files if q not in in_steps | in_known | in_gen]
    files = (len(in_steps), len(in_known), len(in_steps & in_known), len(in_gen), len(unnamed), len(p.files))
    if files != FILES:
        raise ValueError(f"F7: the files INDEX.md names count {files}, the diagram says FILES {FILES}")
    most = sorted([(t, r["file"], 1 + len(r["further"])) for t, rows in (("step", steps), ("known", known))
                   for r in rows], key=lambda x: (-x[2], x[1], x[0]))[:len(TOP)]
    if most != TOP:
        raise ValueError(f"F7: the rows that name the most files are {most}, the diagram says TOP")
    said = " ".join(p.index.split("## The last step")[0].split("\n\n")[1:3])
    for want in ("results classed as known in the literature", "working classification"):
        if want not in said:
            raise ValueError(f"F7: INDEX.md no longer says {want!r} in its opening: re-read it")
    url = p.doc_url("INDEX.md")
    n_rel = sum(1 for r in steps if r["related"].strip())
    n_src = sum(1 for r in known if r["sources"].strip())
    steps_lib = sum(1 for r in steps if r["file"].startswith("Lib/"))
    known_new = sum(1 for r in known if not r["file"].startswith("Lib/"))
    un_new = sum(1 for q in unnamed if q.startswith("New/"))

    c = Canvas(ID, f"The results: the {len(steps)} steps of the argument and the {len(known)} known results, as the "
               "proof's index sorts them",
               f"`INDEX.md` lists what the proof's files hold, in three tables read from the heads of the files: "
               f"{len(steps)} steps of the argument, each with related work; {len(known)} results it classes as "
               f"known, each with its sources; and {len(general)} files of general lemmas. This diagram draws the "
               "first two tables whole, in the document's order, under the folder of each row's file, and counts "
               "all three by folder. **The sorting is the document's**, which calls it a working classification: "
               "this diagram compared no result with a source, and what is known and what is the proof's own is "
               "not for it to say. **No Lean was built**: a row says what a file's head says the file holds, not "
               "that it is proved. Diagram F2 draws the citations that were compared with their sources, and R2 "
               "the folders.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): `INDEX.md`, its tables "
               "“Steps of the argument” and “Known results” quoted whole, its table “General lemmas” counted, and "
               "its opening paragraphs. The counts by folder and of files are the diagram's own.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1

    # ---------------------------------------------------------------------------------- band 1: the counts
    y = band(c, X0, c.y, "1 · What the index holds, and where",
             f"{linked(url, '`INDEX.md`')} opens: “{rich(said)}”")
    fw = [250, 150, 150, 170]
    frows = [{"cells": [f"`{f}`"] + [str(n) if n else "" for n in v], "accent": grh.accent(f + "/x")}
             for f, v in sorted(by_folder.items(), key=lambda t: (list(grh.FOLDER_ACCENT).index(t[0])
                                                                  if t[0] in grh.FOLDER_ACCENT else 99, t[0]))]
    frows.append({"cells": ["all"] + [str(n) for n in counts], "accent": "grey"})
    c.text(X0, y + 15, "Rows by the folder of their file", 15, "muted", bold=True)
    hf = c.table(X0, y + 30, [("Folder", fw[0]), ("Steps of the argument", fw[1]), ("Known results", fw[2]),
                              ("Files of general lemmas", fw[3])], frows, size=S)
    tx = X0 + sum(fw) + 50
    tw = [110, 620, 110]
    c.text(tx, y + 15, f"The {len(TOP)} rows that name the most files", 15, "muted", bold=True)
    ht = c.table(tx, y + 30, [("Table", tw[0]), ("File", tw[1]), ("Files named", tw[2])],
                 [{"cells": [t, f"`{q}`", str(n)], "accent": grh.accent(q)} for t, q, n in most], size=S)
    kx = tx + sum(tw) + 50
    hk = c.card(kx, y + 30, X1 - kx, "Reading the counts", [
        f"**A row is a result and a file.** The column “file” names the file whose head has the full note; "
        f"“further files” names others that hold part of it. The rows of the two tables name {files[0]} and "
        f"{files[1]} files of the tree's {files[5]}, {files[2]} of them in both tables.",
        f"**The steps are not all in `New`.** {steps_lib} of the {len(steps)} steps of the argument have their file "
        f"in `Lib`, and {known_new} of the {len(known)} known results have theirs outside `Lib`. The document's "
        "opening says `New` also holds “known results stated on the data of this proof”.",
        f"**Related work and sources.** {n_rel} of the {len(steps)} steps give related work, and {n_src} of the "
        f"{len(known)} known results give sources; the other {len(steps) - n_rel} and {len(known) - n_src} rows "
        "leave the column empty.",
        f"**General lemmas** are {len(general)} files, {sum(1 for q in general if q.startswith('Lib/'))} of them in `Lib`, that the document lists by folder with no result named; "
        "none of them is in a row of the other two tables." if not in_gen & (in_steps | in_known) else
        f"**General lemmas** are {len(general)} files the document lists by folder; "
        f"{len(in_gen & (in_steps | in_known))} of them are also in a row of the other two tables.",
        f"**Not every file is in the index.** {files[4]} files are named in none of the three tables, {un_new} of "
        "them in the folders of the argument.",
        "**What this is not.** The tables are the repository's account of its own files. Diagram F2 draws its "
        "record of which citations were compared with their sources; this diagram did not compare any.",
    ], "grey", size=13.5, tint=False)
    y += 30 + max(hf, ht, hk) + 60

    # ---------------------------------------------------------------------------------- bands 2 and 3: the tables
    def columns(y, rows, last, key, ncol, shares):
        """A table of INDEX.md in `ncol` columns, read down each: a group row where the folder of the file changes."""
        flat, prev = [], None
        for r in rows:
            fo = p.folder(r["file"])
            if fo != prev:
                flat.append(("group", fo, None))
                prev = fo
            flat.append(("row", fo, r))
        gap = 36
        colw = (X1 - X0 - (ncol - 1) * gap) / ncol
        cw = [round(colw * s) for s in shares]
        cw.append(colw - sum(cw))
        per = -(-len(flat) // ncol)
        bottom = y
        for i in range(ncol):
            chunk = flat[i * per:(i + 1) * per]
            trows = []
            if chunk and chunk[0][0] == "row":
                trows.append({"group": f"`{chunk[0][1]}`, continued", "accent": grh.accent(chunk[0][1] + "/x")})
            for kind, fo, r in chunk:
                if kind == "group":
                    trows.append({"group": f"`{fo}`", "accent": grh.accent(fo + "/x")})
                else:
                    more = f" · and {len(r['further'])} more" if r["further"] else ""
                    trows.append([rich(r["result"]), f"`{r['file']}`{more}", rich(r[key])])
            h = c.table(X0 + i * (colw + gap), y, [("Result", cw[0]), ("File, and further files", cw[1]),
                                                   (last, cw[2])], trows, size=12.5)
            bottom = max(bottom, y + h)
        return bottom + 60

    y = band(c, X0, y, f"2 · The {len(steps)} steps of the argument",
             "The table “Steps of the argument” of `INDEX.md`, whole and in its order: the result and the related "
             "work as the document writes them, the file, and how many further files the row names. Read down each "
             "column, then the next.")
    y = columns(y, steps, "Related work", "related", 2, (0.30, 0.29))
    y = band(c, X0, y, f"3 · The {len(known)} known results",
             "The table “Known results” of `INDEX.md`, whole and in its order: the result and its sources as the "
             "document writes them. A source is the document's citation; none is linked to a paper.")
    columns(y, known, "Sources", "sources", 2, (0.30, 0.29))
    return c
