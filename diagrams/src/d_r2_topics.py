"""R2 — The proof, topic by topic: the eight folders of the argument, what each holds, and which folder imports
which.

Each topic of GUIDE.md's table is one card: its sections as CONTENTS.md lists them, with the files and the lines of
code counted here, and the folders it imports and is imported by. The folders of the argument import each other in
both directions, so they are not drawn as arrows but as a table of counts of `import` lines, which must be exactly
IMPORTS; the subjects of `Lib` are a second table, which must be LIB_IMPORTS."""
import collections
import re

import grh
import lib
import topic
from cards import band, node
from grh import code, linked, rich
from lib import Canvas

ID, SLUG = "R2", "topics"

W = 3400
G = 64
S = 13.5
NCOLS = 4

# The `import` lines between folders: importing folder -> {imported folder: how many lines}. A folder is the first
# two components of a file's path, or the file itself at the top (Main, Statements, New/Main, Lib/Base,
# Lib/Speed). Imports inside a folder are not counted. The build fails if the files give other counts.
IMPORTS = {
    "New/Reduction": {"Lib/Analytic": 6, "Lib/ClassField": 2, "Lib/General": 4, "New/Derivatives": 2,
                      "New/Determinant": 2, "New/Spanning": 1, "New/UpperBound": 3, "Statements": 1},
    "New/Derivatives": {"Lib/Adelic": 1, "Lib/CM": 4, "Lib/ClassField": 3, "Lib/Cohomology": 1, "Lib/General": 5,
                        "Lib/Shimura": 1, "Lib/Weil": 3, "New/Reduction": 2, "New/UpperBound": 2},
    "New/UpperBound": {"Lib/Adelic": 2, "Lib/Base": 1, "Lib/CM": 1, "Lib/ClassField": 6, "Lib/DiscreteSeries": 2,
                       "Lib/GLn": 5, "Lib/General": 10, "Lib/LocalGL": 3, "Lib/Shimura": 1, "Lib/Weil": 18,
                       "New/Derivatives": 4, "New/OneLift": 2, "New/Reduction": 6, "New/Spanning": 3},
    "New/Spanning": {"Lib/Adelic": 10, "Lib/Analytic": 1, "Lib/CM": 1, "Lib/ClassField": 1, "Lib/Cohomology": 1,
                     "Lib/DiscreteSeries": 17, "Lib/GLn": 1, "Lib/General": 10, "Lib/Shimura": 2,
                     "Lib/SiegelWeil": 4, "Lib/Weil": 4, "New/Appendix": 1, "New/Determinant": 3,
                     "New/UpperBound": 8},
    "New/Determinant": {"Lib/Adelic": 2, "Lib/Base": 1, "Lib/GLn": 1, "Lib/General": 1, "Lib/SiegelWeil": 6,
                        "Lib/Weil": 5, "New/Appendix": 2, "New/Congruences": 1, "New/OneLift": 11,
                        "New/Reduction": 2, "New/Spanning": 2, "New/UpperBound": 8},
    "New/OneLift": {"Lib/Adelic": 1, "Lib/DiscreteSeries": 4, "Lib/General": 1, "Lib/LocalGL": 1,
                    "Lib/SiegelWeil": 3, "Lib/Weil": 3, "New/Congruences": 1, "New/Derivatives": 1,
                    "New/Determinant": 7, "New/Spanning": 1, "New/UpperBound": 9},
    "New/Congruences": {"Lib/ClassField": 8, "Lib/Cyclotomic": 2, "Lib/GaloisRep": 10, "Lib/General": 14,
                        "Lib/LocalGL": 2, "Lib/PadicHodge": 2, "Lib/Weil": 1, "New/Determinant": 1,
                        "New/OneLift": 9, "New/Reduction": 2, "New/Spanning": 1, "New/UpperBound": 1},
    "New/Appendix": {"Lib/Adelic": 1, "Lib/DiscreteSeries": 3, "Lib/General": 4, "Lib/Shimura": 1},
    "New/Main": {"New/Reduction": 1},
    "Main": {"New/Main": 1},
    "Statements": {},
}
LIB_IMPORTS = {
    "Lib/Adelic": {"Lib/Base": 3, "Lib/ClassField": 3, "Lib/Cohomology": 1, "Lib/DiscreteSeries": 4, "Lib/GLn": 4,
                   "Lib/GaloisRep": 2, "Lib/General": 20, "Lib/LocalGL": 1, "Lib/PadicComparison": 1,
                   "Lib/Shimura": 3, "Lib/SiegelWeil": 1, "Lib/Weil": 9},
    "Lib/Analytic": {"Lib/Base": 1, "Lib/General": 1},
    "Lib/Base": {"Lib/Speed": 1},
    "Lib/CM": {"Lib/Analytic": 1, "Lib/ClassField": 2, "Lib/General": 7, "Lib/Shimura": 1},
    "Lib/ClassField": {"Lib/Adelic": 7, "Lib/Base": 1, "Lib/Cohomology": 1, "Lib/GaloisRep": 5, "Lib/General": 12,
                       "Lib/PadicComparison": 1, "Lib/PadicHodge": 6, "Lib/SiegelWeil": 1, "Lib/Weil": 4},
    "Lib/Cohomology": {"Lib/Adelic": 2, "Lib/General": 12, "Lib/PadicComparison": 11},
    "Lib/Cyclotomic": {"Lib/Analytic": 1, "Lib/ClassField": 3, "Lib/GaloisRep": 1, "Lib/General": 1,
                       "Lib/PadicComparison": 1},
    "Lib/DiscreteSeries": {"Lib/Adelic": 3, "Lib/GLn": 2, "Lib/General": 17, "Lib/Weil": 3},
    "Lib/GLn": {"Lib/Adelic": 3, "Lib/Base": 1, "Lib/DiscreteSeries": 1, "Lib/General": 4, "Lib/Shimura": 1},
    "Lib/GaloisRep": {"Lib/Adelic": 8, "Lib/ClassField": 8, "Lib/Cyclotomic": 1, "Lib/GLn": 1, "Lib/General": 9,
                      "Lib/LocalGL": 5, "Lib/PadicComparison": 1, "Lib/PadicHodge": 5, "Lib/Shimura": 8,
                      "Lib/SiegelWeil": 1, "Lib/Weil": 4},
    "Lib/General": {"Lib/Adelic": 13, "Lib/Base": 12, "Lib/CM": 4, "Lib/ClassField": 3, "Lib/Cohomology": 6,
                    "Lib/DiscreteSeries": 4, "Lib/GLn": 2, "Lib/GaloisRep": 2, "Lib/LocalGL": 1,
                    "Lib/PadicComparison": 2, "Lib/Shimura": 8, "Lib/Weil": 5},
    "Lib/LocalGL": {"Lib/Adelic": 3, "Lib/GaloisRep": 2, "Lib/General": 7, "Lib/Shimura": 1, "Lib/Weil": 1},
    "Lib/PadicComparison": {"Lib/Cohomology": 9, "Lib/GaloisRep": 1, "Lib/General": 4, "Lib/PadicHodge": 3},
    "Lib/PadicHodge": {"Lib/ClassField": 6, "Lib/GaloisRep": 3, "Lib/General": 7},
    "Lib/Shimura": {"Lib/Adelic": 5, "Lib/Cohomology": 4, "Lib/DiscreteSeries": 1, "Lib/GLn": 2, "Lib/GaloisRep": 1,
                    "Lib/General": 30, "Lib/LocalGL": 1, "Lib/PadicComparison": 2, "Lib/PadicHodge": 1,
                    "Lib/Weil": 2},
    "Lib/SiegelWeil": {"Lib/Adelic": 4, "Lib/Analytic": 1, "Lib/ClassField": 7, "Lib/DiscreteSeries": 3,
                       "Lib/General": 1, "Lib/Weil": 14},
    "Lib/Speed": {},
    "Lib/Weil": {"Lib/Adelic": 18, "Lib/ClassField": 4, "Lib/DiscreteSeries": 7, "Lib/General": 15,
                 "Lib/LocalGL": 1, "Lib/Shimura": 3, "Lib/SiegelWeil": 4},
}
# The files no other file imports, and the length of the longest chain of imports, counted in files.
UNIMPORTED = ["Main"]
N_CHAIN = 54
# The two sentences of the proof's documents that the last band sets beside the import lines. The build fails if a
# document no longer has its sentence.
SAID_LIB = "It imports nothing from `src/New`."
SAID_LAYERS = "Folders are not layers: files of different folders import each other in both directions."


def build():
    p = grh.load()
    F = p.folder
    cnt = collections.defaultdict(collections.Counter)
    for q, f in p.files.items():
        cnt[F(q)]
        for i in f.imports:
            if F(i) != F(q):
                cnt[F(q)][F(i)] += 1
    got = {a: dict(sorted(d.items())) for a, d in cnt.items()}
    want = {**IMPORTS, **LIB_IMPORTS}
    if got != want:
        diff = sorted(a for a in set(got) | set(want) if got.get(a) != want.get(a))
        raise ValueError(f"R2: the import lines between folders differ from IMPORTS and LIB_IMPORTS for {diff}: "
                         + "; ".join(f"{a}: the files give {got.get(a)}" for a in diff[:3]))
    unimported = sorted(q for q in p.files if not p.importers[q])
    chain = 1 + max(p.depth(q) for q in p.files)
    if unimported != UNIMPORTED or chain != N_CHAIN:
        raise ValueError(f"R2: the files nothing imports are {unimported} and the longest chain of imports has "
                         f"{chain} files, the diagram says {UNIMPORTED} and {N_CHAIN}")
    readme = " ".join(p.main["readme"].split())
    if SAID_LIB not in readme or SAID_LAYERS not in " ".join(p.guide.split()):
        raise ValueError("R2: README.md or GUIDE.md no longer has the sentence the last band quotes")
    topics = p.topics
    folders = [t["folder"] for t in topics]
    if [t for top, t in p.topic_order if top == "New"] != [t["title"] for t in topics] + ["The last file"]:
        raise ValueError("R2: GUIDE.md's topics are not CONTENTS.md's headings under New, in order")
    lib_subjects = [(t.split(": ", 1)[0], t.split(": ", 1)[1]) for top, t in p.topic_order if top == "Lib"]
    if sorted("Lib/" + k for k, _ in lib_subjects) != sorted(set(LIB_IMPORTS) - {"Lib/Base", "Lib/Speed"}):
        raise ValueError("R2: CONTENTS.md's headings under Lib are not the folders of Lib")
    users_of = collections.defaultdict(dict)
    for a, d in got.items():
        for b, n in d.items():
            users_of[b][a] = n
    said = {"Lib": None, "New": None}
    for top, n in re.findall(r"`src/(Lib|New)` \((\d+) files\)", p.main["readme"]):
        said[top] = int(n)
    n_lib = sum(1 for q in p.files if q.startswith("Lib/"))
    n_new = sum(1 for q in p.files if q.startswith("New/"))
    if (said["Lib"], said["New"]) != (n_lib, n_new):
        raise ValueError(f"R2: README.md gives Lib {said['Lib']} files and New {said['New']}; the tree has {n_lib} "
                         f"and {n_new}")

    c = Canvas(ID, "The proof, topic by topic: the eight folders of the argument, what each holds, and which folder "
               "imports which",
               f"The readable edition sorts its {len(p.files):,} files in two: `New`, {n_new} files in eight folders "
               "that follow the order of the argument, and `Lib`, "
               f"{n_lib} files of background results in {len(lib_subjects)} subjects. This diagram is the map: one "
               "card for each folder of the argument, with its sections as the proof's own contents list them; a "
               "table of which folder imports which; and the subjects of `Lib`, with the folders of the argument "
               "that import each. The counts are of files, of lines of code and of `import` lines, all read from "
               "the files. An `import` line is exact: Lean lets a file use only what it imports, directly or "
               "through other files. It says that a file may use another, not what it uses. **No Lean was built** "
               "for this diagram, and a card says what a folder holds, not that it is proved.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): `GUIDE.md` for the table of "
               "topics, `CONTENTS.md` for the sections, the titles and the order, `INDEX.md` for the tables of "
               "results, `README.md` and `GUIDE.md` for the two quoted sentences, and the `import` lines and the "
               "code of every file under `src`. The counts are the diagram's own, computed at build time.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1
    CW = (X1 - X0 - (NCOLS - 1) * G) / NCOLS

    def colx(i):
        return X0 + i * (CW + G)

    def short(folder):
        return folder.split("/", 1)[1] if "/" in folder and folder != "New/Main" else folder

    def counted(d, prefix):
        """`New/UpperBound` 3, … for the folders of d under a prefix, the most imported first."""
        items = sorted(((n, b) for b, n in d.items() if b.startswith(prefix)), key=lambda t: (-t[0], t[1]))
        return ", ".join(f"`{b}` {n}" for n, b in items)

    # ---------------------------------------------------------------------------------- band 1: the topics
    y = band(c, X0, c.y, "1 · The argument: eight folders, in the order of the proof's guide",
             "Read left to right, then down. Each bullet is a section of the folder as `CONTENTS.md` lists it: its "
             "title, the subfolder or files `GUIDE.md` names for it, and the files and lines of code counted here. "
             "The footer counts the `import` lines that cross the folder's edge, by the folder at the other end.")
    y += c.legend(X0, y, [("box", grh.FOLDER_ACCENT[f], f"`{f}`") for f in folders]
                  + [("box", "amber", "the three files at the top")], title="Legend") + 26
    steps_in = collections.Counter(F(r["file"]) for r in p.steps)
    known_in = collections.Counter(F(r["file"]) for r in p.known)
    last_in = collections.defaultdict(list)
    for r in p.last_step:
        last_in[F(r["file"])] += r["names"]
    cards = []
    for t in topics:
        f = t["folder"]
        files = p.under(f)
        secs = collections.OrderedDict()
        for q in files:
            secs.setdefault(p.contents[q]["section"], []).append(q)
        if [s[0] for s in secs] != [x["title"] for x in t["subs"]]:
            raise ValueError(f"R2: GUIDE.md and CONTENTS.md give {f} different sections: "
                             f"{[x['title'] for x in t['subs']]} and {[s[0] for s in secs]}")
        bullets = []
        for sub, (sec, qs) in zip(t["subs"], secs.items()):
            bullets.append(f"**{sec[0]}** ({', '.join(f'`{n}`' for n in sub['names'])}) · {len(qs)} "
                           f"file{'s' if len(qs) != 1 else ''}, {p.code_lines(qs):,} lines")
        d = got[f]
        n_out_lib = sum(n for b, n in d.items() if b.startswith("Lib/"))
        foot = ["**Imports** " + (counted(d, "New/") or "no other folder of the argument")
                + (f" · and `Lib` {n_out_lib}, from {sum(1 for b in d if b.startswith('Lib/'))} of its subjects"
                   if n_out_lib else ""),
                "**Imported by** " + (counted(users_of[f], "New/") or "no other folder of the argument")]
        idx = []
        if last_in[f]:
            idx.append("of the last step: " + ", ".join(f"`{n}`" for n in last_in[f]))
        if steps_in[f]:
            idx.append(f"{steps_in[f]} of its {len(p.steps)} steps of the argument")
        if known_in[f]:
            idx.append(f"{known_in[f]} of its {len(p.known)} known results")
        foot.append("**INDEX.md** places here " + ("; ".join(idx) if idx else "none of its results"))
        foot.append(f"{linked(lib.EXTERNAL[f.replace('/', '.')], code(grh.EDITION + '/src/' + f))}")
        cards.append(dict(anchor=f.replace("/", "."), name=t["title"], accent=grh.FOLDER_ACCENT[f],
                          pill=f"{short(f)} · {len(files)} files · {p.code_lines(files):,} lines", formula=[],
                          say=None, bullets=bullets, foot=foot,
                          href=lib.poster(topic.FOLDER_POSTER[f]) if f in topic.FOLDER_POSTER else None))
    for r in range(0, len(cards), NCOLS):
        row = cards[r:r + NCOLS]
        hh = max(node(c, 0, 0, CW, draw=False, **kw) for kw in row)
        for i, kw in enumerate(row):
            node(c, colx(i), y, CW, h=hh, **kw)
        y += hh + 40
    for row in p.last_step:
        for n in row["names"]:
            c.aliases[n] = p.decl(n, row["file"]).name

    # ---------------------------------------------------------------------------------- band 2: the matrix
    y += 30
    y = band(c, X0, y, "2 · Which folder of the argument imports which",
             "A row is a folder, a column a folder it imports; a cell counts the `import` lines of the row's files "
             "that name a file of the column's folder. Imports inside a folder are left out (·). The last column "
             "adds up the row's imports from `Lib`.")
    rows_f = folders + ["New/Main", "Main"]
    cols_f = folders + ["New/Main", "Statements"]
    cw0, cwn = 210, 126
    mcols = [("imports →", cw0, {"mono": True})] + [(short(b), cwn) for b in cols_f] + [("all of Lib", cwn)]
    mrows = []
    for a in rows_f:
        d = got[a]
        cells = [a] + ["·" if a == b else (str(d[b]) if b in d else "") for b in cols_f]
        cells.append(str(sum(n for b, n in d.items() if b.startswith("Lib/")) or ""))
        mrows.append({"cells": cells, "accent": grh.FOLDER_ACCENT[a]})
    mh = c.table(X0, y, mcols, mrows, size=S)
    mw = cw0 + cwn * (len(cols_f) + 1)
    both = sorted((a, b) for a in folders for b in folders if a < b and b in got[a] and a in got[b])
    n_cross = sum(n for a in folders for b, n in got[a].items() if b in folders)
    kx = X0 + mw + 60
    c.card(kx, y, X1 - kx, "What the documents say of the layout, and what the import lines say", [
        f"**README.md**, of `src/Lib`: “{SAID_LIB}” Read here: of the {sum(len(p.files[q].imports) for q in p.files if q.startswith('Lib/')):,} "
        f"`import` lines of `Lib`'s {n_lib} files that name a file of the proof, none names a file of `New`.",
        f"**GUIDE.md**: “{SAID_LAYERS}” Read here: {n_cross} `import` lines cross between the eight folders of "
        f"the argument, and {len(both)} of the {len(folders) * (len(folders) - 1) // 2} pairs of folders import "
        "each other both ways: " + ", ".join(f"{short(a)} and {short(b)}" for a, b in both)
        + ". So the folders cannot be drawn as layers with every arrow pointing down, and this diagram draws a "
        "table instead.",
        f"**The one file nothing imports** is `{unimported[0]}`. Every other file is imported by another, so "
        "the import lines leave no file aside; whether the five theorems use what a file proves, they do not say.",
        f"**The longest chain of imports** has {chain} files, from `Main` down to a file that imports no file of "
        "the proof. Diagram T1 draws one such chain.",
    ], "grey", size=S, tint=False, h=mh)
    y += mh + 70

    # ---------------------------------------------------------------------------------- band 3: Lib
    y = band(c, X0, y, "3 · Lib: the background, subject by subject",
             "`Lib` holds results the proof's documents class as known in the literature and missing from Mathlib. "
             "A row is a subject as `CONTENTS.md` heads it; the eight middle columns count the `import` lines of "
             "each folder of the argument that name one of its files.")
    tw_name, tw_what, tw_n = 170, 350, 84
    tw_f = 112
    rest = (X1 - X0) - tw_name - tw_what - 2 * tw_n - tw_f * len(folders)
    lcols = ([("Subject", tw_name, {"mono": True}), ("What it holds (CONTENTS.md)", tw_what), ("Files", tw_n),
              ("Lines of code", tw_n)] + [(short(f), tw_f) for f in folders]
             + [("Imports, from the other subjects", rest / 2), ("Imported by, among the subjects", rest / 2)])
    lrows = []
    for key, what in lib_subjects + [("Base", None), ("Speed", None)]:
        f = "Lib/" + key
        files = p.under(f)
        what = what or p.contents[f]["title"]
        lrows.append([f, rich(what), str(len(files)), f"{p.code_lines(files):,}"]
                     + [str(got[u].get(f, "")) for u in folders]
                     + [", ".join(f"{short(b)} {n}" for n, b in sorted(((n, b) for b, n in got[f].items()),
                                                                         key=lambda t: (-t[0], t[1]))),
                        ", ".join(f"{short(a)} {n}" for n, a in sorted(((n, a) for a, n in users_of[f].items()
                                                                          if a.startswith("Lib/")),
                                                                         key=lambda t: (-t[0], t[1])))])
    lrows.append({"cells": ["Lib", "all of it", str(n_lib), f"{p.code_lines([q for q in p.files if q.startswith('Lib/')]):,}"]
                  + [str(sum(n for b, n in got[u].items() if b.startswith("Lib/"))) for u in folders] + ["", ""],
                  "accent": "grey"})
    c.table(X0, y, lcols, lrows, size=S)
    return c
