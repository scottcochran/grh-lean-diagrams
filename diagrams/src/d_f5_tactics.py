"""F5 — How the proof is written: the tactic steps of the Lean source, by family and by word.

Reads src/lean-tactics.json (grh.read_tactics), written by tools/tactics.py from the text of every `.lean` file of
both editions at GRH_COMMIT with the proof-posters plugin's count-tactics.py: the words that open tactic steps,
sorted into the families of tools/tactic-families.toml. Nothing was elaborated, so a count is of words as written.
Laid out as the families of the readable edition, each family's words, the words used most, the steps that close
a goal without a checked proof or ask the editor for one, the compact edition beside the readable one, and what
no family holds. The build fails if the totals (TOTALS), the steps by family (COUNTS), the words used most (TOP)
or those findings (FINDINGS) differ from what is recorded here, for either edition."""
import grh
from cards import band
from grh import linked
from lib import Canvas
from tactics import FAMILY_ACCENT, bars, fmt, mix, pct, source, stacked, swatches

ID, SLUG = "F5", "tactics"

W = 3400
G = 64
S = 13.5
R, C = grh.EDITION, grh.COMPACT
# Each edition's totals, as recorded when this poster was written.
TOTALS = {
    "grh": {"files": 805, "declarations": 23844, "declarations_with_by": 16882, "tactic_declarations": 16882,
            "steps": 152624, "classified": 152146, "unclassified": 478, "unclassified_words": 265,
            "sorry_tokens": 5},
    "grh-compact": {"files": 796, "declarations": 10948, "declarations_with_by": 7017, "tactic_declarations": 7017,
                    "steps": 52600, "classified": 50628, "unclassified": 1972, "unclassified_words": 1281,
                    "sorry_tokens": 5},
}
# The steps of each family in each edition, the largest first.
COUNTS = {
    "grh": {"structure": 85962, "simp": 31566, "rewriting": 16986, "order": 5733, "search": 2841, "logic": 2790,
            "algebra": 2470, "analysis": 2056, "combinators": 1269, "casts": 468, "trust": 5, "left-in": 0},
    "grh-compact": {"simp": 17886, "structure": 14737, "search": 4551, "combinators": 3953, "order": 2999,
                    "rewriting": 2378, "logic": 2088, "analysis": 1053, "algebra": 724, "casts": 254, "trust": 5,
                    "left-in": 0},
}
# The twelve words with the most steps in each edition, in order.
TOP = {
    "grh": ["have", "simp", "rw", "obtain", "exact", "simpa", "refine", "let", "calc", "grind", "fun_prop", "grw"],
    "grh-compact": ["simp", "simpa", "have", "<;>", "grind", "simp_all", "let", "obtain", "grw", "aesop", "rw",
                    "choose"],
}
# Every step of the families trust and left-in, in each edition: (file, declaration, word).
FINDINGS = {
    "grh": [
        ("Challenge.lean", "riemannHypothesis", "sorry"),
        ("Challenge.lean", "riemannZeta_eq_zero_re", "sorry"),
        ("Challenge.lean", "LFunction_ne_zero_of_half_lt_re", "sorry"),
        ("Challenge.lean", "LFunction_eq_zero_re", "sorry"),
        ("Challenge.lean", "LFunction_eq_zero_re_of_isPrimitive", "sorry"),
    ],
    "grh-compact": [
        ("Challenge.lean", "riemannHypothesis", "sorry"),
        ("Challenge.lean", "riemannZeta_eq_zero_re", "sorry"),
        ("Challenge.lean", "LFunction_ne_zero_of_half_lt_re", "sorry"),
        ("Challenge.lean", "LFunction_eq_zero_re", "sorry"),
        ("Challenge.lean", "LFunction_eq_zero_re_of_isPrimitive", "sorry"),
    ],
}
TOP_N = 30
CMP_N = 16


def build():
    p = grh.load()
    tc = grh.read_tactics()
    ed = tc["editions"]
    got = {
        "TOTALS": {e: v["totals"] for e, v in ed.items()},
        "COUNTS": {e: {k: f["steps"] for k, f in v["families"].items()} for e, v in ed.items()},
        "TOP": {}, "FINDINGS": {e: [(x["file"], x["declaration"], x["word"]) for x in v["findings"]]
                               for e, v in ed.items()},
    }
    words = {}
    for e, v in ed.items():
        words[e] = sorted(((w, f, x) for f, fe in v["families"].items() for w, x in fe["words"].items()),
                          key=lambda t: (-t[2]["steps"], t[0]))
        got["TOP"][e] = [w for w, _, _ in words[e][:12]]
    for name, want in (("TOTALS", TOTALS), ("COUNTS", COUNTS), ("TOP", TOP), ("FINDINGS", FINDINGS)):
        if got[name] != want or any(list(got[name][e]) != list(want[e]) for e in want):
            raise ValueError(f"F5: {name} is {got[name]}, written for {want}: re-read lean-tactics.json and the "
                             "poster's sentences")
    r, k = ed[R], ed[C]
    t, fams = r["totals"], r["families"]
    if sorted(set(FAMILY_ACCENT) - {"unclassified"}) != sorted(fams):
        raise ValueError(f"F5: the families are {sorted(fams)}, the poster colours {sorted(FAMILY_ACCENT)}")
    # band 5 says where every `sorry` is, and that the files under `src` hold none
    for e, v in ed.items():
        trust_files = sorted({x["file"] for x in v["findings"] if x["family"] == "trust"})
        if trust_files != ["Challenge.lean"] or v["totals"]["sorry_tokens"] != len(v["findings"]) \
                or any(x["word"] != "sorry" for x in v["findings"]):
            raise ValueError(f"F5: band 5 says every trust step of {e}/ is a `sorry` in Challenge.lean and the "
                             f"token occurs nowhere else; the files are {trust_files} and the token occurs "
                             f"{v['totals']['sorry_tokens']} times")
    if p.count_code(r"\bsorry\b") or ed[R]["areas"]["Challenge"]["steps"] != len(r["findings"]):
        raise ValueError("F5: band 5 says no file under `src` holds the word `sorry`; the reader finds one")
    steps, ntac = t["steps"], t["tactic_declarations"]
    added = {f: [w for w in e["added"]] for f, e in fams.items()}
    n_added = sum(len(x) for x in added.values())

    c = Canvas(ID, "How the proof is written: the tactic steps of the Lean source, by family and by word",
               "A Lean proof is written as tactics and checked as a term. The term is what the kernel sees; the "
               "tactics are only in the source. This diagram reads them there. The "
               f"{fmt(t['files'])} `.lean` files of the readable edition hold {fmt(t['declarations'])} "
               f"declarations, {fmt(t['declarations_with_by'])} of them with a tactic block, and {fmt(steps)} "
               "tactic steps. A **step** is the word that opens it, as written: `simp`, `rw`, `exact`. Each word "
               f"is sorted into one of {len(fams)} **families**, which are this diagram's grouping and not Lean's. "
               "**Nothing was elaborated and no Lean was built**: a count is of words in the text, by a lexical "
               "rule, and says how the proof is written, not what a tactic did or how hard a step is. Bands 2 to "
               "5 and 7 are of the readable edition, which the other diagrams draw; band 6 sets the compact "
               "edition beside it.",
               W, f"`diagrams/src/lean-tactics.json`, counted from every `.lean` file of `{grh.REPO}` at "
               f"{p.commit}, both editions, by rule {tc['rule']} of `count-tactics.py` in the `proof-posters` "
               "plugin (version 0.5.0), and sorted by `tools/tactic-families.toml` (sha256 "
               f"{tc['families_sha256'][:12]}…), the plugin's families with {n_added} words added here; "
               f"`{R}/comparator.json` for the axioms it permits. Every count is the diagram's own, and so is "
               "every family.",
               state=f"State drawn: {grh.REPO} at {p.commit}, editions {R}/ and {C}/")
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
        "**A step** is counted where the text starts one: after `by`, on a new line at the column of its block, "
        "after `;`, `<;>` or a bullet, and after a combinator such as `try`. A line indented further continues "
        "the step above. So `nlinarith [h1, h2]` is one step whatever it searches, and `simp` is one step "
        "whether it closes one goal or forty.",
        "**Not counted**: a proof written as a term, with no `by`; a tactic run inside another (the `simp` that "
        "`field_simp` calls); what a macro expands to. **Miscounted**: a structure field written with arguments "
        "after a tactic block is read as a step, and lands in band 7. `count-tactics.py` states the rule and "
        "each such case.",
        "**A family** groups words by the kind of move: `ring` and `field_simp` normalise an identity, "
        "`linarith` and `positivity` prove an inequality. The sentence under each family in band 3 is the "
        f"grouping's own. The grouping is the plugin's, with {n_added} words added here that this proof writes "
        "and the plugin's file lacks; band 3 names them. Where a tactic comes from (Lean, Mathlib or this "
        "proof) is not shown: the count does not read it.",
    ]
    nums = [
        f"**{fmt(t['declarations'])} declarations** in {fmt(t['files'])} files, the {len(p.files)} under `src` "
        f"with `Challenge.lean` and `scripts/PrintAxioms.lean`; **{fmt(t['declarations_with_by'])}** "
        f"({pct(t['declarations_with_by'], t['declarations'])}) have a tactic block. The others are "
        "definitions, structures, and proofs written as terms.",
        f"**{fmt(steps)} steps**, {fmt(t['classified'])} in a family ({pct(t['classified'], steps)}); "
        f"{fmt(t['unclassified'])} under {fmt(t['unclassified_words'])} words that no family holds.",
        f"**{fmt(steps // ntac)} steps** to a declaration with a tactic block, on average, rounded down. "
        "Diagram F6 gives the spread, and where in the tree the steps are.",
        "**Checked by eye** against the count when this diagram was written: `New.grh` (28 steps), "
        "`New.Data.indexLe_normalizedPoincare` (2) and `New.Data.enough_forms` (none: its proof is a term).",
    ]
    named = {x["declaration"]: x for x in r["named"]}
    eye = {"New.grh": 28, "New.Data.indexLe_normalizedPoincare": 2, "New.Data.enough_forms": 0}
    if {n: named[n].get("steps") for n in eye} != eye:
        raise ValueError(f"F5: the three declarations counted by eye now have "
                         f"{ {n: named[n].get('steps') for n in eye} } steps, the card says {eye}: count again")
    hk = max(c.card(0, 0, span(3), "How to read the diagram", key, draw=False, size=S),
             c.card(0, 0, span(2), "The source in numbers", nums, draw=False, size=S))
    c.card(colx(0), y, span(3), "How to read the diagram", key, "grey", h=hk, size=S, tint=False)
    c.card(colx(3), y, span(2), "The source in numbers", nums, "teal", h=hk, size=S, tint=False)
    y += hk + 50

    # ---------------------------------------------------------------------------------- the families
    top3 = list(fams)[:3]
    y = band(c, X0, y, f"2 · The {len(fams)} families",
             "Each family's steps, to scale, with its share of all steps and the share of the declarations with a "
             f"tactic block that hold at least one of its steps. The first three, {top3[0]}, {top3[1]} and "
             f"{top3[2]}, hold {pct(sum(fams[f]['steps'] for f in top3), steps)} of the steps.")
    y += bars(c, X0, y, WW, [(f, e["steps"], FAMILY_ACCENT[f],
                              f"{fmt(e['steps'])} steps · {pct(e['steps'], steps)} · in "
                              f"{pct(e['declarations'], ntac)} of declarations") for f, e in fams.items()],
              labelw=200, rowh=34, textw=430) + 50

    # ---------------------------------------------------------------------------------- each family's words
    y = band(c, X0, y, "3 · Each family's words",
             "Every word of the family that the readable edition uses, with its steps, and the family's words it "
             "never uses. The first sentence of each card is the grouping's description of the family; the last "
             "names the words added to the family in this repository.")
    order = list(fams)
    for i0 in range(0, len(order), 4):
        row = order[i0:i0 + 4]
        cw = (WW - 3 * G) / 4
        bodies = []
        for f in row:
            e = fams[f]
            body = [f"**The grouping says** it {e['say']}."]
            if e["words"]:
                body.append(" · ".join(f"`{w}` {fmt(v['steps'])}" for w, v in e["words"].items()))
            body.append(("**Never used:** " + ", ".join(f"`{w}`" for w in e["never"])) if e["never"]
                        else "**Every word of the family is used.**")
            body.append(("**Added here:** " + ", ".join(f"`{w}`" for w in added[f])) if added[f]
                        else "**No word added here.**")
            bodies.append(body)
        h = max(c.card(0, 0, cw, f, b, draw=False, size=S) for f, b in zip(row, bodies))
        for i, (f, b) in enumerate(zip(row, bodies)):
            acc = FAMILY_ACCENT[f] if FAMILY_ACCENT[f] != "faint" else "grey"
            c.card(X0 + i * (cw + G), y, cw, f"{f} · {fmt(fams[f]['steps'])} steps", b, acc, h=h, size=S, tint=False)
        y += h + 28
    y += 22

    # ---------------------------------------------------------------------------------- the words used most
    wr = words[R]
    y = band(c, X0, y, f"4 · The {TOP_N} words used most",
             f"They hold {pct(sum(v['steps'] for _, _, v in wr[:TOP_N]), steps)} of all steps. The bar is the "
             "word's steps, in its family's colour, both columns to the scale of the first word; the last figure "
             "is the share of declarations with a tactic block that use the word at least once.")
    half = TOP_N // 2
    hw = (WW - G) / 2
    for i in range(2):
        part = wr[i * half:(i + 1) * half]
        bars(c, X0 + i * (hw + G), y, hw,
             [(w, v["steps"], FAMILY_ACCENT[f],
               f"{fmt(v['steps'])} · {pct(v['steps'], steps)} · {f} · in {pct(v['declarations'], ntac)}")
              for w, f, v in part], labelw=170, mono=True, top=wr[0][2]["steps"], textw=380)
    y += half * 30 + 50

    # ---------------------------------------------------------------------------------- trust and left-in
    y = band(c, X0, y, "5 · Steps that close a goal unchecked, and searches left in",
             "Two families are findings and not styles. **trust**: `sorry`, `admit` and `native_decide` close a "
             "goal without a proof the kernel checks. **left-in**: `exact?`, `simp?` and the like ask the editor "
             "for a proof, and are normally replaced by its answer.")
    trust = [x for x in r["findings"] if x["family"] == "trust"]
    left = [x for x in r["findings"] if x["family"] == "left-in"]
    lw = WW * 0.5
    frows = [{"cells": [x["word"], linked(source(p, R, x["file"], x["line"]), f"`{x['declaration']}`"),
                        f"{R}/{x['file']}", str(x["line"])], "accent": "amber"} for x in trust + left]
    fh = c.table(X0, y, [("Word", 110, {"mono": True}), ("Declaration", lw - 110 - 330 - 90),
                         ("File", 330, {"mono": True}), ("Line", 90)], frows, size=S)
    rx = X0 + lw + G
    said = [
        f"**{len(trust)} trust steps, all `sorry`, in one file**, `{R}/Challenge.lean`. Each of these "
        f"declarations restates a theorem of `Main.lean` with `sorry` for its proof: the file poses the "
        "challenge the proof answers, nothing imports it, and diagram R1 quotes what the proof's README says "
        f"of it. No other declaration of the {fmt(t['declarations'])} holds one: the token `sorry` occurs "
        f"{t['sorry_tokens']} times in the edition's `.lean` files, the same steps, and not once under `src`.",
        ("**No left-in step.** Never used: " + ", ".join(f"`{w}`" for w in fams["left-in"]["never"]) + ".")
        if not left else f"**{len(left)} left-in steps**, listed on the left.",
        f"**The compact edition is the same here**: {len(k['findings'])} steps of these two families, all "
        f"`sorry`, in its `Challenge.lean`, which has the same bytes (diagram F4).",
        "**The check that counts** is not this one. A word in the text is a hint; the axioms a theorem's term "
        "rests on are the fact, and Lean reports them only after a build. `comparator.json` permits "
        + ", ".join(f"`{a}`" for a in p.main["axioms"]) + ", and the proof's README says the five theorems "
        "depend on those alone. No Lean was built here, so this diagram confirms neither; it found no word in "
        "the source that says otherwise.",
    ]
    sh = c.card(rx, y, X1 - rx, "What was found", said, "amber", size=S, tint=False)
    y += max(fh, sh) + 50

    # ---------------------------------------------------------------------------------- the two editions
    kt, kf = k["totals"], k["families"]
    ks = kt["steps"]
    lead_r, lead_k = next(iter(fams)), next(iter(kf))
    y = band(c, X0, y, "6 · The compact edition, beside the readable one",
             f"The same count of `{C}/`, whose README says its proofs “are written to be short, not to be easy "
             "to read”. Top: each edition's steps by family, as one bar cut by family, so that two bars compare "
             f"shares and not amounts. Below: the {CMP_N} words used most in each, each column to the scale of "
             "its own first word, with the word's share of the edition's steps.")
    if "The proofs are written to be short, not to be easy to read." not in " ".join(
            grh.load_compact().readme.split()):
        raise ValueError(f"F5: {C}/README.md no longer has the sentence band 6 quotes")
    y += swatches(c, X0, y) + 14
    y += stacked(c, X0, y, WW, [(f"{e}/", mix({"families": {f: x["steps"] for f, x in ed[e]["families"].items()},
                                                 "unclassified": ed[e]["totals"]["unclassified"]}),
                                 f"{fmt(ed[e]['totals']['steps'])} steps") for e in (R, C)],
                 labelw=200, mono=True) + 26
    ecols = [("Edition", 190, {"mono": True}), ("Files", 90), ("Declarations", 130), ("With a tactic block", 190),
             ("Steps", 110), ("Steps per declaration with a block", 170), ("No family holds", 150)]
    fw = (WW - sum(x[1] for x in ecols)) / len(fams)
    ecols += [(f, fw) for f in fams]

    def erow(e):
        v, tt = ed[e], ed[e]["totals"]
        return [f"{e}/", fmt(tt["files"]), fmt(tt["declarations"]),
                f"{fmt(tt['declarations_with_by'])} ({pct(tt['declarations_with_by'], tt['declarations'])})",
                fmt(tt["steps"]), f"{tt['steps'] / tt['tactic_declarations']:.1f}",
                f"{fmt(tt['unclassified'])} ({pct(tt['unclassified'], tt['steps'])})"] + \
               [pct(v["families"][f]["steps"], tt["steps"]) for f in fams]

    y += c.table(X0, y, ecols, [erow(R), erow(C)], size=S) + 30
    cw3 = (WW - 2 * G) / 3
    for i, e in enumerate((R, C)):
        tot = ed[e]["totals"]["steps"]
        c.text(X0 + i * (cw3 + G), y + 15, f"`{e}/`: the {CMP_N} words used most", 15, "muted", bold=True)
        bars(c, X0 + i * (cw3 + G), y + 28, cw3,
             [(w, v["steps"], FAMILY_ACCENT[f], f"{fmt(v['steps'])} · {pct(v['steps'], tot)} · {f}")
              for w, f, v in words[e][:CMP_N]], labelw=130, mono=True, textw=270)
    share = {e: {w: v["steps"] / ed[e]["totals"]["steps"] for w, _, v in words[e]} for e in (R, C)}
    allw = sorted(set(share[R]) | set(share[C]))
    more_k = sorted(allw, key=lambda w: (-(share[C].get(w, 0) - share[R].get(w, 0)), w))[:6]
    more_r = sorted(allw, key=lambda w: (-(share[R].get(w, 0) - share[C].get(w, 0)), w))[:6]

    def both(w):
        return (f"`{w}` {pct(round(share[R].get(w, 0) * 10**6), 10**6)} and "
                f"{pct(round(share[C].get(w, 0) * 10**6), 10**6)}")

    letters = sum(1 for x in k["unclassified"][:8] if len(x["word"]) == 1)
    if lead_r == lead_k or kt["unclassified"] * steps <= t["unclassified"] * ks or letters < 5:
        raise ValueError("F5: band 6 says the editions' largest families differ and that the compact edition has "
                         f"the larger share of unclassified steps; the largest are {lead_r} and {lead_k}")
    reading = [
        f"**The largest family differs.** In the readable edition it is {lead_r}, "
        f"{pct(fams[lead_r]['steps'], steps)} of the steps; in the compact edition it is {lead_k}, "
        f"{pct(kf[lead_k]['steps'], ks)}, and {lead_r} holds "
        f"{pct(kf[lead_r]['steps'], ks)} there.",
        f"**{fmt(ks)} steps against {fmt(steps)}**: the compact edition has {pct(ks, steps)} of the readable "
        f"edition's steps, in {pct(kt['tactic_declarations'], ntac)} of its count of declarations with a tactic "
        f"block, {ks / kt['tactic_declarations']:.1f} steps to each against {steps / ntac:.1f}.",
        "**Words with a larger share in the compact edition** (readable share, then compact): "
        + "; ".join(both(w) for w in more_k) + ".",
        "**Words with a larger share in the readable edition:** " + "; ".join(both(w) for w in more_r) + ".",
        f"**The rule misreads the compact edition more.** {pct(kt['unclassified'], ks)} of its steps are under "
        f"words no family holds, against {pct(t['unclassified'], steps)}: {fmt(kt['unclassified_words'])} words, "
        "of which those with the most steps are " + ", ".join(f"`{x['word']}`" for x in k["unclassified"][:8])
        + f". {letters} of these {len(k['unclassified'][:8])} are single letters, names in the proof and not "
        "tactics: words the rule took for steps. The compact edition's counts are that much less exact.",
        "**What this compares** is how two texts are written. It does not compare what they prove, and a "
        "search such as `grind` or `aesop` in one edition where the other spells the steps out is one step "
        "either way.",
    ]
    c.card(X0 + 2 * (cw3 + G), y, cw3, "Reading the two", reading, "grey", size=S, tint=False,
           h=28 + CMP_N * 30)
    y += 28 + max(CMP_N * 30, c.card(0, 0, cw3, "Reading the two", reading, draw=False, size=S)) + 50

    # ---------------------------------------------------------------------------------- unclassified, attributes
    rest = r["unclassified_rest"]
    y = band(c, X0, y, "7 · What no family holds, and the attributes",
             f"Left: the {len(r['unclassified'])} words with the most steps that no family holds, of "
             f"{fmt(t['unclassified_words'])} in the readable edition. They are of two kinds, not told apart "
             "here: tactics the grouping lacks, and words the rule misreads as steps, such as the fields "
             "`map_mul'` and `map_smul'` of a structure. Right: the attributes written most, counted where the "
             "text writes `@[…]` or `attribute […]`.")
    uw = WW * 0.62
    un = r["unclassified"]
    third = (len(un) + 2) // 3
    tw = (uw - 2 * 24) / 3
    uh = 0
    for i in range(3):
        part = un[i * third:(i + 1) * third]
        rows = [[x["word"], fmt(x["steps"]), fmt(x["declarations"])] for x in part]
        if i == 2:
            rows.append([f"… {fmt(rest['words'])} more", fmt(rest["steps"]), ""])
        uh = max(uh, c.table(X0 + i * (tw + 24), y, [("Word", tw - 130 - 150, {"mono": True}), ("Steps", 130),
                                                     ("Declarations", 150)], rows, size=S))
    ax = X0 + uw + G
    aw = X1 - ax
    arows = [[x["attribute"], fmt(x["uses"])] for x in r["attributes"]]
    ah = c.table(ax, y, [("Attribute", aw - 200, {"mono": True}), ("Times written", 200)], arows, size=S)
    y += max(uh, ah) + 50
    return c
