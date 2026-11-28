"""F1 — The words of the proof: the glossary of GUIDE.md as cards, each word with its meaning as the guide gives it
and the Lean names the guide gives for it, found in the source.

A second frame: not what is proved from what, but the vocabulary the proof is written in. The guide's glossary
names Lean declarations for every word; the build looks each of them up in the source and fails unless every name
is exactly one declaration or structure field there, apart from those listed in UNRESOLVED. A card takes the colour
of the folder that holds the first of its names, and the count of names by folder must be WHERE."""
import collections

import grh
from cards import band, node
from grh import code, linked, rich
from lib import Canvas

ID, SLUG = "F1", "glossary"

W = 3400
G = 44
S = 13.5
NCOLS = 4

# What the guide's tables hold: the words of the glossary, the Lean names in its second column, the rows of the
# tables of letters and of sizes. The build fails if GUIDE.md has other counts.
N_WORDS = 46
N_NAMES = 79
N_LETTERS = 14
N_SIZES = 12
# The Lean names of the glossary that are not exactly one declaration or structure field of the source, as
# (word, name, how many the source has). None: every name the guide gives is found once.
UNRESOLVED = []
# Where the names are: the folder of the file that declares each, with the count of names.
WHERE = {
    "New/Reduction": 18, "New/UpperBound": 16, "New/Determinant": 12, "Lib/Adelic": 7, "Lib/Weil": 6,
    "New/Congruences": 5, "New/OneLift": 3, "New/Spanning": 3, "Lib/GaloisRep": 2, "Lib/LocalGL": 2,
    "New/Derivatives": 2, "Lib/Analytic": 1, "Lib/DiscreteSeries": 1, "Lib/GLn": 1,
}


def build():
    p = grh.load()
    gl = p.glossary
    found, unresolved = {}, []
    for g in gl:
        for n in g["lean"]:
            ds = p.resolve(n)
            if len(ds) == 1:
                found[(g["word"], n)] = ds[0]
            else:
                unresolved.append((g["word"], n, len(ds)))
    counts = (len(gl), sum(len(g["lean"]) for g in gl), len(p.letters), len(p.sizes))
    if counts != (N_WORDS, N_NAMES, N_LETTERS, N_SIZES):
        raise ValueError(f"F1: GUIDE.md has {counts} words, Lean names, letters and sizes, the diagram says "
                         f"{(N_WORDS, N_NAMES, N_LETTERS, N_SIZES)}")
    if unresolved != UNRESOLVED:
        raise ValueError(f"F1: the Lean names of the glossary that the source does not have exactly once are "
                         f"{unresolved}, the diagram says {UNRESOLVED}")
    where = collections.Counter(p.folder(d.file) for d in found.values())
    if dict(where) != WHERE:
        raise ValueError(f"F1: the names by folder are {dict(sorted(where.items()))}, the diagram says WHERE")
    tabled = [n for _, lean in p.letters for n in grh.codes(lean)]
    tabled += [n for letter, role, _ in p.sizes for n in grh.codes(letter) + grh.codes(role)]
    for n in tabled:
        if len(p.resolve(n)) != 1:
            raise ValueError(f"F1: GUIDE.md's tables of letters and sizes name `{n}`, which the source has "
                             f"{len(p.resolve(n))} times, not once")
    top = sorted(where.items(), key=lambda t: (-t[1], t[0]))[0][0]
    if top != "New/Reduction":
        raise ValueError(f"F1: the folder that declares the most names is {top}, and band 3 says it is the one "
                         "diagram R3 draws: re-read its card")

    n_fields = sum(1 for d in found.values() if d.kind == "field")
    c = Canvas(ID, f"The words of the proof: the {len(gl)} entries of the guide's glossary, each with the Lean names "
               "it stands for",
               "The proof is written in a vocabulary of its own: source forms and target forms, twists, lifts, "
               "labels, gauges, the seesaw and the exchange. Its guide gives a glossary of them, each word with the "
               "names it has in Lean and its meaning. This diagram draws the glossary as cards, in the guide's "
               "order, with the meaning quoted and each Lean name found in the source and linked to its line; then "
               "the guide's tables of letters and of sizes. A card takes the colour of the folder that declares the "
               f"first of its names. All {counts[1]} names of the glossary were looked up, and each is exactly one "
               "declaration or structure field of the source. **No Lean was built** for this diagram: a name is "
               "found by its keyword and its namespaces, and that the meaning the guide gives is what the "
               "declaration says is not checked.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): `GUIDE.md`, section 2 (the "
               "glossary and the table of letters) and section 3 (the table of sizes), quoted in full; the source "
               "files for the kind, file and line of every name. The colours and the counts are the diagram's own.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1
    CW = (X1 - X0 - (NCOLS - 1) * G) / NCOLS

    def colx(i):
        return X0 + i * (CW + G)

    guide_url = p.doc_url("GUIDE.md")
    y = band(c, X0, c.y, "1 · The glossary, in the guide's order",
             "**The title** is the word, **the line in italics** its meaning, both as "
             f"{linked(guide_url, '`GUIDE.md`')} gives them, in full. **The footer** lists the Lean names the guide "
             "gives, each with what the source declares under it: its keyword, or `field` for a field of a "
             "structure, and the file and line, which link to the source. `D` is the data, so `D.x` is "
             "`New.Data.x`, and `P` the parameters; the prefix `New.` is left out, as in the guide.")
    folders = sorted(where, key=lambda f: (list(grh.FOLDER_ACCENT).index(f) if f in grh.FOLDER_ACCENT else 99, f))
    y += c.legend(X0, y, [("box", grh.FOLDER_ACCENT[f], f"`{f}`") for f in folders if f in grh.FOLDER_ACCENT]
                  + [("box", "grey", "`Lib`")], title="Legend") + 26
    cards = []
    for g in gl:
        ds = [found[(g["word"], n)] for n in g["lean"]]
        foot = []
        for n, d in zip(g["lean"], ds):
            foot.append(f"`{n}` · {d.kind} · {linked(p.decl_url(d), code(d.file + '.lean:' + str(d.line), 64))}")
        extra = rich(g["lean_cell"])
        for n in g["lean"]:
            extra = extra.replace(f"`{n}`", "")
        if extra.strip(" ,"):
            raise ValueError(f"F1: the Lean cell of {g['word']!r} holds more than names: {g['lean_cell']!r}")
        first = ds[0].file
        folder = p.folder(first)
        cards.append(dict(anchor="word-" + grh.slug(g["word"]), name=g["word"], accent=grh.accent(first),
                          pill=folder,
                          formula=[], say=rich(g["meaning"]), bullets=[], foot=foot))
    for r in range(0, len(cards), NCOLS):
        row = cards[r:r + NCOLS]
        hh = max(node(c, 0, 0, CW, draw=False, **kw) for kw in row)
        for i, kw in enumerate(row):
            node(c, colx(i), y, CW, h=hh, **kw)
        y += hh + 30

    # ---------------------------------------------------------------------------------- band 2: letters and sizes
    y += 40
    y = band(c, X0, y, "2 · Letters and sizes, as the guide tabulates them",
             f"Two tables of {linked(guide_url, '`GUIDE.md`')}, quoted whole: the letters its comments use with their "
             "names in Lean (section 2), and the sizes of the data as x grows (section 3). The parameters q₀ and d "
             "are fixed and x → ∞.")
    lw = [300, 900]
    c.text(X0, y + 15, "Letters used in comments, and their names in Lean", 15, "muted", bold=True)
    hl = c.table(X0, y + 30, [("Letter", lw[0]), ("Lean", lw[1])], [[rich(a), rich(b)] for a, b in p.letters], size=S)
    sx = X0 + sum(lw) + 60
    sw = [260, 800]
    sw.append(X1 - sx - sum(sw))
    c.text(sx, y + 15, "Sizes", 15, "muted", bold=True)
    hs = c.table(sx, y + 30, [("Letter", sw[0]), ("Role", sw[1]), ("Size", sw[2])],
                 [[rich(a), rich(b), rich(s_)] for a, b, s_ in p.sizes], size=S)
    y += 30 + max(hl, hs) + 60

    # ---------------------------------------------------------------------------------- band 3: where the names are
    y = band(c, X0, y, "3 · Where the names are declared",
             "The folder of the file that declares each of the glossary's Lean names: where the proof's vocabulary "
             "is made.")
    tw = [320, 140, 900]
    trows = []
    for f, n in sorted(where.items(), key=lambda t: (-t[1], t[0])):
        words = []
        for g in gl:
            if any(p.folder(found[(g["word"], x)].file) == f for x in g["lean"]) and g["word"] not in words:
                words.append(g["word"])
        trows.append({"cells": [f"`{f}`", str(n), ", ".join(words)], "accent": grh.accent(f + "/x")})
    ht = c.table(X0, y, [("Folder", tw[0]), ("Names", tw[1]), ("Words with a name declared there", tw[2])], trows,
                 size=S)
    kx = X0 + sum(tw) + 60
    n_new = sum(n for f, n in where.items() if f.startswith("New/"))
    c.card(kx, y, X1 - kx, "Reading the table", [
        f"**What was looked up.** The glossary gives {counts[1]} Lean names for its {counts[0]} words. Each was "
        f"looked up in the source as the guide writes it, and each is found exactly once: {counts[1] - n_fields} as "
        f"a declaration and {n_fields} as a field of a structure. The {len(tabled)} names in the tables of "
        "letters and of sizes were looked up the same way, and are found once each too.",
        f"**Where they are.** {n_new} of the {counts[1]} names are declared in the folders of the argument and "
        f"{counts[1] - n_new} in `Lib`. The folder with the most is the one that fixes the data and states the "
        "theorems, drawn file by file in diagram R3.",
        "**What this does not check.** That a name exists says nothing of what it means: the meaning beside it "
        "is the guide's, quoted, and no Lean was built to compare the two.",
    ], "grey", size=S, tint=False, h=ht)
    return c
