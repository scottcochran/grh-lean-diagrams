"""R1 — Main.lean, theorem by theorem: the five theorems, the definitions they are stated with, and the last step of
the proof, from the three theorems A, B and C through the main inequality to the theorem in half-plane form.

Every card is read from the proof's files at build time (grh.py): the Lean panel is the declaration's signature as
the source writes it, the line in italics and the bullets are its docstring, and the footer's INDEX.md line is that
document's sentence on it. An arrow from A to B says that the source text of B names A. The declarations drawn are
those of DRAWN, and the build fails if the arrows are not exactly the ones listed in EXPECTED, or if they are not
exactly the references Lean records among those declarations (lean-refs.json, read from a build by
tools/lean-refs.py)."""
import re

import grh
from cards import band, columns, lean_block, lean_lines, node
from cards import arrows as draw_arrows
from grh import abridge, code, linked, paragraphs, rich
from lib import Canvas

ID, SLUG = "R1", "main-theorems"

W = 3400
G = 64             # the gutter between columns, where arrows run
VG = 96            # the gap between rows
S = 13.5

# Where each declaration sits: full name -> (row, column, columns spanned). What a declaration's text names sits
# above it. The drawn set is: the declarations INDEX.md's table "The last step" names, every declaration of
# New/Reduction/OneSidedBound (the file that joins the main inequality to `New.grh`), `New.eventually_exists_data`,
# the two lemmas of New/Main, and the five theorems of Main.lean. The build checks that the set is that.
PLACE = {
    "New.TwistedLattice.covolume_add_index_nonneg": (0, 3, 1),
    "New.Data.span_short_integralRamified_eq_top": (1, 0, 1), "New.Data.indexLe_normalizedPoincare": (1, 1, 1),
    "New.Data.enough_forms": (1, 2, 1), "New.Data.integral_forms_long": (1, 3, 1),
    "New.eventually_exists_data": (1, 4, 1),
    "New.star_inequality": (2, 1, 2), "New.eventually_abs_primeRemainder_le": (2, 3, 1),
    "New.eventually_exists_data_scales": (2, 4, 1),
    "New.Data.primeRemainder_le": (3, 1, 2), "New.eventually_abs_primeRemainder_exp_le": (3, 3, 1),
    "New.primeRemainder_sub_primeRemainder_floor_le": (4, 0, 1), "New.natFloor_rpow_le_two_mul_rpow": (4, 1, 1),
    "New.eventually_primeRemainder_natCast_le": (4, 2, 1), "New.dvd_two_mul_succ_and_not_dvd_succ": (4, 3, 1),
    "New.LFunction_ne_zero_of_primeRemainder_le": (4, 4, 1),
    "New.eventually_primeRemainder_le_rpow": (5, 2, 1),
    "New.zeta_zeros_on_line": (6, 1, 1), "New.grh": (6, 2, 1), "New.zeros_on_line": (6, 3, 1),
    "riemannZeta_eq_zero_re": (7, 0, 1), "riemannHypothesis": (7, 1, 1), "LFunction_ne_zero_of_half_lt_re": (7, 2, 1),
    "LFunction_eq_zero_re": (7, 3, 1), "LFunction_eq_zero_re_of_isPrimitive": (7, 4, 1),
}
DRAWN_FILE = "New/Reduction/OneSidedBound"
DRAWN_ALSO = ["New.eventually_exists_data"]
BANDS = {0: "2 · The three theorems, and the data",
         2: "3 · The main inequality and the one-sided bound",
         6: "4 · The theorem, and Main.lean"}
BAND_SUB = {
    0: "Theorems A, B and C are the inputs of the main inequality: A in two parts, short forms and small index; B, "
       "enough forms; C, integral forms are long, which rests on the product formula for a Gram determinant drawn "
       "above it. `New.eventually_exists_data` gives the data all of them are stated on. Their proofs are the rest "
       "of the proof, which this diagram does not draw: diagram R2 is the map of it.",
    2: "The main inequality `New.star_inequality` combines A, B and C. Divided through and joined to the prime "
       "number theorem at a second, much larger cut-off, it bounds the remainder of a prime sum from one side, "
       "first at integers, then at all real numbers.",
    6: "`New.grh` turns the one-sided bound into the non-vanishing of every Dirichlet L-function to the right of "
       "1/2, by the criterion drawn beside the bound. The five theorems of `Main.lean` are `New.grh` and what "
       "follows from it by the two lemmas of `New/Main`.",
}
# The edges among the drawn declarations, (named, namer): the source text of the second names the first. The build
# fails if the text gives others.
EXPECTED = [
    ("LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive"),
    ("New.Data.enough_forms", "New.star_inequality"),
    ("New.Data.indexLe_normalizedPoincare", "New.star_inequality"),
    ("New.Data.integral_forms_long", "New.star_inequality"),
    ("New.Data.primeRemainder_le", "New.eventually_primeRemainder_natCast_le"),
    ("New.Data.span_short_integralRamified_eq_top", "New.star_inequality"),
    ("New.LFunction_ne_zero_of_primeRemainder_le", "New.grh"),
    ("New.TwistedLattice.covolume_add_index_nonneg", "New.Data.integral_forms_long"),
    ("New.dvd_two_mul_succ_and_not_dvd_succ", "New.eventually_primeRemainder_le_rpow"),
    ("New.eventually_abs_primeRemainder_exp_le", "New.eventually_primeRemainder_natCast_le"),
    ("New.eventually_abs_primeRemainder_le", "New.eventually_abs_primeRemainder_exp_le"),
    ("New.eventually_exists_data", "New.eventually_exists_data_scales"),
    ("New.eventually_exists_data_scales", "New.eventually_primeRemainder_natCast_le"),
    ("New.eventually_primeRemainder_le_rpow", "New.grh"),
    ("New.eventually_primeRemainder_natCast_le", "New.eventually_primeRemainder_le_rpow"),
    ("New.grh", "LFunction_eq_zero_re"),
    ("New.grh", "LFunction_ne_zero_of_half_lt_re"),
    ("New.grh", "riemannHypothesis"),
    ("New.natFloor_rpow_le_two_mul_rpow", "New.eventually_primeRemainder_le_rpow"),
    ("New.primeRemainder_sub_primeRemainder_floor_le", "New.eventually_primeRemainder_le_rpow"),
    ("New.star_inequality", "New.Data.primeRemainder_le"),
    ("New.zeros_on_line", "LFunction_eq_zero_re"),
    ("New.zeta_zeros_on_line", "riemannHypothesis"),
    ("riemannHypothesis", "riemannZeta_eq_zero_re"),
]
# What the text of the source says where the repository's README makes a claim this diagram can read for itself:
# the lines of code, comments left out, that hold the word `sorry`, and those that begin with `axiom`.
N_SORRY = 0
N_AXIOM = 0


def build():
    p = grh.load()
    main = p.main
    stm = main["theorems"]
    props = main["props"]

    # ---------------------------------------------------------------------------------- what is drawn
    drawn = {}
    index_line = {}
    for row in p.last_step:
        for n in row["names"]:
            d = p.decl(n, row["file"])
            drawn[d.name] = d
            index_line[d.name] = row["content"]
    for d in p.files[DRAWN_FILE].decls + p.files["New/Main"].decls + [t["decl"] for t in stm]:
        drawn[d.name] = d
    for n in DRAWN_ALSO:
        drawn[n] = p.decl(n)
    if set(drawn) != set(PLACE):
        raise ValueError(f"R1: the declarations to draw and PLACE differ: {sorted(set(drawn) ^ set(PLACE))}; re-read "
                         f"INDEX.md's table “The last step”, {DRAWN_FILE}, New/Main and Main")
    for d in drawn.values():
        if len(p.by_last[d.last]) != 1:
            raise ValueError(f"R1: {d.last} is the last component of {len(p.by_last[d.last])} declarations, so the "
                             f"text of a file cannot say which one it names: {p.by_last[d.last]}")
    order = sorted(drawn)
    edges = [(a, b) for b in order for a in order if p.names(drawn[a], drawn[b])]
    if set(edges) != set(EXPECTED):
        raise ValueError(f"R1: the arrows and what the source text names differ: {sorted(set(edges) ^ set(EXPECTED))}")
    graph = grh.read_refs()["graph"]
    if set(drawn) - set(graph):
        raise ValueError(f"R1: src/lean-refs.json's graph has no {sorted(set(drawn) - set(graph))}: add their files "
                         "to `graph` in tools/meta-lean-refs.json and run tools/lean-refs.py")
    recorded = [(a, b) for b in order for a in graph[b] if a in drawn]
    if set(recorded) != set(EXPECTED):
        raise ValueError("R1: the arrows and the references Lean records among the drawn declarations "
                         f"(src/lean-refs.json) differ: {sorted(set(recorded) ^ set(EXPECTED))}")
    n_sorry, n_axiom = p.count_code(r"\bsorry\b"), p.count_code(r"^axiom\b")
    if (n_sorry, n_axiom) != (N_SORRY, N_AXIOM):
        raise ValueError(f"R1: the source has {n_sorry} lines of code with `sorry` and {n_axiom} that begin with "
                         f"`axiom`, the diagram says {N_SORRY} and {N_AXIOM}")
    names_of = {b: [a for a, x in edges if x == b] for b in order}
    named_by = {a: [b for x, b in edges if x == a] for a in order}
    main_names = {t["name"] for t in stm}

    n_files = len(p.files)
    n_code = p.code_lines(p.files)
    n_decls = sum(len(f.decls) for f in p.files.values())
    c = Canvas(ID, "`Main.lean`, theorem by theorem: the five theorems, the definitions they are stated with, and "
               "the last step of the proof",
               f"The readable edition of the proof is {n_files:,} Lean files and {n_code:,} lines of code. This "
               "diagram draws its top: the five theorems of `Main.lean`, the four definitions of `Statements.lean` "
               "they are stated with, and the chain by which the hard one, `New.grh`, is reached from the three "
               "theorems the proof calls A, B and C. Each card is one Lean declaration: its signature as the source "
               "writes it, its docstring, and which of the other drawn declarations its text names. **Read it from "
               "the foot up**: the five theorems are at the bottom, and everything above is what their proofs "
               "name. **No Lean is built** to draw this diagram: a declaration is found by its keyword, and an arrow "
               "says that one declaration's text names another, which is a reading of the source text and not "
               f"Lean's own resolution of the name. The {len(EXPECTED)} arrows are also the references Lean records "
               f"among the {len(PLACE)} declarations, read once from a build of the proof at this commit "
               "(`lean-refs.json`), and the diagram is not drawn if the two differ. A card says what a declaration "
               "states, not that it is proved; band 5 quotes what the repository says has been checked, and "
               "diagram F9 draws what a build of it showed.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): `src/Main.lean`, "
               "`src/Statements.lean`, `comparator.json`, `Challenge.lean`, `lean-toolchain`, `lakefile.toml` and "
               "`README.md`; `INDEX.md` for the table “The last step”; the source of every drawn declaration for "
               "its signature, docstring, file and line; and `lean-refs.json` of this repository, read from a "
               "build of the proof, for the references the arrows are compared with. The arrows, the counts and "
               "the abridgements are the diagram's own, computed or cut as marked.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1
    WW = X1 - X0
    CW = (WW - 4 * G) / 5

    def colx(i):
        return X0 + i * (CW + G)

    def span(n):
        return n * CW + (n - 1) * G

    c.aliases.update({d.written: d.name for d in drawn.values()})
    for row in p.last_step:
        for n in row["names"]:
            c.aliases[n] = p.decl(n, row["file"]).name

    # ---------------------------------------------------------------------------------- card content
    def decl_card(name, w):
        d = drawn[name]
        url = p.decl_url(d)
        full = [ln for ln in p.files[d.file].code[d.line - 1:d.end] if ln.strip()] if name in main_names else None
        if full:                                      # a theorem of Main.lean is drawn whole, proof term and all
            formula = lean_lines(full, columns(w), 9)
        else:
            formula = lean_block("\n".join(d.sig), columns(w), 9)
        paras = [rich(x) for x in paragraphs(d.doc)] if d.doc else []
        say = abridge(paras[0], 640) if paras else None
        bullets = [abridge(x, 300) for x in paras[1:5]]
        if len(paras) > 5:
            bullets.append(f"… and {len(paras) - 5} more paragraphs in the docstring.")
        if not paras:
            bullets = ["The source gives this declaration no docstring."]
        foot = []
        if name in index_line:
            foot.append(f"**INDEX.md** “{rich(index_line[name])}”")
        foot.append("**Names** " + (grh.names(names_of[name]) if names_of[name] else "no other declaration drawn here"))
        foot.append("**Named by** " + (grh.names(named_by[name]) if named_by[name]
                                       else "no other declaration drawn here"))
        foot.append(f"**Lean** {linked(url, code(d.file + '.lean:' + str(d.line), 60))}")
        pill = ("Main.lean · " if name in main_names else "") + d.kind
        return dict(anchor=name, name=name, accent=grh.accent(d.file), pill=pill, formula=formula, say=say,
                    bullets=bullets, foot=foot, title_mono=True)

    pos, rowof = {}, {}
    rows = {}
    for k, (r, i, n) in PLACE.items():
        rows.setdefault(r, []).append((k, i, n))
        rowof[k] = r

    # ---------------------------------------------------------------------------------- band 1: what is claimed
    y = band(c, X0, c.y, "1 · What is claimed",
             "`Statements.lean` imports only Mathlib and defines four propositions; `Main.lean` proves five theorems, "
             "one stated with each of them and one with Mathlib's own `RiemannHypothesis`. These are the only "
             "definitions a reader has to trust: every other definition of the proof occurs inside it.")
    y += c.legend(X0, y, [("box", "amber", "Main.lean, Statements.lean, New/Main"),
                          ("box", "blue", "New/Reduction"), ("box", "brown", "New/Determinant"),
                          ("box", "grey", "the diagram's own cards"),
                          ("arrow", "muted", "A → B: the text of B names A (the arrow takes A's colour)")],
                  title="Legend") + 26
    stated_by = {}
    for t in stm:
        stated_by.setdefault(t["prop"], []).append(t["name"])
    prop_cards = []
    for name, pr in props.items():
        d = pr["decl"]
        url = p.decl_url(d)
        prop_cards.append(dict(
            name=name, accent="amber", pill="def · Prop", formula=lean_lines(pr["lines"], columns(span(1)), 9),
            say=None, title_mono=True, dash="6 4",
            bullets=["Stated by the theorem " + " and ".join(f"`{x}`" for x in stated_by.get(name, []))
                     + " of `Main.lean`." if stated_by.get(name) else "No theorem of `Main.lean` is stated with it."],
            foot=[f"**Lean** {linked(url, code('Statements.lean:' + str(d.line), 60))}"]))
    key_body = [
        "**Title and pill.** The title is the declaration's full name; the pill is its keyword. `Main.lean` marks "
        "the five theorems the Comparator configuration names. The colour is the folder of the file.",
        "**The Lean panel** is the declaration's signature as the source writes it, cut at the first `:=` outside "
        "brackets, wrapped and cut at nine lines. The theorems of `Main.lean` and the definitions of "
        "`Statements.lean` are drawn whole.",
        "**The line in italics** is the first paragraph of the declaration's docstring, and **the bullets** are the "
        "paragraphs after it. Both are abridged where marked with …. **INDEX.md** in the footer quotes that "
        "document's sentence on the declaration.",
        "**Names** lists the drawn declarations this one's source text names; **Named by** the drawn declarations "
        "whose text names it. **An arrow from A to B**: the text of B names A, and the compiled B refers to A. A "
        "declaration names many more than are drawn here.",
    ]
    rh_body = [
        "`riemannHypothesis` is stated with `RiemannHypothesis`, which is Mathlib's definition and not this "
        "repository's: it is not in the files this diagram reads, so it is not quoted here.",
        f"The proof pins Mathlib at `{main['mathlib'][:10]}` (`lakefile.toml`) and Lean at {main['lean']} "
        "(`lean-toolchain`).",
    ]
    hh = max([node(c, 0, 0, span(1), draw=False, **kw) for kw in prop_cards]
             + [c.card(0, 0, span(1), "How to read a card", key_body, draw=False, size=S)])
    for i, kw in enumerate(prop_cards):
        node(c, colx(i), y, span(1), h=hh, anchor=kw["name"], **kw)
    c.card(colx(4), y, span(1), "How to read a card", key_body, "grey", h=hh, size=S, tint=False)
    y += hh + 60

    # ---------------------------------------------------------------------------------- bands 2 to 4: the rows
    guide = paragraphs(p.guide_section(1))
    three = [x for x in guide if x.startswith("The three main theorems are")]
    if len(three) != 1:
        raise ValueError("R1: GUIDE.md, section 1, no longer has its paragraph “The three main theorems are …”")
    head = p.files["New/Reduction/MainInequality"]
    inputs = head.section("The inputs")
    if not inputs:
        raise ValueError("R1: the head of New/Reduction/MainInequality no longer has its section “The inputs”")
    cancels = head.section("What cancels, and where")
    shown = re.findall(r"^    (\S.*)$", head.head.split("## ")[0], re.M)
    lead = head.paragraphs()
    if not cancels or len(shown) != 1 or len(lead) < 2 or not lead[1].startswith("where the lower bound is Theorem C"):
        raise ValueError("R1: the head of New/Reduction/MainInequality no longer opens with a paragraph, one displayed "
                         "formula and “where the lower bound is Theorem C …”, or has lost “What cancels, and where”")
    three_card = dict(
        name="The main inequality and its inputs, as the proof's own documents put them", accent="grey",
        pill="quoted", formula=[], say=rich(three[0]),
        bullets=["**The main inequality.** " + rich(lead[0]) + " `" + shown[0].rstrip(",") + "`, " + rich(lead[1]),
                 "**The inputs.** " + " · ".join(rich(x) for x in paragraphs(inputs)),
                 "**What cancels, and where.** " + " · ".join(rich(x) for x in paragraphs(cancels))],
        foot=[f"In italics: {linked(p.doc_url('GUIDE.md'), '`GUIDE.md`')}, section 1 · the bullets: the head of "
              f"{linked(p.file_url(head.path), code(head.path + '.lean', 60))}, its opening with the formula it "
              "displays set in line, and its sections “The inputs” and “What cancels, and where”, their items "
              "joined by ·"])
    for r in sorted(rows):
        if r in BANDS:
            y += 20
            y = band(c, X0, y, BANDS[r], BAND_SUB[r])
        items = [(k, i, n, decl_card(k, span(n))) for k, i, n in rows[r]]
        hh = max(node(c, 0, 0, span(n), draw=False, **kw) for _, _, n, kw in items)
        if r == 0:
            hh = max(hh, node(c, 0, 0, span(3), draw=False, **three_card))
            node(c, colx(0), y, span(3), h=hh, **three_card)
            pos["_three"], rowof["_three"] = (colx(0), y, span(3), hh), r
        if r == 6:
            hh = max(hh, c.card(0, 0, span(1), "Mathlib's `RiemannHypothesis`", rh_body, draw=False, size=S))
            c.card(colx(0), y, span(1), "Mathlib's `RiemannHypothesis`", rh_body, "grey", h=hh, size=S, tint=False)
            pos["_rh"], rowof["_rh"] = (colx(0), y, span(1), hh), r
        for k, i, n, kw in items:
            node(c, colx(i), y, span(n), h=hh, **kw)
            pos[k] = (colx(i), y, span(n), hh)
        y += hh + VG
    y -= VG

    draw_arrows(c, pos, rowof, edges, lambda a: grh.accent(drawn[a].file), VG, G, X0, X1, 5, colx)

    # ---------------------------------------------------------------------------------- band 5: reference
    y += 60
    y = band(c, X0, y, "5 · Reference: the five theorems, and what has been checked")
    tw = [360, 340, 400, 620]
    c.text(X0, y + 15, "The theorems of Main.lean", 15, "muted", bold=True)
    trows = []
    for t in stm:
        first = rich(paragraphs(t["doc"])[0]) if t["doc"] else "no docstring"
        trows.append([f"`{t['name']}`", f"`{t['prop']}`", f"`{t['proof']}`", abridge(first, 200)])
    ht = c.table(X0, y + 30, [("Theorem", tw[0]), ("Stated as", tw[1]), ("Proof term", tw[2]),
                              ("Docstring, first paragraph", tw[3])], trows, size=S)
    lw = sum(tw)
    index_said = p.index_counts
    lib_files = [q for q in p.files if q.startswith("Lib/")]
    new_files = [q for q in p.files if not q.startswith("Lib/")]
    counted = (len(lib_files), p.code_lines(lib_files), len(new_files), p.code_lines(new_files))
    if counted != index_said:
        raise ValueError(f"R1: INDEX.md says Lib has {index_said[0]} files and {index_said[1]} lines of code and the "
                         f"rest {index_said[2]} and {index_said[3]}; the tree has {counted}")
    c.card(X0, y + 30 + ht + 24, lw, "What this diagram read for itself, from the text of the source", [
        f"**The files.** `{grh.EDITION}/src` holds {n_files:,} Lean files with {n_code:,} lines of code, comments and "
        f"blank lines left out, and {n_decls:,} declarations found by their keyword. `CONTENTS.md` gives a count "
        "of code lines for every file but `Main` and `Statements`; the count made here agrees with it for all "
        f"{len(p.contents)} files, and with `INDEX.md`'s totals ({index_said[0]} files and {index_said[1]:,} "
        f"lines in `Lib`, {index_said[2]} and {index_said[3]:,} in the rest).",
        f"**The claims.** `Main.lean` has five theorems and one import; `comparator.json` names the same five in "
        "the same order and permits the axioms " + ", ".join(f"`{a}`" for a in main["axioms"]) + "; "
        "`Challenge.lean` states the same five names with the same propositions; `Statements.lean` imports "
        "`Mathlib` and nothing else.",
        f"**The words.** {n_sorry} lines of code hold the word `sorry` and {n_axiom} begin with `axiom`. This is "
        "a search of the text, comments left out. It is not a check by Lean: only `#print axioms` after a build "
        "says what a theorem depends on. Diagram F9 draws what a build of the proof at this commit showed.",
        "**The arrows** are the diagram's reading of which declaration's text names which. They are compared with "
        "the references Lean records in the compiled files, read once from a build into `lean-refs.json`: the "
        f"two give the same {len(EXPECTED)} arrows among the {len(PLACE)} declarations.",
    ], "grey", size=S, tint=False)
    rx = X0 + lw + 70
    rw = X1 - rx
    checks = paragraphs(p.readme_section("Checks"))
    root = (grh.CHECKOUT / "README.md").read_text(encoding="utf-8")
    status = re.search(r"^## Status\s*\n(.*?)(?=^## |\Z)", root, re.M | re.S)
    if len(checks) != 2 or not status:
        raise ValueError("R1: README.md's section “Checks” is no longer two paragraphs, or the repository's README "
                         "has no section “Status”")
    c.text(rx, y + 15, "What the repository says has been checked, quoted", 15, "muted", bold=True)
    ry = y + 30
    ry += node(c, rx, ry, rw, name="The build, the axioms and the independent checkers", accent="teal", pill="quoted",
               formula=[], say=rich(checks[0]),
               foot=[f"{linked(p.doc_url('README.md'), code(grh.EDITION + '/README.md'))}, section “Checks”, first "
                     "paragraph"]) + 20
    ry += node(c, rx, ry, rw, name="The challenge file and Comparator", accent="teal", pill="quoted", formula=[],
               say=rich(checks[1]),
               foot=[f"{linked(p.doc_url('README.md'), code(grh.EDITION + '/README.md'))}, section “Checks”, second "
                     "paragraph"]) + 20
    ry += node(c, rx, ry, rw, name="Status", accent="amber", pill="quoted", formula=[],
               say=rich(status.group(1)),
               foot=[f"{linked(grh.REPO_URL + '/blob/' + p.full + '/README.md', '`README.md`')} of the repository, "
                     "section “Status”"]) + 20
    c.card(rx, ry, rw, "Read: this diagram", [
        "The checks quoted above are the repository's account of the formal proof. This diagram repeated none of "
        "them: it built no Lean and ran no checker. It says what the files state, and where.",
        "Whether a docstring says what its declaration says, and whether an arrow is a use Lean would record, no "
        "check here covers.",
    ], "red", size=S)
    return c
