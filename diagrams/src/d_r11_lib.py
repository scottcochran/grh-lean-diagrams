"""R11 — `Lib`, subject by subject: the 495 files of background results in the 16 subjects CONTENTS.md gives them,
each a card with its sections and its files, a table of the import lines between the subjects, and which folders
of the argument import each.

R2 draws the subjects as rows of a table, and R3 to R10 draw the folders of the argument from the inside; this is
`Lib` from the inside, on one poster (PLAN.md, Phase 7). GUIDE.md's table of topics covers `New` alone, so a
subject's title, its sections and the order of its files are CONTENTS.md's. Every count is of files, of lines of
code or of `import` lines, read when the poster is built. The module records the subjects with their files
(FILES), the import lines between subjects (IMPORTS), the files outside `Lib` that a file of `Lib` imports
(OUTSIDE, none) and the import lines from each folder of the argument (LIB_IMPORTS)."""
import collections

import grh
from cards import band, node
from grh import rich
from lib import Canvas

ID, SLUG = "R11", "lib"

W = 3400
G = 64
S = 13

# The subjects, each by its folder under `Lib`, in CONTENTS.md's order, with its files; and the two files at the
# top of `Lib`, which CONTENTS.md lists before the subjects.
FILES = {"Speed": 1,
 "Base": 1,
 "Adelic": 54,
 "Analytic": 10,
 "CM": 16,
 "ClassField": 42,
 "Cohomology": 30,
 "Cyclotomic": 5,
 "DiscreteSeries": 40,
 "GLn": 13,
 "GaloisRep": 31,
 "General": 68,
 "LocalGL": 13,
 "PadicComparison": 18,
 "PadicHodge": 24,
 "Shimura": 43,
 "SiegelWeil": 27,
 "Weil": 59}
# The `import` lines between subjects: importing subject -> {imported subject: how many lines}. Imports inside a
# subject are not counted here. The build fails if the files give other counts.
IMPORTS = {"Speed": {},
 "Base": {"Speed": 1},
 "Adelic": {"Base": 3,
            "ClassField": 3,
            "Cohomology": 1,
            "DiscreteSeries": 4,
            "GLn": 4,
            "GaloisRep": 2,
            "General": 20,
            "LocalGL": 1,
            "PadicComparison": 1,
            "Shimura": 3,
            "SiegelWeil": 1,
            "Weil": 9},
 "Analytic": {"Base": 1, "General": 1},
 "CM": {"Analytic": 1, "ClassField": 2, "General": 7, "Shimura": 1},
 "ClassField": {"Adelic": 7,
                "Base": 1,
                "Cohomology": 1,
                "GaloisRep": 5,
                "General": 12,
                "PadicComparison": 1,
                "PadicHodge": 6,
                "SiegelWeil": 1,
                "Weil": 4},
 "Cohomology": {"Adelic": 2, "General": 12, "PadicComparison": 11},
 "Cyclotomic": {"Analytic": 1, "ClassField": 3, "GaloisRep": 1, "General": 1, "PadicComparison": 1},
 "DiscreteSeries": {"Adelic": 3, "GLn": 2, "General": 17, "Weil": 3},
 "GLn": {"Adelic": 3, "Base": 1, "DiscreteSeries": 1, "General": 4, "Shimura": 1},
 "GaloisRep": {"Adelic": 8,
               "ClassField": 8,
               "Cyclotomic": 1,
               "GLn": 1,
               "General": 9,
               "LocalGL": 5,
               "PadicComparison": 1,
               "PadicHodge": 5,
               "Shimura": 8,
               "SiegelWeil": 1,
               "Weil": 4},
 "General": {"Adelic": 13,
             "Base": 12,
             "CM": 4,
             "ClassField": 3,
             "Cohomology": 6,
             "DiscreteSeries": 4,
             "GLn": 2,
             "GaloisRep": 2,
             "LocalGL": 1,
             "PadicComparison": 2,
             "Shimura": 8,
             "Weil": 5},
 "LocalGL": {"Adelic": 3, "GaloisRep": 2, "General": 7, "Shimura": 1, "Weil": 1},
 "PadicComparison": {"Cohomology": 9, "GaloisRep": 1, "General": 4, "PadicHodge": 3},
 "PadicHodge": {"ClassField": 6, "GaloisRep": 3, "General": 7},
 "Shimura": {"Adelic": 5,
             "Cohomology": 4,
             "DiscreteSeries": 1,
             "GLn": 2,
             "GaloisRep": 1,
             "General": 30,
             "LocalGL": 1,
             "PadicComparison": 2,
             "PadicHodge": 1,
             "Weil": 2},
 "SiegelWeil": {"Adelic": 4, "Analytic": 1, "ClassField": 7, "DiscreteSeries": 3, "General": 1, "Weil": 14},
 "Weil": {"Adelic": 18,
          "ClassField": 4,
          "DiscreteSeries": 7,
          "General": 15,
          "LocalGL": 1,
          "Shimura": 3,
          "SiegelWeil": 4}}
# The files outside `Lib` that a file of `Lib` imports. The proof's README says `Lib` imports nothing from `New`.
OUTSIDE = []
# The `import` lines of each folder of the argument that name a file of `Lib`: folder -> {subject: how many lines}.
LIB_IMPORTS = {"New/Appendix": {"Adelic": 1, "DiscreteSeries": 3, "General": 4, "Shimura": 1},
 "New/Congruences": {"ClassField": 8,
                     "Cyclotomic": 2,
                     "GaloisRep": 10,
                     "General": 14,
                     "LocalGL": 2,
                     "PadicHodge": 2,
                     "Weil": 1},
 "New/Derivatives": {"Adelic": 1,
                     "CM": 4,
                     "ClassField": 3,
                     "Cohomology": 1,
                     "General": 5,
                     "Shimura": 1,
                     "Weil": 3},
 "New/Determinant": {"Adelic": 2, "Base": 1, "GLn": 1, "General": 1, "SiegelWeil": 6, "Weil": 5},
 "New/OneLift": {"Adelic": 1, "DiscreteSeries": 4, "General": 1, "LocalGL": 1, "SiegelWeil": 3, "Weil": 3},
 "New/Reduction": {"Analytic": 6, "ClassField": 2, "General": 4},
 "New/Spanning": {"Adelic": 10,
                  "Analytic": 1,
                  "CM": 1,
                  "ClassField": 1,
                  "Cohomology": 1,
                  "DiscreteSeries": 17,
                  "GLn": 1,
                  "General": 10,
                  "Shimura": 2,
                  "SiegelWeil": 4,
                  "Weil": 4},
 "New/UpperBound": {"Adelic": 2,
                    "Base": 1,
                    "CM": 1,
                    "ClassField": 6,
                    "DiscreteSeries": 2,
                    "GLn": 5,
                    "General": 10,
                    "LocalGL": 3,
                    "Shimura": 1,
                    "Weil": 18}}


def build():
    p = grh.load()
    files = [q for q in p.contents if q.startswith("Lib/")]
    titled = {t.split(": ", 1)[0]: t.split(": ", 1)[1] for top, t in p.topic_order if top == "Lib"}
    sub_of = {q: p.folder(q).split("/", 1)[1] for q in files}
    order = list(dict.fromkeys(sub_of[q] for q in files))
    tops = [k for k in order if k not in titled]
    if any(f"Lib/{k}" not in p.files for k in tops) or set(titled) - set(order):
        raise ValueError(f"R11: CONTENTS.md's subjects of `Lib` are {sorted(titled)}; the files give {order}, and "
                         f"{tops} are not files at the top of `Lib`")
    members = collections.defaultdict(list)
    for q in files:
        members[sub_of[q]].append(q)
    got_files = {k: len(members[k]) for k in order}
    if got_files != FILES or list(got_files) != list(FILES):
        raise ValueError(f"R11: the subjects and their files are {got_files}, the diagram says FILES {FILES}")
    cross = {k: collections.Counter() for k in order}
    within = collections.Counter()
    out_files = set()
    for q in files:
        for i in p.files[q].imports:
            if not i.startswith("Lib/"):
                out_files.add(i)
            elif sub_of[i] == sub_of[q]:
                within[sub_of[q]] += 1
            else:
                cross[sub_of[q]][sub_of[i]] += 1
    got = {k: dict(sorted(cross[k].items())) for k in order}
    if got != IMPORTS:
        raise ValueError("R11: the import lines between subjects and IMPORTS differ for "
                         f"{[k for k in order if got[k] != IMPORTS.get(k)]}")
    if sorted(out_files) != OUTSIDE:
        raise ValueError(f"R11: files of `Lib` import {sorted(out_files)} from outside it, the diagram says {OUTSIDE}")
    arg = collections.defaultdict(collections.Counter)
    users = collections.defaultdict(set)
    for q, f in p.files.items():
        if not q.startswith("Lib/"):
            for i in f.imports:
                if i.startswith("Lib/"):
                    arg[p.folder(q)][sub_of[i]] += 1
                    users[sub_of[i]].add(q)
    got_arg = {f: dict(sorted(v.items())) for f, v in sorted(arg.items())}
    if got_arg != LIB_IMPORTS:
        raise ValueError("R11: the import lines from the argument into `Lib` and LIB_IMPORTS differ for "
                         f"{sorted(f for f in set(got_arg) | set(LIB_IMPORTS) if got_arg.get(f) != LIB_IMPORTS.get(f))}")
    said = "It imports nothing from `src/New`."
    if said not in p.main["readme"]:
        raise ValueError(f"R11: {grh.EDITION}/README.md no longer says {said!r}: re-read its section “Layout”")
    n_cross = sum(sum(v.values()) for v in got.values())
    both = [(a, b) for i, a in enumerate(order) for b in order[i + 1:] if b in got[a] and a in got[b]]
    imported_by = {k: collections.Counter({a: got[a][k] for a in order if k in got[a]}) for k in order}
    n_arg = sum(sum(v.values()) for v in got_arg.values())
    subjects = [k for k in order if k in titled]
    unused = [k for k in subjects if not users[k]]

    c = Canvas(ID, f"`Lib`, subject by subject: the {len(files)} files of background results",
               f"`Lib` holds the results the proof classes as known in the literature and Mathlib lacks: "
               f"{len(files)} files and {p.code_lines(files):,} lines of code, in {len(subjects)} subjects and "
               f"{len(tops)} files at the top. That is too many for a card each, so this diagram draws a card for "
               "each subject, with its sections and the title of every file as `CONTENTS.md` gives them, and "
               "counts the `import` lines: inside a subject, between subjects, and from the folders of the "
               f"argument into `Lib`. No file of `Lib` imports a file outside it. Diagram R2 is the map of the "
               "whole proof, R3 to R10 draw the folders of the argument, F7 draws the results the proof's index "
               "sorts into known and new, and F10 gives every file's weight. **No Lean was built** for this "
               "diagram: an `import` line says that a file may use another, not what it uses, and a title says "
               "what a file's head says the file holds, not that anything is proved or that it is known.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): `CONTENTS.md` for the "
               "subjects, their sections, and the files of each with their order, titles and lines of code; the "
               "`import` lines of every file; `README.md` for one quoted sentence. The counts are the diagram's "
               "own.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1
    ncols = 3
    CW = (X1 - X0 - (ncols - 1) * G) / ncols
    anchor = {k: f"Lib.{k}" for k in order}

    def counted(cnt, pre=""):
        return ", ".join(f"`{pre}{k}` {n}" for k, n in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])))

    y = band(c, X0, c.y, f"1 · The {len(subjects)} subjects of `Lib`, in the order of `CONTENTS.md`",
             "**A card is a subject**: its title as `CONTENTS.md` gives it, the folder that holds it, and its files "
             "in that document's order under its sections, each with the title in its head and its lines of code. "
             "A file's path links to the file in the proof's repository. **The footer counts `import` lines**: "
             "those between two files of the subject, those that name a file of another subject, and those of the "
             "other subjects and of the argument that name one of its files. The number in a card's pill is its "
             "place in the document's order; the cards fill three columns, each next card under the shortest.")
    cards = []
    for n, k in enumerate(subjects):
        qs = members[k]
        bullets, prev = [], object()
        for q in qs:
            sec = p.contents[q]["section"]
            if sec != prev:
                bullets.append(f"**{sec[0]}** · {rich(sec[1])}" if sec and sec[1] else f"**{sec[0]}**" if sec
                               else "**At the top of the subject**")
                prev = sec
            bullets.append(f"`{q}` · {rich(p.files[q].title)} · {p.files[q].code_lines:,}")
        by_arg = collections.Counter({f: v[k] for f, v in got_arg.items() if k in v})
        foot = [f"**Imports inside the subject** {within[k]} `import` line{'s' if within[k] != 1 else ''}",
                "**Imports from other subjects** " + (counted(cross[k]) or "none"),
                "**Imported by, in `Lib`** " + (counted(imported_by[k]) or "no other subject"),
                "**Imported by the argument** " + (counted(by_arg) + f" · {len(users[k])} "
                                                   f"file{'s' if len(users[k]) != 1 else ''} in all"
                                                   if by_arg else "by no file outside `Lib`")]
        nsec = len({p.contents[q]["section"] for q in qs if p.contents[q]["section"]})
        cards.append(dict(anchor=anchor[k], name=rich(titled[k]), accent="grey", formula=[], say=None,
                          pill=f"{n + 1} · Lib/{k} · {len(qs)} files · {nsec} section{'s' if nsec != 1 else ''} · "
                               f"{p.code_lines(qs):,} lines", bullets=bullets, foot=foot))
    ys = [y] * ncols
    for kw in cards:
        i = min(range(ncols), key=lambda j: (ys[j], j))
        ys[i] += node(c, X0 + i * (CW + G), ys[i], CW, size=S, **kw) + 40
    y = max(ys) + 30

    y = band(c, X0, y, "2 · Which subject imports which",
             "A row is a subject, a column a subject it imports; a cell counts the `import` lines of the row's "
             "files that name a file of the column's subject. The diagonal counts the lines inside a subject. "
             f"`{'` and `'.join(tops)}` are the {len(tops)} files at the top of `Lib`. The last column counts the "
             "`import` lines of files outside `Lib` that name a file of the row's subject.")
    cw0, cwn = 190, 143
    mrows = [{"cells": [k] + [str(within[k]) if a == k and within[k] else (str(got[k][a]) if a in got[k] else "")
                              for a in order]
              + [str(sum(v.get(k, 0) for v in got_arg.values()) or "")], "accent": "grey"} for k in order]
    mh = c.table(X0, y, [("imports →", cw0, {"mono": True})] + [(a, cwn) for a in order] + [("the argument", cwn)],
                 mrows, size=S)
    y += mh + 30
    most_in = sorted(order, key=lambda k: (-sum(imported_by[k].values()), k))[:3]
    hk = c.card(X0, y, X1 - X0, "Reading the table", [
        f"**Inside and between.** Of the {sum(within.values()) + n_cross} `import` lines between files of `Lib`, "
        f"{sum(within.values())} stay inside a subject and {n_cross} cross from one subject to another.",
        (f"**The subjects are not layers.** {len(both)} of the {len(order) * (len(order) - 1) // 2} pairs import "
         "each other both ways, so the subjects cannot be drawn with every arrow pointing down, and this diagram "
         "draws a table. The pairs: " + ", ".join(f"`{a}` and `{b}`" for a, b in both) + ".")
        if both else "**No two subjects import each other both ways.**",
        "**The most imported.** By `import` lines from the other subjects: "
        + ", ".join(f"`{k}` {sum(imported_by[k].values())}" for k in most_in) + ".",
        "**An import is between files.** A count says how many files of one subject name a file of another on an "
        "`import` line, not how much of it they use; diagram F10 counts the declarations of each file that the "
        "five theorems use.",
    ], "grey", size=S, tint=False)
    y += hk + 70

    y = band(c, X0, y, "3 · Where the argument enters `Lib`",
             f"The proof's `README.md` says of `Lib`: “{said.replace('`', '')}” The other way, {n_arg} `import` "
             f"lines of files outside `Lib` name a file of it. A row is a folder of the argument, a column a "
             "subject; a cell counts those lines.")
    forder = [f for f in grh.FOLDER_ACCENT if f in got_arg] + sorted(f for f in got_arg if f not in grh.FOLDER_ACCENT)
    arows = [{"cells": [f"`{f}`"] + [str(got_arg[f].get(k, "") or "") for k in order]
              + [str(sum(got_arg[f].values()))], "accent": grh.accent(f + "/x")} for f in forder]
    arows.append({"cells": ["all"] + [str(sum(v.get(k, 0) for v in got_arg.values()) or "") for k in order]
                  + [str(n_arg)], "accent": "grey"})
    ah = c.table(X0, y, [("imported by ↓", cw0)] + [(a, cwn) for a in order] + [("all of `Lib`", cwn)], arows, size=S)
    y += ah + 30
    top_arg = sorted(order, key=lambda k: (-sum(v.get(k, 0) for v in got_arg.values()), k))[:3]
    c.card(X0, y, X1 - X0, "Reading the table", [
        "**Which subjects the argument leans on**, by `import` lines: "
        + ", ".join(f"`{k}` {sum(v.get(k, 0) for v in got_arg.values())}" for k in top_arg) + ".",
        (f"**{len(unused)} subject{'s are' if len(unused) != 1 else ' is'} imported by no file outside `Lib`**: "
         + ", ".join(f"`{k}`" for k in unused) + ". The argument reaches "
         + ("them" if len(unused) != 1 else "it") + " only through other files of `Lib`."
         if unused else "**Every subject is imported by a file outside `Lib`.**"),
        "**What the table does not say.** That a folder imports a subject says its files may use it. Which "
        "results of `Lib` are known and from where is the classification of `INDEX.md`, which diagram F7 draws; "
        "this diagram compared no result with a source.",
    ], "grey", size=S, tint=False)
    return c
