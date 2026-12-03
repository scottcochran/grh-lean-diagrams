"""F4 — The two editions: the readable one and the compact one, side by side.

The proof's repository holds the proof twice, `grh/` and `grh-compact/`, and every other poster draws the first.
This one reads both at the pin and sets them beside each other: the files that state the five theorems (FILES),
the sizes (SIZES, and COMPACT folder by folder), the folders of the argument, which are not the same folders
(SERVES, from the compact guide), the declarations of one edition whose name the other also declares (SHARED,
SHARED_LIB, N_SHARED), and the declarations the two guides call Theorems A, B and C, with the rest of the last
step (STEPS). It compares files, counts and names. It compares no statement and no proof: the compact edition's
README says that some of the readable edition's steps use other arguments, and the poster quotes that."""
import collections
import re

import grh
from cards import band, columns, lean_block, node
from grh import abridge, code, linked, paragraphs, rich
from lib import Canvas, fill, fs

ID, SLUG = "F4", "editions"

W = 3400
S = 13.5
R, C = grh.EDITION, grh.COMPACT
ACC = {R: "blue", C: "amber"}          # on this poster a colour is an edition, not a folder
PX_PER_1000 = 8                        # the bars: 8 px for 1,000 lines of code, on every table of the poster

# The sentences of the proof's documents this poster quotes or reads its groups from. The build fails if a
# document no longer has its sentence: re-read the poster's subtitle and band paragraphs against the new text.
SAID = {
    # README.md at the top of the repository, section "Two editions"
    "readable": "`grh/`: readable edition, about 300,000 lines. Start at `grh/GUIDE.md`.",
    "compact": "`grh-compact/`: the same five theorems, about 76,000 lines.",
    # grh-compact/README.md
    "other": "A readable edition, about 300,000 lines, is in ../grh; some of its steps use other arguments.",
    "short": "The proofs are written to be short, not to be easy to read.",
    # grh-compact/GUIDE.md, section 2
    "order": "Read `src/New` in this order: Main; Endgame; then the definitions in Data, Seesaw/IndexTypes and "
             "Trace/GoodIdempotent.",
    "serve": "The other folders serve mainly A (Curve, Columns, TwistedHecke, Core, Seesaw), B (Filling, RealPlace, "
             "DiscreteSeries) and C (Heights, Rows, Exchange, Trace, GaloisRep, Forms, SiegelWeil, Weil; for the "
             "twists, Selmer, Patching and Lift).",
}
# Every file beside `src` that either edition has, and the two files of `src` that state and derive the five
# theorems: how the two editions' copies compare. "the same code" is a Lean file whose lines are the same once
# comments and blank lines are taken out.
FILES = {
    ".gitignore": "the same bytes",
    "ATTRIBUTION.md": "differs",
    "CONTENTS.md": "in the readable edition only",
    "Challenge.lean": "the same bytes",
    "GUIDE.md": "differs",
    "INDEX.md": "in the readable edition only",
    "LICENSE": "the same bytes",
    "NOTICE": "differs",
    "README.md": "differs",
    "REFERENCES.md": "differs",
    "comparator.json": "the same bytes",
    "lake-manifest.json": "the same bytes",
    "lakefile.toml": "the same bytes",
    "lean-toolchain": "the same bytes",
    "scripts/PrintAxioms.lean": "the same bytes",
    "src/Main.lean": "the same code, other comments",
    "src/Statements.lean": "the same bytes",
}
# The file paths under `src` that both editions have; of them, those with the same bytes, and those with the same
# code and other comments.
N_PATHS = (74, 1, 1)
# Each edition in numbers, counted here from its Lean files. heads: files with a `/-! … -/` comment; titles: those
# whose first such comment opens with a `#` line; docstrings: declarations with a `/-- … -/` before them.
SIZES = {
    "grh": {"files": 803, "Lib": 495, "New": 306, "lines": 477124, "nonblank": 432527, "code": 299902,
        "heads": 801, "titles": 801, "decls": 23243, "docstrings": 21244,
        "kinds": {"theorem": 1543, "lemma": 16684, "def": 3329, "abbrev": 1045, "structure": 395, "class": 85,
                  "instance": 153, "inductive": 9}},
    "grh-compact": {"files": 794, "Lib": 573, "New": 219, "lines": 112827, "nonblank": 95030, "code": 76149,
        "heads": 792, "titles": 0, "decls": 10386, "docstrings": 6149,
        "kinds": {"theorem": 14, "lemma": 7074, "def": 2127, "abbrev": 778, "structure": 162, "class": 86,
                  "instance": 142, "inductive": 3}},
}
# The compact edition folder by folder: [files, lines of code, declarations]. A folder is the first two components
# of a path, or the file itself at the top. The readable edition's counts are checked against its CONTENTS.md by
# the reader; the compact edition has no such document, so its counts are recorded here.
COMPACT = {
    "Lib/Adelic": [56, 4336, 931], "Lib/Analytic": [5, 510, 41], "Lib/CM": [11, 1249, 189],
    "Lib/ClassField": [55, 4383, 664], "Lib/Cohomology": [45, 4687, 719], "Lib/Cyclotomic": [5, 671, 36],
    "Lib/DiscreteSeries": [50, 3982, 623], "Lib/GLn": [16, 1102, 187], "Lib/GaloisRep": [32, 3234, 225],
    "Lib/General": [82, 5107, 1146], "Lib/LocalGL": [23, 2265, 263], "Lib/PadicComparison": [24, 2366, 276],
    "Lib/PadicHodge": [37, 3792, 627], "Lib/Shimura": [52, 5972, 670], "Lib/SiegelWeil": [13, 1700, 146],
    "Lib/Weil": [67, 5924, 1118], "Main": [1, 7, 5], "New/Columns": [7, 975, 105], "New/Core": [2, 63, 11],
    "New/Curve": [12, 1106, 89], "New/Data": [7, 694, 185], "New/DiscreteSeries": [5, 661, 35],
    "New/Endgame": [4, 299, 29], "New/Exchange": [31, 3012, 301], "New/Filling": [31, 4780, 487],
    "New/Forms": [1, 108, 15], "New/GaloisRep": [1, 45, 2], "New/Heights": [2, 137, 18],
    "New/Lift": [8, 1342, 140], "New/Main": [1, 64, 5], "New/Patching": [2, 334, 10],
    "New/RealPlace": [18, 2328, 237], "New/Rows": [19, 2252, 215], "New/Seesaw": [21, 2102, 303],
    "New/Selmer": [32, 3054, 203], "New/SiegelWeil": [2, 231, 8], "New/Trace": [4, 290, 43],
    "New/TwistedHecke": [8, 948, 74], "New/Weil": [1, 25, 1], "Statements": [1, 12, 4],
}
# The folders of `Lib` that only one edition has.
LIB_ONLY = {"grh": ["Lib/Base", "Lib/Speed"], "grh-compact": []}
# The compact guide's reading order, and the theorem it says each other folder of `New` mainly serves. With
# `New/Main` these must be exactly the folders of the compact edition's `New`.
SERVES = {
    "first": ["Main", "Endgame", "Data"],
    "A": ["Curve", "Columns", "TwistedHecke", "Core", "Seesaw"],
    "B": ["Filling", "RealPlace", "DiscreteSeries"],
    "C": ["Heights", "Rows", "Exchange", "Trace", "GaloisRep", "Forms", "SiegelWeil", "Weil"],
    "C, for the twists": ["Selmer", "Patching", "Lift"],
}
# Names in both editions. A name is a declaration's full name with a leading `New.` left out, since the readable
# edition declares in the namespace `New` and the compact edition does not. SHARED: for each folder of the compact
# edition's `New`, how many of its declarations have a name that a declaration of each folder of the readable
# edition has ("Lib": any folder of its `Lib`). SHARED_LIB: for each subject of the compact `Lib`, how many have
# a name declared in the readable edition's subject of the same name, in another folder of its `Lib`, and in its
# `New`. N_SHARED: the compact declarations with a name the readable edition declares; of them, those whose
# signature after the name is the same text once runs of white space are one space.
SHARED = {
    "New/Columns": {"New/UpperBound": 32},
    "New/Core": {},
    "New/Curve": {"New/Derivatives": 29, "New/UpperBound": 13},
    "New/Data": {"New/Derivatives": 27, "New/Reduction": 71, "New/UpperBound": 12},
    "New/DiscreteSeries": {"New/Appendix": 2, "New/Spanning": 5},
    "New/Endgame": {"New/Determinant": 1, "New/Reduction": 6},
    "New/Exchange": {"New/Determinant": 23, "New/OneLift": 24, "New/Reduction": 4, "New/UpperBound": 31},
    "New/Filling": {"Lib": 1, "New/Spanning": 219},
    "New/Forms": {"New/UpperBound": 2},
    "New/GaloisRep": {"New/Congruences": 1},
    "New/Heights": {"Lib": 1, "New/Reduction": 8, "New/Spanning": 2},
    "New/Lift": {"New/Congruences": 71},
    "New/Main": {"New/Main": 2, "New/Reduction": 2},
    "New/Patching": {},
    "New/RealPlace": {"New/Spanning": 18},
    "New/Rows": {"New/Derivatives": 1, "New/Determinant": 4, "New/OneLift": 22, "New/UpperBound": 5},
    "New/Seesaw": {"New/Derivatives": 6, "New/Determinant": 15, "New/Reduction": 11, "New/Spanning": 2, "New/UpperBound": 96},
    "New/Selmer": {"New/Congruences": 4, "New/Determinant": 2, "New/OneLift": 2, "New/Spanning": 8},
    "New/SiegelWeil": {},
    "New/Trace": {"New/Spanning": 2, "New/UpperBound": 17},
    "New/TwistedHecke": {"New/UpperBound": 12},
    "New/Weil": {},
}
SHARED_LIB = {
    "Lib/Adelic": [618, 80, 0], "Lib/Analytic": [34, 0, 0], "Lib/CM": [104, 29, 0],
    "Lib/ClassField": [415, 37, 0], "Lib/Cohomology": [3, 1, 0], "Lib/Cyclotomic": [3, 0, 0],
    "Lib/DiscreteSeries": [344, 33, 0], "Lib/GLn": [86, 16, 0], "Lib/GaloisRep": [122, 20, 0],
    "Lib/General": [592, 153, 5], "Lib/LocalGL": [179, 12, 0], "Lib/PadicComparison": [1, 0, 0],
    "Lib/PadicHodge": [241, 27, 0], "Lib/Shimura": [206, 13, 0], "Lib/SiegelWeil": [18, 10, 0],
    "Lib/Weil": [650, 45, 0],
}
N_SHARED = (4922, 688)
# The last step, as the documents name it: (what, the readable edition's declarations, the compact edition's).
# A, B, C and main are read from each guide's sentence "The three main theorems are …"; the one-sided bound and
# grh from INDEX.md's table "The last step" and from the compact README's sentence "It proves …"; zeros is the
# other names of `New` in the proof terms of Main.lean, which are the same text in both editions.
STEPS = [
    ("A", ["New.Data.span_short_integralRamified_eq_top", "New.Data.indexLe_normalizedPoincare"],
     ["Data.short_forms"]),
    ("B", ["New.Data.enough_forms"], ["Data.enough_forms"]),
    ("C", ["New.Data.integral_forms_long"], ["Data.integral_forms_long"]),
    ("main", ["New.star_inequality"], ["star_inequality"]),
    ("one-sided", ["New.eventually_primeRemainder_le_rpow"], ["eventually_primeError_le_rpow"]),
    ("grh", ["New.grh"], ["New.grh"]),
    ("zeros", ["New.zeta_zeros_on_line", "New.zeros_on_line"], ["New.zeta_zeros_on_line", "New.zeros_on_line"]),
]
# What each row of STEPS is called on the poster: the guides' words for A, B and C, the READMEs' for the rest.
LABEL = {"A": "Theorem A, short forms", "B": "Theorem B, enough forms", "C": "Theorem C, integral forms are long",
         "main": "The main inequality", "one-sided": "The one-sided bound",
         "grh": "The theorem in half-plane form", "zeros": "From the half-plane to the zeros"}


def _strip(name):
    return name[4:] if name.startswith("New.") else name


def _after_name(d):
    """A declaration's signature after its name, runs of white space as one space."""
    t = " ".join(" ".join(d.sig).split())
    return t[t.find(d.written) + len(d.written):].strip()


def _code(f):
    return [ln.rstrip() for ln in f.code if ln.strip()]


def read(p, k):
    """What the two editions give for every recorded expectation, in the shape each is recorded in."""
    F = p.folder
    got = {}
    # -- the quoted sentences
    root = " ".join(rich((grh.CHECKOUT / "README.md").read_text(encoding="utf-8")).split())
    readme, guide = " ".join(rich(k.readme).split()), " ".join(rich(k.guide).split())
    where = {"readable": root, "compact": root, "other": readme, "short": readme, "order": guide, "serve": guide}
    got["SAID"] = {key: s for key, s in SAID.items() if s in where[key]}
    # -- the files beside src
    names = sorted(set(k.beside[R]) | set(k.beside[C]) | {"src/Main.lean", "src/Statements.lean"})
    files = {}
    for n in names:
        a, b = p.dir / n, k.dir / n
        in_r = n in k.beside[R] or n.startswith("src/")
        in_c = n in k.beside[C] or n.startswith("src/")
        if not (in_r and in_c):
            files[n] = "in the readable edition only" if in_r else "in the compact edition only"
        elif a.read_bytes() == b.read_bytes():
            files[n] = "the same bytes"
        elif n.startswith("src/") and _code(p.files[n[4:-5]]) == _code(k.files[n[4:-5]]):
            files[n] = "the same code, other comments"
        else:
            files[n] = "differs"
    got["FILES"] = files
    both = sorted(set(p.files) & set(k.files))
    got["N_PATHS"] = (len(both), sum(1 for q in both if p.files[q].text == k.files[q].text),
                      sum(1 for q in both if p.files[q].text != k.files[q].text
                          and _code(p.files[q]) == _code(k.files[q])))
    # -- sizes
    sizes = {}
    for e, fs_ in ((R, p.files), (C, k.files)):
        kinds = collections.Counter(d.kind for f in fs_.values() for d in f.decls)
        sizes[e] = {
            "files": len(fs_), "Lib": sum(1 for q in fs_ if q.startswith("Lib/")),
            "New": sum(1 for q in fs_ if q.startswith("New/")),
            "lines": sum(f.n_lines for f in fs_.values()),
            "nonblank": sum(1 for f in fs_.values() for ln in f.raw if ln.strip()),
            "code": sum(f.code_lines for f in fs_.values()),
            "heads": sum(1 for f in fs_.values() if f.module_docs),
            "titles": sum(1 for f in fs_.values() if f.title),
            "decls": sum(kinds.values()),
            "docstrings": sum(1 for f in fs_.values() for d in f.decls if d.doc),
            "kinds": {kd: kinds[kd] for kd in grh.KINDS},
        }
    got["SIZES"] = sizes
    compact = {}
    for q in sorted(k.files):
        e = compact.setdefault(F(q), [0, 0, 0])
        e[0] += 1
        e[1] += k.files[q].code_lines
        e[2] += len(k.files[q].decls)
    got["COMPACT"] = compact
    lib_r = {F(q) for q in p.files if q.startswith("Lib/")}
    lib_c = {F(q) for q in k.files if q.startswith("Lib/")}
    got["LIB_ONLY"] = {R: sorted(lib_r - lib_c), C: sorted(lib_c - lib_r)}
    got["SERVES"] = {"first": k.first, **k.serves}
    # -- names in both
    have = collections.defaultdict(set)              # a name -> the folders of the readable edition that declare it
    sigs = collections.defaultdict(set)
    for q, f in p.files.items():
        for d in f.decls:
            have[_strip(d.name)].add(F(q))
            sigs[_strip(d.name)].add(_after_name(d))
    shared, shared_lib, n, n_same = {}, {}, 0, 0
    for q in sorted(k.files):
        f = F(q)
        row = shared.setdefault(f, collections.Counter()) if q.startswith("New/") else None
        lrow = shared_lib.setdefault(f, [0, 0, 0]) if q.startswith("Lib/") else None
        for d in k.files[q].decls:
            there = have.get(_strip(d.name))
            if not there:
                continue
            n += 1
            n_same += _after_name(d) in sigs[_strip(d.name)]
            if row is not None:
                for g in sorted({"Lib" if x.startswith("Lib/") else x for x in there}):
                    row[g] += 1
            if lrow is not None:
                lrow[0] += f in there
                lrow[1] += any(x.startswith("Lib/") and x != f for x in there)
                lrow[2] += any(x.startswith("New/") for x in there)
    got["SHARED"] = {f: dict(sorted(r.items())) for f, r in shared.items()}
    got["SHARED_LIB"] = shared_lib
    got["N_SHARED"] = (n, n_same)
    # -- the last step
    r3, c3 = grh.three_said(p.guide, f"{R}/GUIDE.md"), k.three
    if k.proves["main"] != c3["main"][0]:
        raise ValueError(f"F4: {C}/README.md and {C}/GUIDE.md name the main inequality differently: "
                         f"{k.proves['main']} and {c3['main'][0]}")
    one = [r for r in p.last_step if r["content"].startswith("The one-sided bound")]
    last = [r for r in p.last_step if r["names"] == ["grh"]]
    if len(one) != 1 or len(last) != 1:
        raise ValueError("F4: INDEX.md's table “The last step” no longer has one row for the one-sided bound and "
                         "one for `grh`")
    mine = grh.main_theorems(p.files["Main"], f"{R}/src/Main.lean")
    if mine != k.theorems:
        raise ValueError(f"F4: the theorems of Main.lean are not the same text in the two editions: {mine} and "
                         f"{k.theorems}")
    used = []
    for _, _, term in mine:
        used += [x for x in re.findall(r"New\.\w+", term) if x not in used]
    steps = [(key, [p.decl(x).name for x in r3[key]], c3[key]) for key in ("A", "B", "C", "main")]
    steps.append(("one-sided", [p.decl(x, one[0]["file"]).name for x in one[0]["names"]], [k.proves["one-sided"]]))
    steps.append(("grh", [p.decl("grh", last[0]["file"]).name], [k.proves["grh"]]))
    zeros = [x for x in used if x != steps[-1][1][0]]
    steps.append(("zeros", zeros, [x for x in used if x != k.proves["grh"]]))
    for _, rs, cs in steps:
        for x in rs:
            if len(p.by_name.get(x, [])) != 1:
                raise ValueError(f"F4: {x} is not exactly one declaration of the readable edition")
        for x in cs:
            k.decl(x)
    got["STEPS"] = steps
    return got


def build():
    p, k = grh.load(), grh.load_compact()
    F = p.folder
    got = read(p, k)
    want = {"SAID": SAID, "FILES": FILES, "N_PATHS": N_PATHS, "SIZES": SIZES, "COMPACT": COMPACT,
            "LIB_ONLY": LIB_ONLY, "SERVES": SERVES, "SHARED": SHARED, "SHARED_LIB": SHARED_LIB,
            "N_SHARED": N_SHARED, "STEPS": STEPS}
    for name, value in want.items():
        if got[name] != value:
            if isinstance(value, dict):
                diff = sorted(x for x in set(value) | set(got[name]) if value.get(x) != got[name].get(x))
                what = "; ".join(f"{x}: the files give {got[name].get(x)!r}, the diagram says {value.get(x)!r}"
                                 for x in diff[:4])
            else:
                what = f"the files give {got[name]!r}, the diagram says {value!r}"
            raise ValueError(f"F4: {name} is not what the two editions say at {p.commit}. {what}. Re-read "
                             f"{R}/ and {C}/ (README.md, GUIDE.md, src) and record what they now say")
    # what the READMEs say of the sizes, each rounded as the document rounds it
    said = {R: grh.layout_said(p.main["readme"], f"{R}/README.md"), C: k.layout}
    for e in (R, C):
        z = SIZES[e]
        for key in ("code", "nonblank", "lines"):
            if round(z[key], -3) != said[e][key]:
                raise ValueError(f"F4: {e}/README.md says about {said[e][key]:,} for {key}, the files give {z[key]:,}")
        if (z["Lib"], z["New"]) != (said[e]["Lib"], said[e]["New"]):
            raise ValueError(f"F4: {e}/README.md gives Lib {said[e]['Lib']} files and New {said[e]['New']}, the "
                             f"tree has {z['Lib']} and {z['New']}")
    c_new = sorted(f for f in COMPACT if f.startswith("New/"))
    grouped = ["New/" + x for g in SERVES.values() for x in g]
    if sorted(grouped) != c_new or len(set(grouped)) != len(grouped):
        raise ValueError(f"F4: the folders {C}/GUIDE.md names are not the folders of {C}/src/New: "
                         f"{sorted(set(grouped) ^ set(c_new))}")
    zr, zc = SIZES[R], SIZES[C]
    topics = p.topics
    r_new = [t["folder"] for t in topics] + ["New/Main"]
    lib_subjects = sorted(f for f in COMPACT if f.startswith("Lib/"))

    def cfolder(f):
        """A folder or top file of the compact edition, linked to it at the pin."""
        url = k.file_url(f) if f in k.files else k.folder_url(f)
        return linked(url, f"`{f}`")

    def pct(a, b):
        return f"{100 * a / b:.0f}%"

    def rsize(f):
        qs = [q for q in p.files if F(q) == f]
        return len(qs), p.code_lines(qs), sum(len(p.files[q].decls) for q in qs)

    c = Canvas(ID, "The two editions, side by side: what is the same, what each folder's size becomes, and where "
               "the three theorems are",
               f"The proof's repository holds the proof twice. Its `README.md` lists “{SAID['readable']}” and "
               f"“{SAID['compact']}” Every other diagram of this set draws the first. This one sets the second "
               "beside it: the files that state the five theorems, which are the same; the sizes, by measure and "
               "by subject of `Lib`; the folders of the argument, which are not the same folders; and the "
               "declarations the two guides call Theorems A, B and C. The compact edition's `README.md` says: "
               f"“{SAID['other']}” So the two are not one proof printed twice, and this diagram compares files, "
               "counts and names, never statements or proofs. **No Lean was built** for it. That the five "
               "theorems are stated in the same text in both editions is read here; that either edition proves "
               "them is Lean's to say.",
               W, f"`{grh.REPO}` at {p.commit}, both editions: under `{R}/` and under `{C}/`, the Lean files of "
               "`src` as text, `README.md`, `GUIDE.md` and the files beside `src`, compared byte for byte; "
               f"`{R}/INDEX.md` for the one-sided bound and `grh`; the `README.md` at the top of the repository. "
               "The counts, the bars and the comparison of names are the diagram's own, computed at build time.",
               state=f"State drawn: {grh.REPO} at {p.commit}, editions {R}/ and {C}/")
    X0, X1 = c.x0, c.x1
    rh = round(S * 1.38, 1) + 2 * 9 - 4          # the height of a table row of one line, as Canvas.table sets it

    def bars(x, y, w, rows, cols):
        """The two bars of each row of a table drawn at (.., y) with the columns `cols`, in the column `w` wide
        at x: (readable lines, compact lines), None for no bar. Fails if a row of the table wraps or a bar is
        wider than its column, since the bars are placed by the rows' height."""
        hh = c.table(0, 0, cols, [], size=S, draw=False)
        for i, pair in enumerate(rows):
            if pair is None:
                continue
            for j, (n, e) in enumerate(zip(pair, (R, C))):
                if n is None:
                    continue
                bw = n * PX_PER_1000 / 1000
                if bw > w - 16:
                    raise ValueError(f"F4: a bar of {n:,} lines needs {bw:.0f} px, its column has {w - 16}: widen "
                                     "the column or lower PX_PER_1000")
                by = y + hh + i * rh + 7 + j * 10.5
                look = fill(ACC[e]) if e == C else fs(ACC[e] + "-t", ACC[e]) + ' stroke-width="1.2"'
                c.add(f'<rect x="{x + 8}" y="{by:.1f}" width="{max(bw, 1):.1f}" height="8" rx="1.5" {look}/>',
                      by + 8)
        return hh

    def table(x, y, cols, rows, n_plain, what):
        h = c.table(x, y, cols, rows, size=S)
        hh = c.table(0, 0, cols, [], size=S, draw=False)
        groups = sum(1 for r in rows if isinstance(r, dict) and "group" in r)
        if groups == 0 and abs(h - hh - n_plain * rh) > 0.01:
            raise ValueError(f"F4: a row of the table of {what} wraps, so its bars would not line up: widen a "
                             "column")
        return h

    # ---------------------------------------------------------------------------------- band 1: what is the same
    y = band(c, X0, c.y, "1 · What is the same: the five theorems, and the files that fix them",
             "Each edition is a Lake project of its own with a `src/Statements.lean`, a `src/Main.lean`, a "
             "`Challenge.lean` and a `comparator.json`. Left, the five theorems of `Main.lean`, which are the same "
             "text in both editions once comments are taken out. Middle, every file beside `src` and these two "
             "files of `src`, each compared with its counterpart byte for byte.")
    y += c.legend(X0, y, [("box", ACC[R], f"the readable edition, `{R}/`"),
                          ("box", ACC[C], f"the compact edition, `{C}/`")], title="Legend") + 4
    y += c.para(X0, y, X1 - X0, "On this diagram a colour is an edition, not a folder as on the others. In every "
                f"table with bars the outlined bar is the readable edition's lines of code and the solid bar the "
                f"compact edition's, {PX_PER_1000} px for 1,000 lines, on one scale throughout.", 13, "muted") + 18
    tcols = [("Theorem of `Main.lean`", 400, {"mono": True}), ("Stated with", 380, {"mono": True}),
             ("Proof term, the same in both editions", 520, {"mono": True})]
    h1 = c.table(X0, y, tcols, [[n, pr, term] for n, pr, term in k.theorems], size=S)
    fx = X0 + sum(t[1] for t in tcols) + 50
    fcols = [("File, in each edition", 300), ("The two copies", 330)]
    frows = []
    for n, st in FILES.items():
        url = (k.file_url(n[4:-5]) if n.startswith("src/") else k.doc_url(n)) if "readable edition only" not in st \
            else (p.doc_url(n))
        frows.append([linked(url, f"`{n}`"), st])
    h2 = c.table(fx, y, fcols, frows, size=S)
    kx = fx + sum(t[1] for t in fcols) + 50
    n_same = sum(1 for st in FILES.values() if st == "the same bytes")
    n_diff = sum(1 for st in FILES.values() if st == "differs")
    only = [n for n, st in FILES.items() if "only" in st]
    h3 = c.card(kx, y, X1 - kx, "Read: what “the same five theorems” is, as far as files show it", [
        f"**The statements are one file.** `src/Statements.lean` is {FILES['src/Statements.lean']} in both "
        f"editions: the {len(p.main['props'])} propositions the theorems are stated with are defined once, in "
        "Mathlib's terms. Diagram R1 draws them.",
        f"**The theorems are the same lines.** `src/Main.lean` is {FILES['src/Main.lean']}: the same "
        f"{len(k.theorems)} names, each stated with the same proposition and proved by the same term. The terms "
        "name " + ", ".join(f"`{x}`" for x in STEPS[5][2] + STEPS[6][2]) + ", and each edition declares those "
        "itself, in its own way (band 4).",
        f"**The frame is the same.** {n_same} of the {len(FILES)} files compared have the same bytes, among them "
        "the Lean version (`lean-toolchain`), the Mathlib commit (`lake-manifest.json`), the challenge file and "
        f"the Comparator configuration. {n_diff} differ, all documents: "
        + ", ".join(f"`{n}`" for n, st in FILES.items() if st == "differs") + ". "
        + ", ".join(f"`{n}`" for n in only) + f" {'are' if len(only) != 1 else 'is'} in the readable edition "
        "only, so the compact edition has no list of its files with titles and no table of its results.",
        f"**Under `src` almost nothing else is the same file.** {N_PATHS[0]} file paths are in both editions, of "
        f"{zr['files']} and {zc['files']}. {N_PATHS[1]} of them, `Statements`, has the same bytes, and "
        f"{N_PATHS[2]} more, `Main`, the same code." if N_PATHS[1:] == (1, 1) else
        f"**Under `src`** {N_PATHS[0]} file paths are in both editions, of {zr['files']} and {zc['files']}: "
        f"{N_PATHS[1]} with the same bytes and {N_PATHS[2]} more with the same code.",
        "**What this does not say.** Nothing here ran Lean, so nothing here says that either edition proves the "
        "theorems. Each edition's `README.md` says what was checked of it; R1 quotes the readable edition's.",
    ], "grey", size=S, tint=False, h=max(h1, h2))
    y += max(h1, h2, h3) + 70

    # ---------------------------------------------------------------------------------- band 2: sizes
    y = band(c, X0, y, "2 · Size: the two editions in numbers, and `Lib` subject by subject",
             f"The compact edition's `README.md` says of itself: “{SAID['short']}” Left, each edition counted "
             "from its Lean files by one rule: a line of code is a line that is not blank once comments are taken "
             f"out, and a declaration is a line that starts with one of {len(grh.KINDS)} keywords. Right, the "
             f"{len(lib_subjects)} subjects of `Lib`, which have the same names in both editions. A subject's name opens its folder in the "
             "readable edition, the compact count of files its folder in the compact edition.")
    ncols = [("Counted here", 340), (f"`{R}/`", 130), (f"`{C}/`", 150), ("compact, of readable", 110)]

    def nrow(label, key, sub=None):
        a = zr[key] if sub is None else zr[key][sub]
        b = zc[key] if sub is None else zc[key][sub]
        return [label, f"{a:,}", f"{b:,}", pct(b, a) if a else ""]

    nrows = [nrow("Lean files under `src`", "files"), nrow("… under `src/Lib`", "Lib"),
             nrow("… under `src/New`", "New"), nrow("Lines in all", "lines"),
             nrow("Lines that are not blank", "nonblank"), nrow("Lines of code", "code"),
             ["Lines that are comment alone", f"{zr['nonblank'] - zr['code']:,}", f"{zc['nonblank'] - zc['code']:,}",
              pct(zc["nonblank"] - zc["code"], zr["nonblank"] - zr["code"])],
             nrow("Files with a comment `/-! … -/`", "heads"), nrow("… that opens with a `#` title", "titles"),
             nrow("Declarations", "decls"), nrow("… with a docstring", "docstrings")]
    nrows += [nrow(f"… `{kd}`", "kinds", kd) for kd in grh.KINDS]
    nrows.append(["Lines of code for each declaration", f"{zr['code'] / zr['decls']:.1f}",
                  f"{zc['code'] / zc['decls']:.1f}", ""])
    hn = c.table(X0, y, ncols, nrows, size=S)
    lx = X0 + sum(t[1] for t in ncols) + 50
    bw = 200
    lcols = [("Subject of `Lib`", 190), ("Files: readable", 90), ("compact", 90), ("Lines of code: readable", 110),
             ("compact", 100), ("compact, of readable", 100), ("Lines of code, as bars", bw),
             ("Declarations: readable", 110), ("compact", 100),
             ("Compact declarations whose name the readable edition has: in the same subject", 190),
             ("in another folder of `Lib`", 120), ("in `New`", 80)]
    lrows, lbars = [], []
    for f in lib_subjects:
        rf, rl, rd = rsize(f)
        cf, cl, cd = COMPACT[f]
        s0, s1, s2 = SHARED_LIB[f]
        lrows.append([f"`{f}`", f"{rf:,}", linked(k.folder_url(f), f"{cf:,}"), f"{rl:,}", f"{cl:,}", pct(cl, rl), "",
                      f"{rd:,}", f"{cd:,}", f"{s0:,}", f"{s1:,}" if s1 else "", f"{s2:,}" if s2 else ""])
        lbars.append((rl, cl))
    for f in LIB_ONLY[R]:
        rf, rl, rd = rsize(f)
        lrows.append([f"`{f}`", f"{rf:,}", "none", f"{rl:,}", "", "", "", f"{rd:,}", "", "", "", ""])
        lbars.append((rl, None))
    tot_r = [sum(rsize(f)[i] for f in lib_subjects + LIB_ONLY[R]) for i in range(3)]
    tot_c = [sum(COMPACT[f][i] for f in lib_subjects) for i in range(3)]
    tot_s = [sum(SHARED_LIB[f][i] for f in lib_subjects) for i in range(3)]
    lrows.append({"cells": ["all of `Lib`", f"{tot_r[0]:,}", f"{tot_c[0]:,}", f"{tot_r[1]:,}", f"{tot_c[1]:,}",
                            pct(tot_c[1], tot_r[1]), "", f"{tot_r[2]:,}", f"{tot_c[2]:,}", f"{tot_s[0]:,}",
                            f"{tot_s[1]:,}", f"{tot_s[2]:,}"], "accent": "grey"})
    lbars.append(None)
    hl = table(lx, y, lcols, lrows, len(lrows), "the subjects of `Lib`")
    bars(lx + sum(t[1] for t in lcols[:6]), y, bw, lbars, lcols)
    kx = lx + sum(t[1] for t in lcols) + 50
    ratios = sorted(((COMPACT[f][1] / rsize(f)[1], f) for f in lib_subjects))
    more = [f for f in lib_subjects if COMPACT[f][0] > rsize(f)[0]]
    # the card's headings are this diagram's reading of the counts: the build fails when the counts stop bearing them
    reading = {
        "a quarter of the code, almost as many files": 0.2 <= zc["code"] / zr["code"] <= 0.3
                                                       and zc["files"] / zr["files"] >= 0.95,
        "the compact edition is not bare": zc["heads"] > zc["files"] / 2 and zc["docstrings"] > zc["decls"] / 2
                                           and zc["titles"] == 0,
        "`theorem` is rare in the compact edition": zc["kinds"]["theorem"] * 100 < zc["decls"],
        "every subject of `Lib` shrinks, none evenly": ratios[-1][0] < 1 and ratios[0][0] < ratios[-1][0],
        "names carry over in `Lib`, mostly within a subject": tot_s[0] > tot_s[1] + tot_s[2],
    }
    if not all(reading.values()):
        raise ValueError("F4: the counts no longer bear the card “Reading the sizes”: "
                         + "; ".join(x for x, ok in reading.items() if not ok) + ". Re-read the card and SIZES")
    hk = c.card(kx, y, X1 - kx, "Reading the sizes", [
        f"**The READMEs' round numbers hold.** The readable edition's says about {said[R]['code']:,} lines of "
        f"code, {said[R]['nonblank']:,} non-blank and {said[R]['lines']:,} in all; the compact edition's about "
        f"{said[C]['code']:,}, {said[C]['nonblank']:,} and {said[C]['lines']:,}. Counted here: "
        f"{zr['code']:,}, {zr['nonblank']:,} and {zr['lines']:,}; {zc['code']:,}, {zc['nonblank']:,} and "
        f"{zc['lines']:,}. The build fails if a count no longer rounds to the document's number.",
        f"**A quarter of the code, almost as many files.** The compact edition has {pct(zc['code'], zr['code'])} "
        f"of the readable edition's lines of code in {pct(zc['files'], zr['files'])} of its count of files, and "
        f"{pct(zc['decls'], zr['decls'])} of its count of declarations: {zc['code'] / zc['decls']:.1f} lines of "
        f"code for each declaration against {zr['code'] / zr['decls']:.1f}.",
        f"**The compact edition is not bare.** {zc['heads']} of its {zc['files']} files have a comment "
        f"`/-! … -/`, none with a `#` title, and {zc['docstrings']:,} of its {zc['decls']:,} declarations have a "
        f"docstring ({pct(zc['docstrings'], zc['decls'])}; the readable edition, "
        f"{pct(zr['docstrings'], zr['decls'])}). Its comment lines are {pct(zc['nonblank'] - zc['code'], zc['code'])} "
        f"of its code lines; the readable edition's, {pct(zr['nonblank'] - zr['code'], zr['code'])}.",
        f"**`theorem` is rare in the compact edition:** {zc['kinds']['theorem']} declarations, "
        f"{len(k.theorems)} of them the theorems of `Main.lean`, against {zr['kinds']['theorem']:,}. It writes "
        "`lemma`, also for Theorems A, B and C (band 4).",
        f"**Every subject of `Lib` shrinks, none evenly.** In lines of code, from {pct(ratios[0][0], 1)} of the "
        f"readable subject (`{ratios[0][1]}`) to {pct(ratios[-1][0], 1)} (`{ratios[-1][1]}`). "
        f"{len(more)} of the {len(lib_subjects)} have more files in the compact edition than in the readable one. The readable "
        f"edition's files at the top of `Lib`, " + " and ".join(f"`{f}`" for f in LIB_ONLY[R])
        + ", have no counterpart of that path.",
        f"**Names carry over in `Lib`, mostly within a subject.** {tot_s[0]:,} of the compact `Lib`'s "
        f"{tot_c[2]:,} declarations have a name that the same subject of the readable edition declares "
        f"({pct(tot_s[0], tot_c[2])}). The rule for a name is under band 3; a name in both is not a statement in "
        "both.",
    ], "grey", size=S, tint=False, h=max(hn, hl))
    y += max(hn, hl, hk) + 70

    # ---------------------------------------------------------------------------------- band 3: the argument
    y = band(c, X0, y, f"3 · The argument: {len(topics)} folders in the readable edition, "
             f"{len(c_new) - 1} in the compact one",
             "The folders of `New` are not the same folders. Left, the readable edition's, by the topics of its "
             "guide (diagram R2 draws each). Right, the compact edition's, grouped as its guide groups them: "
             f"“{SAID['order']}” and “{SAID['serve']}” The right-hand columns count, for each compact folder, its "
             "declarations whose name a declaration of each readable folder has. A name is a full name with a "
             "leading `New.` left out: the readable edition declares in the namespace `New`, the compact edition "
             "does not.")
    short = lambda f: f.split("/", 1)[1] if f != "New/Main" else f
    rbw = 340
    rcols = [("Topic, in the readable guide", 300), ("Folder", 190), ("Files", 70), ("Lines of code", 90),
             ("Lines of code, as bars", rbw), ("Declarations", 100),
             ("of them, with a name the compact edition has", 150)]
    c_names = {_strip(d.name) for f in k.files.values() for d in f.decls}
    r_names = {_strip(d.name) for f in p.files.values() for d in f.decls}
    rrows, rbars, r_tot = [], [], [0, 0, 0, 0]
    for f, title in [(t["folder"], t["title"]) for t in topics] + [("New/Main", "The last file")]:
        rf, rl, rd = rsize(f)
        sh = sum(1 for q in p.files if F(q) == f for d in p.files[q].decls if _strip(d.name) in c_names)
        rrows.append([rich(title), f"`{f}`", f"{rf:,}", f"{rl:,}", "", f"{rd:,}", f"{sh:,} ({pct(sh, rd)})"])
        rbars.append((rl, None))
        r_tot = [a + b for a, b in zip(r_tot, (rf, rl, rd, sh))]
    rrows.append({"cells": ["all of `New`", "", f"{r_tot[0]:,}", f"{r_tot[1]:,}", "", f"{r_tot[2]:,}",
                            f"{r_tot[3]:,} ({pct(r_tot[3], r_tot[2])})"], "accent": "grey"})
    rbars.append(None)
    hr = table(X0, y, rcols, rrows, len(rrows), "the readable folders")
    bars(X0 + sum(t[1] for t in rcols[:4]), y, rbw, rbars, rcols)

    cx = X0 + sum(t[1] for t in rcols) + 50
    mw = 104
    cbw = 70
    ccols = ([("Folder, in the compact edition", 210), ("Files", 60), ("Lines of code", 80), ("as bars", cbw),
              ("Declarations", 112), ("with a name the readable edition has", 130)]
             + [(short(f), mw) for f in r_new] + [("`Lib`", 70)])
    group_title = {"first": "Read first, in this order", "A": "Serve mainly Theorem A",
                   "B": "Serve mainly Theorem B", "C": "Serve mainly Theorem C",
                   "C, for the twists": "Serve mainly Theorem C: for the twists"}
    crows, cpos, c_tot = [], [], [0, 0, 0, 0]
    col_tot = collections.Counter()
    hdr = off = c.table(0, 0, ccols, [], size=S, draw=False)
    for g, members in SERVES.items():
        gl = c.table(0, 0, ccols, [{"group": group_title[g]}], size=S, draw=False) - hdr
        crows.append({"group": group_title[g], "accent": ACC[C]})
        off += gl
        for m in members:
            f = "New/" + m
            cf, cl, cd = COMPACT[f]
            row = SHARED[f]
            any_ = sum(1 for q in k.files if F(q) == f for d in k.files[q].decls if _strip(d.name) in r_names)
            crows.append([cfolder(f), f"{cf:,}", f"{cl:,}", "", f"{cd:,}", f"{any_:,} ({pct(any_, cd)})"]
                         + [str(row[x]) if x in row else "" for x in r_new] + [str(row.get("Lib", "") or "")])
            cpos.append((off, cl))
            off += rh
            c_tot = [a + b for a, b in zip(c_tot, (cf, cl, cd, any_))]
            col_tot.update(row)
    crows.append({"cells": ["all of `New`", f"{c_tot[0]:,}", f"{c_tot[1]:,}", "", f"{c_tot[2]:,}",
                            f"{c_tot[3]:,} ({pct(c_tot[3], c_tot[2])})"]
                  + [str(col_tot[x]) if col_tot[x] else "" for x in r_new] + [str(col_tot["Lib"] or "")],
                  "accent": "grey"})
    hc = c.table(cx, y, ccols, crows, size=S)
    if abs(hc - off - rh) > 0.01:
        raise ValueError("F4: a row of the table of the compact folders wraps, so its bars would not line up: "
                         "widen a column")
    bx = cx + sum(t[1] for t in ccols[:3])
    for o, cl in cpos:
        bwid = cl * PX_PER_1000 / 1000
        if bwid > cbw - 16:
            raise ValueError(f"F4: a bar of {cl:,} lines needs {bwid:.0f} px, its column has {cbw - 16}")
        c.add(f'<rect x="{bx + 8}" y="{y + o + 12:.1f}" width="{max(bwid, 1):.1f}" height="8" rx="1.5" '
              f'{fill(ACC[C])}/>', y + o + 20)
    # the reading, under the readable table
    cells = sorted(((n, cf, rf) for cf, row in SHARED.items() for rf, n in row.items()),
                   key=lambda t: (-t[0], t[1], t[2]))
    none = [f for f in c_new if not SHARED[f]]
    ky = y + hr + 36
    n_lib = sum(1 for q, f in k.files.items() if q.startswith("Lib/") for d in f.decls if _strip(d.name) in r_names)
    kb = [
        f"**{N_SHARED[0]:,} of the compact edition's {zc['decls']:,} declarations have a name the readable "
        f"edition declares** ({pct(N_SHARED[0], zc['decls'])}): {n_lib:,} of the "
        f"{tot_c[2]:,} of `Lib`, and {c_tot[3]:,} of the {c_tot[2]:,} of `New` ({pct(c_tot[3], c_tot[2])}).",
        f"**A name in both is not a statement in both.** Of those {N_SHARED[0]:,}, {N_SHARED[1]:,} have a "
        f"signature that is the same text after the name ({pct(N_SHARED[1], N_SHARED[0])}), white space aside. "
        "The others are written differently; whether they state the same, this diagram does not ask. A name "
        "with another prefix than `New.`, or under another `namespace`, is not matched at all.",
        "**Where the names of a compact folder are in the readable edition.** The largest counts: "
        + "; ".join(f"`{short(a)}` and readable `{short(b) if b != 'Lib' else 'Lib'}`, {n}" for n, a, b in cells[:8])
        + ".",
        (f"**{len(none)} compact folders share no name** with the readable edition: "
         + ", ".join(f"`{short(f)}`" for f in none) + ".") if none else
        "**Every compact folder shares a name** with the readable edition.",
        "**The bars.** The readable edition's largest folder of the argument, "
        f"`{max(r_new, key=lambda f: rsize(f)[1])}`, has {max(rsize(f)[1] for f in r_new):,} lines of code; the "
        f"compact edition's largest, `{max(c_new, key=lambda f: COMPACT[f][1])}`, "
        f"{max(COMPACT[f][1] for f in c_new):,}. All of the compact `New` is {c_tot[1]:,} lines, "
        f"{pct(c_tot[1], r_tot[1])} of the readable `New`'s {r_tot[1]:,}.",
        "**No folder is said to become another.** The groups are the compact guide's, the counts are of names. "
        "Neither edition's documents map its folders to the other's.",
    ]
    hk = c.card(X0, ky, sum(t[1] for t in rcols), "Reading the names", kb, "grey", size=S, tint=False,
                h=max(hc - hr - 36, 0))
    y += max(hc, hr + 36 + hk) + 70

    # ---------------------------------------------------------------------------------- band 4: the last step
    y = band(c, X0, y, "4 · The three theorems and the last step, name by name",
             "Both guides name three main theorems in the same words: A, short forms; B, enough forms; C, "
             "integral forms are long. The table pairs the declarations by those words and by the READMEs' words "
             "for the rest; a readable name opens its card on diagram R1, a compact name its line in the source. "
             "Below, the signature of each of Theorems A, B and C as each edition writes it.")
    rdecl = lambda n: p.by_name[n][0]
    scols = [("What the documents call it", 290), ("Readable edition: declaration", 440), ("Kind", 90),
             ("File and line", 430), ("Compact edition: declaration", 300), ("Kind", 80), ("File and line", 330)]
    srows = []
    for key, rs, cs in STEPS:
        rd_, cd_ = [rdecl(n) for n in rs], [k.decl(n) for n in cs]
        srows.append([
            LABEL[key], " ".join(f"`{d.name}`" for d in rd_), " ".join(sorted({d.kind for d in rd_})),
            " ".join(linked(p.decl_url(d), code(f"{d.file}.lean:{d.line}", 60)) for d in rd_),
            " ".join(linked(k.file_url(d.file, d.line), f"`{d.name}`") for d in cd_),
            " ".join(sorted({d.kind for d in cd_})),
            " ".join(linked(k.file_url(d.file, d.line), code(f"{d.file}.lean:{d.line}", 60)) for d in cd_)])
    hs = c.table(X0, y, scols, srows, size=S)
    kx = X0 + sum(t[1] for t in scols) + 50
    all_r = [rdecl(n) for _, rs, _ in STEPS for n in rs]
    all_c = [k.decl(n) for _, _, cs in STEPS for n in cs]
    files_r = sorted({d.file for d in all_r})
    files_c = sorted({d.file for d in all_c})
    differ = [LABEL[key] for key, rs, cs in STEPS if [_strip(n) for n in rs] != [_strip(n) for n in cs]]
    hk = c.card(kx, y, X1 - kx, "Read: names and places, not statements", [
        f"**The pairing is the documents'.** A row is what both editions' documents call by the same words. "
        f"{len(STEPS) - len(differ)} of the {len(STEPS)} rows have the same names in both editions, a leading "
        "`New.` aside; the names differ for: " + "; ".join(differ) + ".",
        f"**Theorem A is {len(STEPS[0][1])} declarations in the readable edition and {len(STEPS[0][2])} in the "
        "compact one.** Whether the one states what the two state together is not compared here.",
        f"**The readable edition spreads the last step over {len(files_r)} files, the compact edition over "
        f"{len(files_c)}:** " + ", ".join(f"`{q}`" for q in files_c) + f". Its `New/Main` declares "
        f"{len(k.files['New/Main'].decls)} of these, where the readable edition's `New/Main` declares "
        f"{len(p.files['New/Main'].decls)}.",
        f"**Kinds.** The readable edition writes `theorem` for {sum(1 for d in all_r if d.kind == 'theorem')} of "
        f"these {len(all_r)} declarations, the compact edition for {sum(1 for d in all_c if d.kind == 'theorem')} "
        f"of its {len(all_c)}. To Lean a `lemma` and a `theorem` are the same kind of declaration.",
        "**The signatures below are quoted**, each from its own edition, cut where marked. They are set side by "
        "side to be read, and nothing here says that two of them agree.",
    ], "grey", size=S, tint=False, h=hs)
    y += max(hs, hk) + 44

    G = 40
    half = (X1 - X0 - 64) / 2

    def sig_card(d, e, w, url):
        paras = [rich(x) for x in paragraphs(d.doc)] if d.doc else []
        foot = [f"**Lean** {linked(url, code(f'{e}/src/{d.file}.lean:{d.line}', 70))}"]
        if e == R:
            foot.append(f"**On R1** `{d.name}`")
        return dict(name=d.name, accent=ACC[e], pill=f"{'readable' if e == R else 'compact'} · {d.kind}",
                    formula=lean_block("\n".join(d.sig), columns(w), 14),
                    say=abridge(paras[0], 560) if paras else None,
                    bullets=[] if paras else ["The source gives this declaration no docstring."], foot=foot,
                    title_mono=True)

    for key, rs, cs in STEPS[:3]:
        c.text(X0, y + 18, LABEL[key], 18, "ink", bold=True)
        y += 34
        wr = (half - (len(rs) - 1) * G) / len(rs)
        wc = (half - (len(cs) - 1) * G) / len(cs)
        row = [(X0 + i * (wr + G), wr, sig_card(rdecl(n), R, wr, p.decl_url(rdecl(n)))) for i, n in enumerate(rs)]
        row += [(X0 + half + 64 + i * (wc + G), wc,
                 sig_card(k.decl(n), C, wc, k.file_url(k.decl(n).file, k.decl(n).line))) for i, n in enumerate(cs)]
        hh = max(node(c, 0, 0, w, draw=False, **kw) for _, w, kw in row)
        for x, w, kw in row:
            node(c, x, y, w, h=hh, **kw)
        y += hh + 36
    return c

