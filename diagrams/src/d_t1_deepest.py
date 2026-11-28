"""T1 — The longest chain of imports, file by file: 54 files, each importing the one before it, from a file that
imports nothing of the proof up to Main.lean.

A trace is one chain through the whole, read as text: the cards run left to right and down, from the file every
other file rests on to the five theorems. The chain is computed from the `import` lines (from `Main` down, the
import with the longest chain below it; between equals, the first in CONTENTS.md's order) and must be exactly PATH."""
import collections

import grh
from cards import arrows as draw_arrows
from cards import band, node
from grh import abridge, code, linked, rich
from lib import Canvas

ID, SLUG = "T1", "trace-deepest"

W = 3400
G = 64
VG = 84
S = 13
NCOLS = 6

# The chain, from the file that imports no file of the proof to Main: each file has an `import` line naming the one
# before it, and no chain of imports in the proof is longer. The build fails if the files give another.
PATH = [
    "Lib/Speed", "Lib/Base", "Lib/General/Measure/IdempotentKernel", "Lib/Adelic/QuotientMeasure/Basic",
    "Lib/Adelic/Adeles/AdditiveCharacter", "Lib/Adelic/Unitary/Defs", "Lib/GaloisRep/BaseChange/Defs",
    "Lib/General/LinearAlgebra/MatrixPolynomials", "Lib/GaloisRep/Hilbert90/TameActions",
    "Lib/GaloisRep/Hilbert90/UnitaryGroups", "Lib/Adelic/Witt/WittTheorem",
    "Lib/Adelic/Unitary/ComponentsAndBlockSums", "Lib/General/LinearAlgebra/PartnerAlgebra",
    "Lib/Adelic/Unitary/GramMatrix", "Lib/Weil/Construction/WeilData", "Lib/Adelic/Adeles/LocalFactors",
    "Lib/Weil/Construction/FiniteMultiplier", "Lib/Weil/Construction/FiniteCocycle",
    "Lib/Weil/Construction/AdelicRepresentation", "Lib/Weil/Construction/VacuumProjections",
    "Lib/Weil/Construction/ProductsAndTransport", "Lib/Weil/MixedModel/NamedData", "Lib/Weil/DualPair/Defs",
    "Lib/Weil/Construction/ThetaJets", "Lib/Adelic/AutomorphicForms/SmoothAlgebraicForms",
    "Lib/GLn/SchurModule/SchurNorm", "Lib/Adelic/AutomorphicForms/HeckeEigenforms",
    "Lib/Adelic/AutomorphicForms/PAdicGauge", "New/Derivatives/Vacuum/TightFrames",
    "New/Derivatives/Vacuum/IntegralVacuum", "New/Reduction/Data/AdmissibleData", "New/Reduction/Data/Magnitudes",
    "New/Derivatives/Field/ChosenPlaces", "New/Reduction/Data/LevelAndTwists", "New/Reduction/Data/Sizes",
    "New/UpperBound/Objects/LiftChains", "New/UpperBound/Objects/Columns", "New/UpperBound/Objects/Rows",
    "New/Spanning/Multiplicities/HeckeEigensystems", "New/Determinant/Norms/AdjointThetaLift",
    "New/OneLift/HeckeValues/CharacterLiftNorm", "New/Determinant/Twist/FitTwists",
    "New/OneLift/HeckeValues/TwistedRatio", "New/Congruences/GaloisRepresentations/AttachedRepresentations",
    "New/Congruences/GaloisRepresentations/RowsAndColumnsFromLabels", "New/Congruences/FirstOrder/TraceRelations",
    "New/Congruences/FirstOrder/RibetElement", "New/Congruences/FirstOrder/DenominatorBound",
    "New/Congruences/FitTwistsExist", "New/Determinant/Twist/LongForms", "New/Reduction/MainInequality",
    "New/Reduction/OneSidedBound", "New/Main", "Main",
]


def build():
    p = grh.load()
    order = {q: i for i, q in enumerate(list(p.contents) + ["Statements", "Main"])}
    path = ["Main"]
    while p.files[path[-1]].imports:
        path.append(max(p.files[path[-1]].imports, key=lambda i: (p.depth(i), -order[i])))
    path.reverse()
    if path != PATH:
        at = next((i for i, (a, b) in enumerate(zip(path, PATH)) if a != b), min(len(path), len(PATH)))
        raise ValueError(f"T1: the longest chain of imports has {len(path)} files and differs from PATH at step "
                         f"{at + 1}: the files give {path[at:at + 2]}, PATH has {PATH[at:at + 2]}")
    longest = 1 + max(p.depth(q) for q in p.files)
    if len(path) != longest or any(a not in p.files[b].imports for a, b in zip(path, path[1:])):
        raise ValueError(f"T1: PATH is not a chain of imports of the greatest length, {longest} files")
    ties = [b for a, b in zip(path, path[1:])
            if sum(1 for i in p.files[b].imports if p.depth(i) == p.depth(a)) > 1]
    n = len(path)

    c = Canvas(ID, f"The longest chain of imports, file by file: {n} files from `Lib/Speed` to `Main.lean`",
               f"Every file of the proof but one imports other files of the proof, and the longest chain of such "
               f"imports has {n} files. This diagram draws one: each card is a file with its title and the opening "
               "of its head, and each file has an `import` line that names the file before it. **Read it as "
               "text**, left to right and down: it starts at the settings every file rests on, runs through the "
               "background in `Lib`, enters the argument at the theta functions, and ends at the five theorems. "
               "The chain is one cut through the proof, not its outline: a file on it imports many files that are "
               "not on it, and what a file takes from the one before it the import line does not say. "
               "**No Lean was built** for this diagram, and a card says what a file's head states, not that "
               "anything is proved.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): the `import` lines of every "
               "file under `src`, the head of every file on the chain, and `CONTENTS.md` for the order that "
               "settles a tie. The chain, the counts and the abridgements are the diagram's own, computed or cut "
               "as marked.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1
    CW = (X1 - X0 - (NCOLS - 1) * G) / NCOLS

    def colx(i):
        return X0 + i * (CW + G)

    by_folder = collections.Counter(p.folder(q) for q in path)
    y = band(c, X0, c.y, "1 · The chain",
             "**An arrow from A to B**: B has the line `import A`. The number in a card's pill is its place on the "
             "chain. The colour is the folder: grey for `Lib`, one colour for each folder of the argument, amber "
             "for the files at the top.")
    used = [f for f in grh.FOLDER_ACCENT if by_folder[f] and f not in ("Main", "New/Main", "Statements")]
    y += c.legend(X0, y, [("box", "grey", "`Lib`")] + [("box", grh.FOLDER_ACCENT[f], f"`{f}`") for f in used]
                  + [("box", "amber", "`New/Main`, `Main`"), ("arrow", "muted", "A → B: B imports A")],
                  title="Legend") + 26

    def card(i, q):
        f = p.files[q]
        paras = f.paragraphs()
        title = rich(f.title) if f.title else f"{q}.lean"
        others = len(f.imports) - (1 if i else 0)
        foot = [linked(p.file_url(q), code(f"{q}.lean", 52)),
                ("Imports no file of the proof" if not f.imports else "Imports no other file of the proof"
                 if not others else f"Imports {others} other file{'s' if others != 1 else ''} of the proof")
                + f" · imported by {len(p.importers[q])}"]
        return dict(anchor=f.module, name=abridge(title, 96), accent=grh.accent(q), pill=f"{i + 1} · {f.code_lines:,} lines",
                    formula=[], say=abridge(rich(paras[0]), 250) if paras else None,
                    bullets=[] if paras else ["The file has no head."], foot=foot, title_mono=f.title is None,
                    tsize=16)

    pos, rowof = {}, {}
    for r in range(0, n, NCOLS):
        items = [(q, card(r + j, q)) for j, q in enumerate(path[r:r + NCOLS])]
        hh = max(node(c, 0, 0, CW, draw=False, size=S, **kw) for _, kw in items)
        for j, (q, kw) in enumerate(items):
            node(c, colx(j), y, CW, h=hh, size=S, **kw)
            pos[q], rowof[q] = (colx(j), y, CW, hh), r // NCOLS
        y += hh + VG
    y -= VG
    draw_arrows(c, pos, rowof, list(zip(path, path[1:])), grh.accent, VG, G, X0, X1, NCOLS, colx)

    # ---------------------------------------------------------------------------------- the chain in numbers
    y += 60
    y = band(c, X0, y, "2 · The chain in numbers")
    runs = []
    for q in path:
        f = p.folder(q)
        if runs and runs[-1][0] == f:
            runs[-1][1] += 1
        else:
            runs.append([f, 1])
    tw = [300, 150, 190]
    trows = [{"cells": [f"`{f}`", str(by_folder[f]), f"{len(p.under(f)) if f != 'Main' else 1}"],
              "accent": grh.FOLDER_ACCENT.get(f, "grey")}
             for f in sorted(by_folder, key=lambda f: (-by_folder[f], f))]
    ht = c.table(X0, y, [("Folder", tw[0]), ("Files on the chain", tw[1]), ("Files in the folder", tw[2])], trows,
                 size=S)
    kx = X0 + sum(tw) + 60
    n_lib = sum(1 for q in path if q.startswith("Lib/"))
    c.card(kx, y, X1 - kx, "Reading the chain", [
        f"**How it was chosen.** From `Main` down, at each file the import with the longest chain below it. At "
        f"{len(ties)} of the {n - 1} steps two imports tie, and the one `CONTENTS.md` lists first is taken; "
        "so other chains of the same length exist, and they differ from this one only there.",
        f"**Where it runs.** {n_lib} of its {n} files are in `Lib` and {n - n_lib} in the argument and above. In "
        "order, with the number of consecutive files in each folder: "
        + ", ".join(f"{f} {k}" if k > 1 else f for f, k in runs) + ".",
        f"**What it does not show.** The {n} files hold {p.code_lines(path):,} of the proof's "
        f"{p.code_lines(p.files):,} lines of code. Diagram R2 counts the imports between all the folders, and "
        "R3 draws every file of `New/Reduction`, where this chain ends.",
    ], "grey", size=13.5, tint=False, h=ht)
    return c
