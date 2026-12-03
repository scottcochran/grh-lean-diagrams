"""F6 — Where the tactics are: the steps of the Lean source by folder, and how long its proofs run.

Reads src/lean-tactics.json (grh.read_tactics), the same count as F5: the words that open tactic steps in the
text of every `.lean` file of the readable edition at GRH_COMMIT, sorted into families. Laid out as the folders of
`src` with each one's mix of families, the directories under them with the most steps, how many steps a
declaration's tactic block has, the declarations with the most, and the declarations of the last step with the
steps of each. Nothing was elaborated. The build fails if the steps by folder (COUNTS), the spread (HISTOGRAM),
the longest declarations (LONGEST), the steps of the declarations the documents name (NAMED) or the names with no
declaration (ABSENT) differ from what is recorded here."""
import grh
from cards import band
from grh import code, linked
from lib import Canvas
from tactics import FAMILY_ACCENT, MAIN, OTHER, bars, fmt, mix, pct, source, stacked, swatches

ID, SLUG = "F6", "tactic-areas"

W = 3400
G = 64
S = 13.5
R = grh.EDITION
# The steps in each folder of the readable edition. A folder is the first two components of a path under `src`, or
# the file itself at the top; a file outside `src` is its path.
COUNTS = {
    "Challenge": 5, "Lib/Adelic": 8274, "Lib/Analytic": 1939, "Lib/Base": 1, "Lib/CM": 3421, "Lib/ClassField": 7530,
    "Lib/Cohomology": 5900, "Lib/Cyclotomic": 1391, "Lib/DiscreteSeries": 8876, "Lib/GLn": 2383,
    "Lib/GaloisRep": 6460, "Lib/General": 9143, "Lib/LocalGL": 3370, "Lib/PadicComparison": 3241,
    "Lib/PadicHodge": 5571, "Lib/Shimura": 9292, "Lib/SiegelWeil": 5032, "Lib/Speed": 0, "Lib/Weil": 9649,
    "Main": 0, "New/Appendix": 1930, "New/Congruences": 10549, "New/Derivatives": 3929, "New/Determinant": 6210,
    "New/Main": 31, "New/OneLift": 4896, "New/Reduction": 2104, "New/Spanning": 20851, "New/UpperBound": 10646,
    "Statements": 0, "scripts/PrintAxioms": 0,
}
# The declarations with a tactic block by their steps: 1, 2 to 3, 4 to 7, and so on, the last 256 and more.
HISTOGRAM = [2597, 3424, 4149, 3677, 2282, 742, 11, 0, 0]
# The three declarations with the most steps.
LONGEST = ["New.Data.exists_isTestForm_le_norm_inner_trivialLift", "New.norm_regularL_le_sq",
           "New.Floors.RealPlaceSizes.gauge"]
# The declarations the documents name for the last step (INDEX.md's table "The last step", then the theorems of
# Main.lean), each with its steps.
NAMED = {
    "New.Data.span_short_integralRamified_eq_top": 14, "New.Data.indexLe_normalizedPoincare": 2,
    "New.Data.enough_forms": 0, "New.TwistedLattice.covolume_add_index_nonneg": 14,
    "New.Data.integral_forms_long": 17, "New.star_inequality": 51, "New.eventually_abs_primeRemainder_le": 7,
    "New.eventually_primeRemainder_le_rpow": 25, "New.LFunction_ne_zero_of_primeRemainder_le": 39, "New.grh": 28,
    "riemannHypothesis": 0, "riemannZeta_eq_zero_re": 0, "LFunction_ne_zero_of_half_lt_re": 0,
    "LFunction_eq_zero_re": 0, "LFunction_eq_zero_re_of_isPrimitive": 0,
}
# Those of them that no declaration of the source has under that name, by the rule's naming.
ABSENT = []
SUB_N = 28


def build():
    p = grh.load()
    tc = grh.read_tactics()
    r = tc["editions"][R]
    t, areas, subs = r["totals"], r["areas"], r["subareas"]
    counts = {k: v["steps"] for k, v in areas.items()}
    if counts != COUNTS:
        raise ValueError(f"F6: the steps by folder are {counts}, written for {COUNTS}")
    hist = [h["declarations"] for h in r["histogram"]]
    if hist != HISTOGRAM or sum(hist) != t["tactic_declarations"]:
        raise ValueError(f"F6: the declarations by their steps are {hist}, written for {HISTOGRAM}")
    longest = r["longest"]
    if [x["declaration"] for x in longest[:len(LONGEST)]] != LONGEST:
        raise ValueError(f"F6: the declarations with the most steps are "
                         f"{[x['declaration'] for x in longest[:len(LONGEST)]]}, written for {LONGEST}")
    named = r["named"]
    want = [p.decl(n, row["file"]).name for row in p.last_step for n in row["names"]] \
        + [x["name"] for x in p.main["theorems"]]
    if [x["declaration"] for x in named] != want:
        raise ValueError("F6: lean-tactics.json names other declarations for the last step than INDEX.md and "
                         "Main.lean do now: run tools/tactics.py")
    absent = [x["declaration"] for x in named if x.get("absent")]
    got_named = {x["declaration"]: x["steps"] for x in named if not x.get("absent")}
    if absent != ABSENT or got_named != NAMED:
        raise ValueError(f"F6: the steps of the named declarations are {got_named} and those with no declaration "
                         f"{absent}, written for {NAMED} and {ABSENT}")
    for x in named:                       # the count's line of a declaration is the reader's
        if not x.get("absent") and p.by_name[x["declaration"]][0].line != x["line"]:
            raise ValueError(f"F6: {x['declaration']} is at line {x['line']} in lean-tactics.json and at "
                             f"{p.by_name[x['declaration']][0].line} for the reader")
    if set(MAIN + OTHER) - {"unclassified"} != set(r["families"]):
        raise ValueError(f"F6: the families are {sorted(r['families'])}, the poster colours {MAIN + OTHER}")
    steps, ntac = t["steps"], t["tactic_declarations"]
    new = [x["folder"] for x in p.topics]
    lib = sorted(k for k in areas if k.startswith("Lib/") and areas[k]["steps"] * 1000 >= steps)
    big = new + lib
    small = sorted(k for k in areas if k not in big)
    if any(areas[k]["steps"] * 1000 < steps for k in new):
        raise ValueError("F6: a folder of the argument holds under a thousandth of the steps; band 2 draws all eight")

    def total(keys):
        out = {"files": 0, "declarations": 0, "with_by": 0, "steps": 0, "unclassified": 0, "families": {}}
        for k in keys:
            for f in ("files", "declarations", "with_by", "steps", "unclassified"):
                out[f] += areas[k][f]
            for f, n in areas[k]["families"].items():
                out["families"][f] = out["families"].get(f, 0) + n
        return out

    all_new = total([k for k in areas if k.startswith("New/")])
    all_lib = total([k for k in areas if k.startswith("Lib/")])
    whole = total(list(areas))
    if whole["steps"] != steps or whole["files"] != t["files"]:
        raise ValueError("F6: the folders do not add up to the edition's totals")
    lead = max(big, key=lambda k: (areas[k]["steps"], k))

    c = Canvas(ID, "Where the tactics are: the steps of the Lean source by folder, and how long its proofs run",
               f"Diagram F5 counts the tactic steps of the readable edition's Lean source, {fmt(steps)} of them, by "
               "family and by word. This diagram asks where they are. It shows each folder's steps and its mix of "
               f"families, the directories with the most steps, how many steps a declaration's tactic block runs "
               f"to, the longest, and the declarations of the last step. `New`, the argument, holds "
               f"{pct(all_new['steps'], steps)} of the steps and `Lib`, the background, "
               f"{pct(all_lib['steps'], steps)}; `{lead}` alone holds {pct(areas[lead]['steps'], steps)}. A "
               "**step** is a word that opens a tactic, counted from the text; a **family** is the diagram's own "
               "grouping (F5 has both in full). **Nothing was elaborated and no Lean was built**: a long tactic "
               "block is a long text, not a hard proof.",
               W, f"`diagrams/src/lean-tactics.json`, counted from every `.lean` file of `{grh.REPO}` at "
               f"{p.commit}, the readable edition (`{R}/`), by rule {tc['rule']} of `count-tactics.py` in the "
               "`proof-posters` plugin (version 0.5.0), and sorted by `tools/tactic-families.toml` (sha256 "
               f"{tc['families_sha256'][:12]}…); `GUIDE.md` for the folders of the argument and their order; "
               "`INDEX.md`, the table “The last step”, and `Main.lean` for the declarations of band 6. Every "
               "count is the diagram's own, and so is every family.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {R}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    CW = (WW - 4 * G) / 5

    def colx(i):
        return X0 + i * (CW + G)

    def span(n):
        return n * CW + (n - 1) * G

    # ---------------------------------------------------------------------------------- reading the poster
    y = band(c, X0, c.y, "1 · Reading the diagram")
    key = [
        "**A folder** is the first two components of a file's path under `src`, as on the other diagrams: "
        "`New/Reduction`, `Lib/Weil`. A file's steps are counted under the folder its path is in, which is where "
        "the text is and not which theorem uses it: the count reads no dependency.",
        "**A mix** is a folder's steps by family, drawn as one bar cut in ten: nine families in their colours, "
        "and the rest together in grey (" + ", ".join(OTHER) + "). Two bars of the same length compare shares, "
        "not amounts; the figure after a bar gives the amount. The colours are the families', not the folders' "
        "colours of the other diagrams.",
        "**Steps per declaration** counts the steps of one declaration's tactic blocks, nested ones included. A "
        "declaration with no `by` is not in the spread of band 4.",
    ]
    nums = [
        f"**{fmt(t['files'])} files**, {fmt(sum(areas[k]['files'] for k in big))} of them in the {len(big)} "
        f"folders drawn: the {len(new)} of the argument and the {len(lib)} subjects of `Lib`. The other "
        f"{len(small)} (" + ", ".join(f"`{k}`" for k in small) + ") are single files and hold "
        f"{fmt(sum(areas[k]['steps'] for k in small))} steps.",
        f"**{fmt(len(subs))} directories** one level down, of which band 3 draws the {SUB_N} with the most steps.",
        f"**{fmt(ntac)} declarations** with a tactic block; half of them have fewer than "
        f"{next(h['from'] * 2 for i, h in enumerate(r['histogram']) if sum(hist[:i + 1]) * 2 >= ntac)} steps.",
    ]
    hk = max(c.card(0, 0, span(3), "How to read the diagram", key, draw=False, size=S),
             c.card(0, 0, span(2), "The tree in numbers", nums, draw=False, size=S))
    c.card(colx(0), y, span(3), "How to read the diagram", key, "grey", h=hk, size=S, tint=False)
    c.card(colx(3), y, span(2), "The tree in numbers", nums, "teal", h=hk, size=S, tint=False)
    y += hk + 50

    # ---------------------------------------------------------------------------------- the folders
    y = band(c, X0, y, "2 · The folders",
             "Top: each folder's files, declarations and steps, and the share of its steps in each of nine "
             "families. The folders of the argument are in the order of the proof's guide, the subjects of `Lib` "
             "by name. Bottom: each folder's mix of families, and the whole edition's for comparison.")
    fixed = 250 + 90 + 140 + 190 + 120 + 130 + 150
    acols = [("Folder", 250), ("Files", 90), ("Declarations", 140), ("With a tactic block", 190),
             ("Steps", 120), ("Share of all steps", 130), ("Steps per declaration with a block", 150)]
    fw = (WW - fixed) / len(MAIN)
    acols += [(f, fw) for f in MAIN]

    def arow(name, v, accent=None):
        cells = [name, fmt(v["files"]), fmt(v["declarations"]),
                 f"{fmt(v['with_by'])} ({pct(v['with_by'], v['declarations'])})", fmt(v["steps"]),
                 pct(v["steps"], steps), f"{v['steps'] / v['with_by']:.1f}" if v["with_by"] else "none"] + \
                [pct(v["families"].get(f, 0), v["steps"]) if v["steps"] else "" for f in MAIN]
        return {"cells": cells, "accent": accent} if accent else cells

    rows = [{"group": "The argument: the folders of `New`, in the guide's order", "accent": "grey"}]
    rows += [arow(f"`{k}`", areas[k]) for k in new]
    rows.append(arow("all of `New`", all_new, "grey"))
    rows.append({"group": "The background: the subjects of `Lib`", "accent": "grey"})
    rows += [arow(f"`{k}`", areas[k]) for k in lib]
    rows.append(arow("all of `Lib`", all_lib, "grey"))
    rows.append(arow("the whole edition", whole, "grey"))
    y += c.table(X0, y, acols, rows, size=S) + 30
    y += swatches(c, X0, y) + 14
    y += stacked(c, X0, y, WW, [(k, mix(areas[k]), f"{fmt(areas[k]['steps'])} steps") for k in big]
                 + [("all of New", mix(all_new), f"{fmt(all_new['steps'])} steps"),
                    ("all of Lib", mix(all_lib), f"{fmt(all_lib['steps'])} steps"),
                    ("the whole edition", mix(whole), f"{fmt(steps)} steps")], labelw=260, rowh=30) + 50

    # ---------------------------------------------------------------------------------- the directories
    ranked = sorted(subs, key=lambda k: (-subs[k]["steps"], k))
    y = band(c, X0, y, f"3 · The {SUB_N} directories with the most steps",
             f"One level under the folders. They hold {pct(sum(subs[k]['steps'] for k in ranked[:SUB_N]), steps)} of "
             f"all steps; the first, `{ranked[0]}`, holds {pct(subs[ranked[0]]['steps'], steps)}. Left: steps, to "
             "scale, in the colour the other diagrams give the folder. Right: the mix of families, with the "
             "share of the largest.")
    hw = (WW - G) / 2

    def largest(v):
        f, n = max(mix(v).items(), key=lambda kv: (kv[1], kv[0]))
        return f"{pct(n, v['steps'])} {f}"

    bars(c, X0, y, hw, [(k, subs[k]["steps"], grh.accent(k), f"{fmt(subs[k]['steps'])} · {fmt(subs[k]['files'])} "
                         f"file{'s' if subs[k]['files'] != 1 else ''}") for k in ranked[:SUB_N]],
         labelw=400, mono=True, textw=210)
    stacked(c, X0 + hw + G, y, hw, [(k.split("/", 1)[1], mix(subs[k]), largest(subs[k])) for k in ranked[:SUB_N]],
            labelw=330, rowh=30, textw=210)
    y += SUB_N * 30 + 50

    # ---------------------------------------------------------------------------------- the spread
    y = band(c, X0, y, "4 · How many steps a tactic block runs to",
             f"The {fmt(ntac)} declarations with a tactic block, by their steps. Each bar is a range twice as "
             "wide as the one before.")
    hrows = []
    for i, h in enumerate(r["histogram"]):
        lo = h["from"]
        last = i == len(hist) - 1
        label = f"{lo} and more" if last else (str(lo) if lo == 1 else f"{lo} to {lo * 2 - 1}")
        hrows.append((label + (" step" if lo == 1 else " steps"), h["declarations"], "teal",
                      f"{fmt(h['declarations'])} declarations · {pct(h['declarations'], ntac)}"))
    y += bars(c, X0, y, WW * 0.62, hrows, labelw=200) + 50

    # ---------------------------------------------------------------------------------- the longest
    y = band(c, X0, y, f"5 · The {len(longest)} declarations with the most steps",
             "Each name opens the declaration in the proof's repository at the commit counted. The last column "
             "gives its three largest families.")
    lrows = []
    for x in longest:
        tops = sorted(x["families"].items(), key=lambda kv: (-kv[1], kv[0]))[:3]
        path = x["file"][len("src/"):-len(".lean")]
        lrows.append({"cells": [linked(source(p, R, x["file"], x["line"]), code(x["declaration"], 90)),
                                f"`{p.folder(path)}`", code(path.split("/", 2)[2], 70), fmt(x["steps"]),
                                ", ".join(f"{f} {fmt(n)}" for f, n in tops)], "accent": grh.accent(path)})
    lcols = [("Declaration", 1050), ("Folder", 220), ("File, under the folder", 760), ("Steps", 110),
             ("Largest families", WW - 1050 - 220 - 760 - 110)]
    y += c.table(X0, y, lcols, lrows, size=S) + 50

    # ---------------------------------------------------------------------------------- the last step
    y = band(c, X0, y, "6 · The declarations of the last step",
             "The declarations `INDEX.md` names in its table “The last step”, in its order, and the five theorems "
             "of `Main.lean`: the steps of each one's own tactic block. A name opens its card on diagram R1, a "
             "file and line the source.")
    lw = WW * 0.66
    nrows = []
    for x in named:
        path = x["file"][len("src/"):-len(".lean")]
        if x.get("absent"):
            nrows.append([x["what"], f"`{x['declaration']}`", f"`{path}`", "no declaration of this name", ""])
            continue
        tops = sorted(x["families"].items(), key=lambda kv: (-kv[1], kv[0]))
        nrows.append({"cells": [x["what"], f"`{x['declaration']}`",
                                linked(source(p, R, x["file"], x["line"]), code(f"{path}.lean:{x['line']}", 60)),
                                fmt(x["steps"]) if x["steps"] else "none: a term",
                                ", ".join(f"{f} {fmt(n)}" for f, n in tops)], "accent": grh.accent(path)})
    nh = c.table(X0, y, [("Named by", 210), ("Declaration", 520), ("File and line", 470), ("Steps", 130),
                         ("Its steps by family", lw - 210 - 520 - 470 - 130)], nrows, size=S)
    rx = X0 + lw + G
    n_steps = sum(got_named.values())
    terms = [n for n, s in got_named.items() if not s]
    most = max(got_named.items(), key=lambda kv: (kv[1], kv[0]))
    note = [
        f"**{fmt(n_steps)} steps in {len(got_named)} declarations**, {pct(n_steps, steps)} of the edition's. The "
        "last step is short as text: the steps are in what these declarations name, and in what those name. "
        "This count follows no such chain; diagram R1 draws which of them name which.",
        f"**{len(terms)} are written as terms**, with no tactic block: "
        + ", ".join(f"`{n}`" for n in terms) + ". The five theorems of `Main.lean` are among them; diagram R1 shows "
        "each whole.",
        f"**The longest of them** is `{most[0]}`, {most[1]} steps. The longest declaration of the edition has "
        f"{longest[0]['steps']}.",
        ("**Every name is a declaration of the source** under that name, by the rule's naming, at the line the "
         "reader of the other diagrams finds it.") if not absent else
        ("**No declaration of this name:** " + ", ".join(f"`{n}`" for n in absent) + "."),
    ]
    sh = c.card(rx, y, X1 - rx, "Read with care", note, "grey", size=S, tint=False, h=nh)
    y += max(nh, sh) + 50
    return c
