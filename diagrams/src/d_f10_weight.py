"""F10 — The weight of a file: every file of the proof with its lines of code, the declarations it declares, and how
many of them the five theorems of Main.lean use.

F3 places every file by its distance from Main along the import lines, and the folder posters give a file's lines
of code. Neither says how much of a file the proof rests on. This poster sets the two measures side by side for all
803 files: the lines of code, counted from the text, and the declarations joined to a compiled constant with those
of them a walk from the five theorems reaches, read from lean-refs.json (tools/lean-refs.py, from a build of the
proof; no Lean is built to draw this). It records the totals (TOTALS), the measures by folder (BY_FOLDER) and the
files with the most declarations used (TOP)."""
import collections

import grh
from cards import band
from lib import Canvas

ID, SLUG = "F10", "weight"

W = 3400
S = 13

# Files, lines of code, compiled constants and those used, declarations joined and those used.
TOTALS = (803, 299902, 64456, 49823, 23228, 22706)
# By folder: files, lines of code, declarations joined, declarations used.
BY_FOLDER = {
    "Lib/Adelic": [54, 16465, 1666, 1622],
    "Lib/Analytic": [10, 2555, 149, 149],
    "Lib/Base": [1, 7, 1, 1],
    "Lib/CM": [16, 5566, 577, 573],
    "Lib/ClassField": [42, 14573, 1062, 1029],
    "Lib/Cohomology": [30, 12780, 971, 949],
    "Lib/Cyclotomic": [5, 2522, 136, 136],
    "Lib/DiscreteSeries": [40, 15726, 1276, 1254],
    "Lib/GLn": [13, 5063, 415, 404],
    "Lib/GaloisRep": [31, 12446, 673, 665],
    "Lib/General": [68, 16983, 1712, 1692],
    "Lib/LocalGL": [13, 6025, 402, 399],
    "Lib/PadicComparison": [18, 7164, 481, 480],
    "Lib/PadicHodge": [24, 10326, 897, 866],
    "Lib/Shimura": [43, 18884, 1185, 1164],
    "Lib/SiegelWeil": [27, 9707, 663, 653],
    "Lib/Speed": [1, 56, 2, 2],
    "Lib/Weil": [59, 20644, 1883, 1810],
    "Main": [1, 7, 5, 5],
    "New/Appendix": [9, 3328, 264, 261],
    "New/Congruences": [53, 22283, 1430, 1406],
    "New/Derivatives": [23, 7669, 695, 680],
    "New/Determinant": [33, 13759, 939, 924],
    "New/Main": [1, 32, 2, 2],
    "New/OneLift": [24, 10681, 718, 708],
    "New/Reduction": [17, 3527, 391, 374],
    "New/Spanning": [91, 39368, 2781, 2686],
    "New/UpperBound": [55, 21744, 1848, 1808],
    "Statements": [1, 12, 4, 4],
}
# The files with the most declarations used, most first, then by path: (file, declarations used, lines of code).
TOP = [
    ("Lib/Adelic/Adeles/Basic", 137, 663),
    ("Lib/Cohomology/Etale/Basic", 122, 581),
    ("Lib/Weil/MixedModel/IsotropicSplitting", 102, 719),
    ("Lib/General/Geometry/LineBundles", 93, 618),
    ("Lib/PadicHodge/PeriodRings/Ainf", 93, 605),
    ("New/OneLift/FalseLifts/BottomOfTower", 93, 1002),
    ("Lib/DiscreteSeries/Bruhat/FloorGroups", 90, 630),
    ("Lib/Weil/Construction/FiniteMultiplier", 90, 600),
    ("New/UpperBound/ElementaryDivisors/RootLemma", 90, 655),
    ("New/Spanning/Unfolding/Setup", 82, 336),
    ("Lib/Weil/Construction/AdelicRepresentation", 81, 565),
    ("New/Determinant/AuxiliaryForms/PathData", 81, 454),
    ("Lib/CM/Sigma/Basic", 80, 596),
    ("Lib/GLn/SchurModule/Basic", 80, 407),
]
N_TOP = 14


def build():
    p = grh.load()
    t = grh.read_refs()
    by_file = t["by_file"]
    files = list(p.contents) + ["Statements", "Main"]
    if set(files) != set(by_file):
        raise ValueError("F10: the files of CONTENTS.md, with Statements and Main, are not those of src/lean-refs.json")
    lines = {q: p.files[q].code_lines for q in files}
    totals = (len(files), sum(lines.values()), sum(v[0] for v in by_file.values()),
              sum(v[1] for v in by_file.values()), sum(v[2] for v in by_file.values()),
              sum(v[3] for v in by_file.values()))
    if totals != TOTALS:
        raise ValueError(f"F10: the files, lines, constants and declarations count {totals}, the diagram says TOTALS "
                         f"{TOTALS}")
    tally = collections.defaultdict(lambda: [0, 0, 0, 0])
    for q in files:
        b = tally[p.folder(q)]
        b[0], b[1], b[2], b[3] = b[0] + 1, b[1] + lines[q], b[2] + by_file[q][2], b[3] + by_file[q][3]
    by_folder = {f: tally[f] for f in sorted(tally)}
    if by_folder != BY_FOLDER:
        raise ValueError("F10: the measures by folder and BY_FOLDER differ for "
                         f"{sorted(f for f in set(by_folder) | set(BY_FOLDER) if by_folder.get(f) != BY_FOLDER.get(f))}")
    most = sorted(((q, by_file[q][3], lines[q]) for q in files), key=lambda x: (-x[1], x[0]))[:N_TOP]
    if most != TOP:
        raise ValueError(f"F10: the files with the most declarations used are {most}, the diagram says TOP")
    longest = sorted(((q, lines[q], by_file[q][3]) for q in files), key=lambda x: (-x[1], x[0]))[:N_TOP]
    both = sorted({q for q, _, _ in most} & {q for q, _, _ in longest})
    n_lines, n_decl, n_used = totals[1], totals[4], totals[5]
    d = t["declarations"]
    none_used = sorted(q for q in files if by_file[q][2] and not by_file[q][3])
    no_decl = sorted(q for q in files if not by_file[q][2])
    lib = [sum(v[i] for f, v in by_folder.items() if f.startswith("Lib/")) for i in range(4)]
    per = sorted(((lines[q] / by_file[q][3], q) for q in files if by_file[q][3]), key=lambda x: (x[0], x[1]))

    c = Canvas(ID, f"The weight of a file: all {len(files)} files, by lines of code and by the declarations the five "
               "theorems use",
               "A file's size is one measure of it: the lines of code it holds. Another is how much of it the proof "
               f"rests on: of the declarations it declares, how many the five theorems of `Main.lean` use. This "
               f"diagram sets the two side by side for every file. The lines are counted from the source text, "
               f"{n_lines:,} in all; the declarations are those the reader finds by their keyword and joins to a "
               f"compiled constant, {n_decl:,}, of which a walk from the five theorems reaches {n_used:,}. **Used "
               "says whether, not how much**: a declaration applied once and one applied a thousand times count "
               "the same. **No Lean is built to draw the diagram**: what is used comes from a build of the proof "
               "at this commit, read once into `lean-refs.json`, which diagram F9 draws by folder.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): every file under `src` for "
               "its lines of code and its declarations, and `CONTENTS.md` for the order of the files; "
               "`lean-refs.json` of this repository, written by `tools/lean-refs.py` from a build with Lean "
               f"{p.main['lean']} and Mathlib at `{p.main['mathlib'][:10]}`, for the declarations joined and used. "
               "The shares and the lists are the diagram's own.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1
    order = list(grh.FOLDER_ACCENT)
    folders = sorted(by_folder, key=lambda f: (order.index(f) if f in order else 99, f))

    def pct(a, b):
        return f"{100 * a / b:.1f}%"

    # ---------------------------------------------------------------------------------- band 1: by folder
    y = band(c, X0, c.y, "1 · The two measures, by folder",
             "For each folder its share of the proof's lines of code and its share of the declarations the five "
             "theorems use. Where the second is the larger, the folder has more used declarations to a line of "
             "code than the proof as a whole; where the first is, fewer.")
    fw = [250, 90, 130, 120, 140, 110, 120]
    frows = [{"cells": [f"`{f}`", str(v[0]), f"{v[1]:,}", pct(v[1], n_lines), f"{v[2]:,}", f"{v[3]:,}",
                        pct(v[3], n_used)], "accent": grh.accent(f + "/x")}
             for f, v in ((f, by_folder[f]) for f in folders)]
    frows.append({"cells": ["all", str(totals[0]), f"{n_lines:,}", "100.0%", f"{n_decl:,}", f"{n_used:,}", "100.0%"],
                  "accent": "grey"})
    hf = c.table(X0, y, [("Folder", fw[0]), ("Files", fw[1]), ("Lines of code", fw[2]), ("Share of lines", fw[3]),
                         ("Declarations", fw[4]), ("Used", fw[5]), ("Share of used", fw[6])], frows, size=S)
    tx = X0 + sum(fw) + 50
    tw = [470, 100, 110]
    c.text(tx, y + 15, f"The {N_TOP} files with the most declarations used", 15, "muted", bold=True)
    h1 = c.table(tx, y + 30, [("File", tw[0]), ("Used", tw[1]), ("Lines of code", tw[2])],
                 [{"cells": [f"`{q}`", str(n), f"{m:,}"], "accent": grh.accent(q)} for q, n, m in most], size=S)
    c.text(tx, y + 30 + h1 + 39, f"The {N_TOP} files with the most lines of code", 15, "muted", bold=True)
    h2 = c.table(tx, y + 30 + h1 + 54, [("File", tw[0]), ("Lines of code", tw[2]), ("Used", tw[1])],
                 [{"cells": [f"`{q}`", f"{m:,}", str(n)], "accent": grh.accent(q)} for q, m, n in longest], size=S)
    kx = tx + sum(tw) + 50
    hk = c.card(kx, y + 30, X1 - kx, "Reading the weights", [
        f"**The proof in two numbers.** {n_lines:,} lines of code hold {n_decl:,} declarations joined to a "
        f"compiled constant, and the five theorems use {n_used:,} of them: one used declaration to "
        f"{n_lines / n_used:.1f} lines.",
        f"**`Lib` and the argument.** `Lib` holds {pct(lib[1], n_lines)} of the lines and "
        f"{pct(lib[3], n_used)} of the declarations used; the folders of the argument and the files above them "
        f"hold {pct(n_lines - lib[1], n_lines)} and {pct(n_used - lib[3], n_used)}.",
        f"**Long is not the same as heavy.** {len(both)} of the {N_TOP} files with the most lines "
        f"{'is' if len(both) == 1 else 'are'} also among "
        f"the {N_TOP} with the most declarations used"
        + (": " + ", ".join(f"`{q}`" for q in both) + "." if both else "."),
        f"**The extremes.** `{per[0][1]}` has a used declaration to every {per[0][0]:.1f} lines, the fewest; "
        f"`{per[-1][1]}` one to every {per[-1][0]:.0f}, the most.",
        (f"**{len(none_used)} file{'s declare' if len(none_used) != 1 else ' declares'} nothing the five theorems "
         "use**: " + ", ".join(f"`{q}`" for q in none_used) + ". " if none_used else
         "**Every file declares something the five theorems use.** ")
        + (f"{len(no_decl)} file{'s have' if len(no_decl) != 1 else ' has'} no joined declaration: "
           + ", ".join(f"`{q}`" for q in no_decl) + "." if no_decl else "Every file has a joined declaration."),
        "**What the measures are not.** A line of code is a line that is not blank and not a comment; a "
        "declaration is one the reader finds by its keyword, so a structure counts once and its fields not at "
        f"all, and {d['read'] - d['joined']} declarations the reader cannot join are in neither count. Used is "
        "reached by the walk F9 describes. Neither measure says how hard a file was to write, or what it proves.",
    ], "grey", size=13.5, tint=False)
    y += max(hf, 30 + h1 + 54 + h2, 30 + hk) + 60

    # ---------------------------------------------------------------------------------- band 2: every file
    y = band(c, X0, y, f"2 · All {len(files)} files",
             "By folder, in the order of `CONTENTS.md`, which lists a file after the files it imports: the lines of "
             "code, the declarations joined to a compiled constant, and those of them the five theorems do not "
             "use, where there are any. Read down each column, then the next.")
    flat = []
    for f in folders:
        flat.append(("group", f, None))
        flat += [("row", f, q) for q in files if p.folder(q) == f]
    ncol, gap = 4, 36
    colw = (X1 - X0 - (ncol - 1) * gap) / ncol
    cw = [round(colw * 0.61), round(colw * 0.12), round(colw * 0.15)]
    cw.append(colw - sum(cw))
    per_col = -(-len(flat) // ncol)
    for i in range(ncol):
        chunk = flat[i * per_col:(i + 1) * per_col]
        trows = []
        if chunk and chunk[0][0] == "row":
            trows.append({"group": f"`{chunk[0][1]}`, continued", "accent": grh.accent(chunk[0][1] + "/x")})
        for kind, f, q in chunk:
            if kind == "group":
                v = by_folder[f]
                trows.append({"group": f"`{f}` · {v[0]} file{'s' if v[0] != 1 else ''} · {v[1]:,} lines · "
                              f"{v[3]:,} used", "accent": grh.accent(f + "/x")})
            else:
                v = by_file[q]
                trows.append([f"`{q}`", f"{lines[q]:,}", str(v[2]), str(v[2] - v[3]) if v[2] - v[3] else ""])
        c.table(X0 + i * (colw + gap), y, [("File", cw[0]), ("Lines", cw[1]), ("Declarations", cw[2]),
                                           ("Not used", cw[3])], trows, size=12.5)
    return c
