"""F9 — What the five theorems use: the declarations of the proof that Lean's compiled files say the five theorems
of Main.lean rest on, the axioms under them, and the declarations they do not use.

The other posters read the source text. This one draws what a build of the proof showed, read once into
lean-refs.json by tools/lean-refs.py: for every compiled declaration what its type and value refer to, and from that
which declarations a walk from the five theorems reaches. No Lean is built to draw it, and nothing here is drawn
from a build directly: the build checks the file against the source (grh.read_refs) and the poster records what it
expects of the file: the counts (COUNTS), the axioms (AXIOMS), the export (EXPORT) and the checker it was given
to (CHECKED), the declarations by folder (BY_FOLDER) and the files with the most unused declarations (TOP)."""
import collections
import re

import grh
from cards import band
from grh import code, linked, rich
from lib import Canvas

ID, SLUG = "F9", "used"

W = 3400
S = 13

# Compiled constants, and those the five theorems use; declarations the reader finds in the source, those joined to
# a constant, and of the joined those used and not used.
COUNTS = (64456, 49823, 23243, 23228, 22706, 522)
# The axioms each of the five theorems reaches, the library's declarations included, by the walk of
# tools/lean-refs.lean and by Lean's `#print axioms`.
AXIOMS = ["Classical.choice", "Quot.sound", "propext"]
# The export of the five theorems: the names it declares, those of them that are constants of the proof, and
# those of them the walk does not reach, which are all recursors.
EXPORT = (222117, 50283, 460)
# The independent checkers the export was given to: (checker, version, declarations checked without an error). Each
# was told to permit AXIOMS and no other.
CHECKED = [("nanoda_lib", "0.4.33", 222117)]
# By folder: files, declarations joined, declarations the five theorems do not use.
BY_FOLDER = {
    "Lib/Adelic": [54, 1666, 44],
    "Lib/Analytic": [10, 149, 0],
    "Lib/Base": [1, 1, 0],
    "Lib/CM": [16, 577, 4],
    "Lib/ClassField": [42, 1062, 33],
    "Lib/Cohomology": [30, 971, 22],
    "Lib/Cyclotomic": [5, 136, 0],
    "Lib/DiscreteSeries": [40, 1276, 22],
    "Lib/GLn": [13, 415, 11],
    "Lib/GaloisRep": [31, 673, 8],
    "Lib/General": [68, 1712, 20],
    "Lib/LocalGL": [13, 402, 3],
    "Lib/PadicComparison": [18, 481, 1],
    "Lib/PadicHodge": [24, 897, 31],
    "Lib/Shimura": [43, 1185, 21],
    "Lib/SiegelWeil": [27, 663, 10],
    "Lib/Speed": [1, 2, 0],
    "Lib/Weil": [59, 1883, 73],
    "Main": [1, 5, 0],
    "New/Appendix": [9, 264, 3],
    "New/Congruences": [53, 1430, 24],
    "New/Derivatives": [23, 695, 15],
    "New/Determinant": [33, 939, 15],
    "New/Main": [1, 2, 0],
    "New/OneLift": [24, 718, 10],
    "New/Reduction": [17, 391, 17],
    "New/Spanning": [91, 2781, 95],
    "New/UpperBound": [55, 1848, 40],
    "Statements": [1, 4, 0],
}
# The files with the most declarations not used, most first, then by path: (file, not used, declarations joined).
TOP = [
    ("New/Spanning/Unfolding/ReducedGroups", 17, 40),
    ("Lib/ClassField/HeckeCharacter/SplittingCharacters", 12, 15),
    ("Lib/Shimura/HeckeTower/HeckeData", 10, 71),
    ("New/Spanning/RemainingTerms/Denominators", 10, 10),
    ("New/Spanning/RemainingTerms/LinkVectors", 10, 28),
    ("New/UpperBound/ElementaryDivisors/Edges", 10, 42),
    ("Lib/Weil/DualPair/WeilAction", 9, 58),
    ("New/Reduction/Data/Sizes", 8, 20),
    ("Lib/Adelic/Adeles/Basic", 7, 144),
    ("Lib/Adelic/Unitary/Defs", 7, 70),
    ("Lib/Weil/Periods/StringPowers", 7, 22),
    ("New/Spanning/Unfolding/TermStructure", 7, 79),
]
KIND = {"axiom": "axiom", "ctor": "constructor", "def": "definition", "inductive": "inductive type",
        "opaque": "opaque", "quot": "quotient", "recursor": "recursor", "theorem": "theorem"}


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


def build():
    p = grh.load()
    t = grh.read_refs()
    k, d, by_file = t["constants"], t["declarations"], t["by_file"]
    counts = (k["all"], k["used"], d["read"], d["joined"], d["used"], d["unused"])
    if counts != COUNTS:
        raise ValueError(f"F9: src/lean-refs.json counts {counts}, the diagram says COUNTS {COUNTS}")
    for th in t["theorems"]:
        if th["axioms"] != AXIOMS or sorted(th["print_axioms"]) != AXIOMS:
            raise ValueError(f"F9: {th['theorem']} reaches the axioms {th['axioms']}, and `#print axioms` gives "
                             f"{th['print_axioms']}; the diagram says {AXIOMS}")
    ex = t["export"]
    export = (ex["declarations"], ex["of_the_proof"], sum(ex["not_walked"].values()))
    if export != EXPORT or ex["axioms"] != AXIOMS or ex["walked_not_declared"] or set(ex["not_walked"]) - {"recursor"}:
        raise ValueError(f"F9: the export counts {export} with the axioms {ex['axioms']}, does not declare "
                         f"{ex['walked_not_declared'][:4]} that the walk reaches, and declares {ex['not_walked']} "
                         f"that it does not; the diagram says EXPORT {EXPORT}, {AXIOMS}, none, and recursors only")
    checked = [(ch["checker"], ch["version"], ch["declarations"]) for ch in t["checked"]]
    if checked != CHECKED or any(ch["permitted_axioms"] != AXIOMS or ch["typechecker_errors"] for ch in t["checked"]):
        raise ValueError(f"F9: src/lean-refs.json names the checkers {checked}, permitting "
                         f"{[ch['permitted_axioms'] for ch in t['checked']]}; the diagram says CHECKED {CHECKED} "
                         f"and {AXIOMS}")
    permitted = sorted(p.main["axioms"])
    if "sorryAx" in AXIOMS:
        raise ValueError("F9: AXIOMS holds sorryAx: the card “Reading the counts” says no theorem rests on a `sorry`")
    tally = collections.defaultdict(lambda: [0, 0, 0])
    for q, v in by_file.items():
        b = tally[p.folder(q)]
        b[0], b[1], b[2] = b[0] + 1, b[1] + v[2], b[2] + v[2] - v[3]
    by_folder = {f: tally[f] for f in sorted(tally)}
    if by_folder != BY_FOLDER:
        raise ValueError("F9: the declarations by folder and BY_FOLDER differ for "
                         f"{sorted(f for f in set(by_folder) | set(BY_FOLDER) if by_folder.get(f) != BY_FOLDER.get(f))}")
    most = sorted(((q, v[2] - v[3], v[2]) for q, v in by_file.items()), key=lambda x: (-x[1], x[0]))[:len(TOP)]
    if most != TOP:
        raise ValueError(f"F9: the files with the most declarations not used are {most}, the diagram says TOP")
    checks = p.readme_section("Checks")
    said = [s for s in re.split(r"(?<=\.) ", checks.split("\n\n")[0])
            if "depend only on the three axioms" in s or "are not used by the five theorems" in s]
    if len(said) != 2:
        raise ValueError(f"F9: {grh.EDITION}/README.md, “Checks”, no longer has its sentences on the three axioms "
                         "and on the declarations the five theorems do not use: re-read it")
    unused = t["unused"]
    all_unused = sorted(q for q, v in by_file.items() if v[2] and not v[3])
    none_unused = sum(1 for v in by_file.values() if v[2] == v[3])
    no_const = sorted(q for q, v in by_file.items() if not v[1])
    kinds = collections.Counter(u["kind"] for u in unused)
    in_new = sum(1 for u in unused if u["file"].startswith("New/"))
    reached = [th["reached"] for th in t["theorems"]]

    c = Canvas(ID, f"What the five theorems use: {d['used']:,} of the proof's {d['joined']:,} declarations, and the "
               f"{d['unused']} they do not",
               "The other diagrams read the proof's source as text. This one draws what **a build of the proof** "
               f"showed, at this commit, with the Lean and the Mathlib it pins: Lean compiled all {len(p.files)} "
               f"files, and each of the five theorems of `Main.lean` rests on the axioms "
               + ", ".join(f"`{a}`" for a in AXIOMS) + " and no other. A walk from the five theorems through what "
               f"each compiled declaration refers to reaches {d['used']:,} of the {d['joined']:,} declarations of "
               f"the source and leaves {d['unused']}, which band 3 lists. **No Lean is built to draw the "
               "diagram**: the build was read once into `lean-refs.json`, which is checked against the source "
               "each time. **Not used is not unproved**: every declaration listed compiled with the rest. Of the "
               "independent checkers the repository names, one, nanoda, was given the export and accepted it; "
               "the other two and Comparator were not run.",
               W, f"`lean-refs.json` of this repository, written by `tools/lean-refs.py` from a build of "
               f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`), with Lean {p.main['lean']} and "
               f"Mathlib at `{p.main['mathlib'][:10]}`; the source of that edition for the file, line and keyword "
               "of every declaration; `README.md`, section “Checks”, quoted; `comparator.json`. The joining of "
               "source declarations to compiled ones, the walk and the counts are this repository's own.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1

    # ---------------------------------------------------------------------------------- band 1: the build
    y = band(c, X0, c.y, "1 · What the build showed",
             f"{linked(p.doc_url('README.md'), '`README.md`')}, “Checks”, says: “{rich(said[0])}” and “{rich(said[1])}”")
    aw = [430, 520, 250]
    c.text(X0, y + 15, "The five theorems", 15, "muted", bold=True)
    ha = c.table(X0, y + 30, [("Theorem of `Main.lean`", aw[0]), ("Axioms it reaches", aw[1]),
                              ("Constants it reaches, the library's included", aw[2])],
                 [{"cells": [f"`{th['theorem']}`", ", ".join(f"`{a}`" for a in th["axioms"]), f"{th['reached']:,}"],
                   "accent": "amber"} for th in t["theorems"]], size=S)
    kw = [250, 150, 150, 150]
    c.text(X0, y + 30 + ha + 39, "The compiled constants of the proof's files, by kind", 15, "muted", bold=True)
    krows = [[KIND[x], f"{v[0]:,}", f"{v[1]:,}", f"{v[0] - v[1]:,}"] for x, v in
             sorted(k["kinds"].items(), key=lambda kv: (-kv[1][0], kv[0]))]
    krows.append(["all", f"{k['all']:,}", f"{k['used']:,}", f"{k['all'] - k['used']:,}"])
    hk = c.table(X0, y + 30 + ha + 54, [("Kind", kw[0]), ("Constants", kw[1]), ("Used", kw[2]), ("Not used", kw[3])],
                 krows, size=S)
    left = 30 + ha + 54 + hk
    kx = X0 + sum(aw) + 60
    hc = c.card(kx, y + 30, X1 - kx, "Reading the counts", [
        f"**The axioms.** `tools/lean-refs.lean` walks from each theorem through the type and the value of every "
        f"declaration it reaches, Mathlib's and Lean's included (between {min(reached):,} and {max(reached):,} "
        "constants), and collects the axioms it meets: the three for each. "
        + (f"They are the three `comparator.json` permits. " if permitted == AXIOMS else
           f"`comparator.json` permits {', '.join(permitted)}. ")
        + "The walk is that script's own. Lean's `#print axioms`, run in the same build by the proof's "
        "`scripts/PrintAxioms.lean`, gives the same three for each theorem, and so does the README. No `sorryAx` "
        "is among them, so no theorem rests on a `sorry`.",
        f"**Constants and declarations.** A constant is anything the compiled files hold: {k['all']:,} in the "
        f"proof's {len(p.files)} files, most of them made by Lean beside what the source declares (a proof taken "
        "out of a definition, an equation lemma, a constructor). A declaration is what the reader of the other "
        f"diagrams finds in the source by its keyword: {d['read']:,}. {d['joined']:,} of them are joined to the "
        f"constant of the same file with the same name, {d['joined_as_written']} of those by the name as written "
        f"alone; {d['read'] - d['joined']} are not joined, where the reader does not read the name as Lean does, "
        "and are counted neither as used nor as not used.",
        "**Used.** A constant is used when the walk from the five theorems reaches it: from a constant to all "
        "that its type or value refers to, from an inductive type to its constructors, from a constructor or a "
        f"recursor to its type. A declaration is used when its constant is: {d['used']:,} are, {d['unused']} are "
        "not.",
        f"**The export.** The README's command for an export of the five theorems with all they depend on, run "
        f"in the same build with `lean4export` {ex['exporter']['version']}, wrote {ex['declarations']:,} "
        f"declarations, the three axioms among them and no other. {ex['of_the_proof']:,} of them are constants of "
        f"the proof: every one of the {k['used']:,} the walk reaches, and {export[2]} more, each the recursor of an "
        "inductive type, which an export writes with its type whether or not a term names it. So the two readings "
        "of the build agree on what is used.",
        "**An independent checker.** " + " ".join(
            f"The export was given to nanoda (`{ch['checker']}` {ch['version']}), a checker of Lean's terms written "
            f"apart from Lean, told to permit the three axioms and no other: it checked all "
            f"{ch['declarations']:,} declarations and reported no typechecker error"
            + (f"; it also printed “{'; '.join(ch['other_messages'])}”, a message of its printer and not of its "
               "checking." if ch["other_messages"] else ".") for ch in t["checked"])
        + " That says the kernel's rules accept the terms, not that the statements say what the mathematics means.",
        "**What was not checked.** The build and the checker's run were made once, on one machine, and what they "
        "showed is in `lean-refs.json`; the diagram's own build checks that file against the source's bytes, its "
        "declarations and this commit, and cannot check which constant refers to which or repeat the run. The "
        "export was not given to con-leche or con-ron, the other checkers the README names, and Comparator was "
        "not run.",
    ], "grey", size=13.5, tint=False)
    y += max(left, 30 + hc) + 60

    # ---------------------------------------------------------------------------------- band 2: by folder
    y = band(c, X0, y, "2 · By folder",
             "The declarations of each folder that are joined to a compiled constant, and those of them the five "
             "theorems do not use.")
    fw = [250, 100, 150, 130, 130, 130]
    order = list(grh.FOLDER_ACCENT)
    frows = [{"cells": [f"`{f}`", str(v[0]), f"{v[1]:,}", f"{v[1] - v[2]:,}", str(v[2]) if v[2] else "",
                        f"{100 * v[2] / v[1]:.1f}%" if v[2] else ""], "accent": grh.accent(f + "/x")}
             for f, v in sorted(by_folder.items(), key=lambda kv: (order.index(kv[0]) if kv[0] in order else 99,
                                                                   kv[0]))]
    tot = [sum(v[i] for v in by_folder.values()) for i in range(3)]
    frows.append({"cells": ["all", str(tot[0]), f"{tot[1]:,}", f"{tot[1] - tot[2]:,}", str(tot[2]),
                            f"{100 * tot[2] / tot[1]:.1f}%"], "accent": "grey"})
    hf = c.table(X0, y, [("Folder", fw[0]), ("Files", fw[1]), ("Declarations", fw[2]), ("Used", fw[3]),
                         ("Not used", fw[4]), ("Share not used", fw[5])], frows, size=S)
    tx = X0 + sum(fw) + 50
    tw = [560, 110, 130]
    c.text(tx, y + 15, f"The {len(TOP)} files with the most declarations not used", 15, "muted", bold=True)
    ht = c.table(tx, y + 30, [("File", tw[0]), ("Not used", tw[1]), ("Declarations", tw[2])],
                 [{"cells": [f"`{q}`", str(n), str(m)], "accent": grh.accent(q)} for q, n, m in most], size=S)
    kx = tx + sum(tw) + 50
    hk = c.card(kx, y + 30, X1 - kx, "Reading the table", [
        f"**Most files are used whole.** In {none_unused} of the {len(by_file)} files every joined declaration is "
        f"used; the {d['unused']} that are not are in the other {len(by_file) - none_unused}.",
        (f"**{len(all_unused)} file{'s have' if len(all_unused) != 1 else ' has'} no declaration that is used**: "
         + ", ".join(f"`{q}`" for q in all_unused) + ". " if all_unused else
         "**Every file has a declaration that is used.** ")
        + (f"Counting every constant, those Lean made included, the walk reaches none of {len(no_const)} "
           f"file{'s' if len(no_const) != 1 else ''}: " + ", ".join(f"`{q}`" for q in no_const) + "."
           if no_const else "Counting every constant, those Lean made included, the walk reaches some of every "
           "file."),
        f"**Where they are.** {in_new} of the {d['unused']} are in the folders of the argument and "
        f"{d['unused'] - in_new} in `Lib`. By the keyword the source writes: "
        + ", ".join(f"{n} `{w}`" for w, n in sorted(kinds.items(), key=lambda kv: (-kv[1], kv[0]))) + ".",
        "**What the count does not say.** Why a declaration is not used: the README says such declarations state "
        "results for their own sake or serve automation, and this diagram did not sort them. A lemma that only "
        "`simp` could have applied is used only where `simp` did apply it.",
    ], "grey", size=13.5, tint=False)
    y += max(hf, 30 + ht, 30 + hk) + 60

    # ---------------------------------------------------------------------------------- band 3: the list
    y = band(c, X0, y, f"3 · The {d['unused']} declarations the five theorems do not use",
             "Every declaration of the source that is joined to a compiled constant the walk does not reach, by "
             "folder and file in the order of their paths, with its keyword and its line. Read down each column, "
             "then the next.")
    flat, prev = [], None
    for u in unused:
        fo = p.folder(u["file"])
        if fo != prev:
            flat.append(("group", fo, None))
            prev = fo
        flat.append(("row", fo, u))
    ncol, gap = 3, 36
    colw = (X1 - X0 - (ncol - 1) * gap) / ncol
    cw = [round(colw * 0.50), round(colw * 0.09)]
    cw.append(colw - sum(cw))
    per = -(-len(flat) // ncol)
    for i in range(ncol):
        chunk = flat[i * per:(i + 1) * per]
        trows = []
        if chunk and chunk[0][0] == "row":
            trows.append({"group": f"`{chunk[0][1]}`, continued", "accent": grh.accent(chunk[0][1] + "/x")})
        for kind, fo, u in chunk:
            if kind == "group":
                trows.append({"group": f"`{fo}` · {by_folder[fo][2]}", "accent": grh.accent(fo + "/x")})
            else:
                trows.append([broken(u["declaration"], 66), u["kind"],
                              linked(p.file_url(u["file"], u["line"]), code(f"{u['file']}.lean:{u['line']}", 60))])
        c.table(X0 + i * (colw + gap), y, [("Declaration", cw[0]), ("Keyword", cw[1]), ("File and line", cw[2])],
                trows, size=12.5)
    return c
