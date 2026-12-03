"""T2 — The longest chain of declarations: 109 declarations, each referring to the one before it, from a
declaration that refers to no other declaration of the proof up to `riemannHypothesis`.

T1 follows the `import` lines of files. This trace follows what Lean records: a declaration is on the chain after
another when its compiled type or value refers to it, directly or through constants Lean made beside the source's
declarations. The chain is read from lean-refs.json, which tools/lean-refs.py writes from a build of the proof at the
pin; no Lean is built to draw it. The cards are read from the source text, as on R1. The chain must be exactly PATH."""
import collections

import grh
from cards import arrows as draw_arrows
from cards import band, columns, lean_block, node
from grh import abridge, code, linked, paragraphs, rich
from lib import Canvas

ID, SLUG = "T2", "trace-declarations"

W = 3400
G = 64
VG = 84
S = 13
NCOLS = 4

# The chain, from the declaration that refers to no other to `riemannHypothesis`: the compiled form of each refers
# to the one before it, and lean-refs.json gives no longer chain from `riemannHypothesis`. The build fails if the
# file gives another.
PATH = [
    "New.FinPlace", "New.LocField", "New.continuous_v", "New.isOpen_v_lt", "New.exists_int_approx",
    "New.algebraMap_ResField_surjective", "New.card_ResField", "New.instFiniteResField", "New.compactSpace_LocInt",
    "New.isCompact_Ô", "New.exists_natCast_smul_mem_of_isCompact", "New.mem_nhds_zero_finAdele_iff",
    "New.denseRange_algebraMap_Ô", "New.denseRange_algebraMap_finAdele", "New.exists_sub_mem_Ô",
    "New.mk_algebraMap_surjective", "New.ψf", "New.ψf_eq_one_of_mem", "New.continuous_ψf",
    "New.forall_ψf_mul_eq_one_iff", "New.stdLattice.forall_selfDualAddChar_mul_eq_one_iff",
    "New.stdLattice.selfDualAddChar_eq_one_of_mem", "New.stdLattice.selfDualAddChar_congr",
    "New.stdLattice.finHeisenberg", "New.stdLattice.semichar_add", "New.stdLattice.finVac_add",
    "New.stdLattice.semichar_mul_self", "New.stdLattice.isVacuum_finVac", "New.adelicSum", "New.vacuumMeasure",
    "New.isVacuum_vacuumFn", "New.Space.IsRatInvariant", "New.Space.IsRatInvariant.isContPeriodic",
    "New.Space.IsRatInvariant.quotMean_eq_mul_modelInner", "New.Space.IsRatInvariant.hasSum_modelInner",
    "New.Space.exists_isThetaFunctional", "New.lineTheta", "New.exists_isThetaFunctional_signedSpace",
    "New.Space.rawTheta", "New.Space.isThetaFunctional_rawTheta", "New.Space.rho_apply",
    "New.Space.Splitting.isContPeriodic_along_k", "New.Space.Splitting.exists_zeroTerm",
    "New.Space.Splitting.zeroTerm", "New.Space.Splitting.zeroTerm_apply", "New.Space.Splitting.zeroTerm_rho_iAdelic",
    "New.Space.Splitting.isMixedLaw_slice", "New.Space.Splitting.exists_tsum_slice_le",
    "New.Space.Splitting.tsum_enorm_slice_le", "New.Space.Splitting.summable_norm_slice",
    "New.Space.Splitting.hasSum_theta_slice", "New.Space.Splitting.zeroTerm_ne_zero",
    "New.Space.Splitting.IsAdapted.slice_omega_vacElem", "New.Space.Splitting.exists_zeroTerm_omega_eq_smul",
    "New.Space.Splitting.zeroTerm_omega_levi", "New.Space.Splitting.zeroTerm_omega",
    "New.Space.theta_omega_ratEmbed_of_mul_k", "New.Space.theta_omega_ratEmbed_of_splitting",
    "New.Space.theta_omega_ratEmbed", "New.Space.omega_ratEmbed_apply", "New.pairWeil_of_mem_Gamma",
    "New.pairThetaKer", "New.exists_norm_pairWeil_mul_real_le", "New.exists_mem_norm_pairWeil_le_mul_height_pow",
    "New.Space.Splitting.exists_tsum_thetaTerm_le", "New.Space.Splitting.exists_tsum_thetaTerm_schrodingerOp_le",
    "New.Space.Splitting.hasIntegrableTerms_integrated_schrodingerOp",
    "New.Exchange.hasIntegrableTerms_localDatum_of_eq_stdDatum",
    "New.Exchange.centreCoeff_thetaIntegral_localDatum_eq_zero", "New.Exchange.thetaTerm_eq_and_centreCoeff_eq_zero",
    "New.Exchange.hasIntegrableTerms_and_centreCoeff_thetaLarge_eq_zero",
    "New.Exchange.exists_centreCoeff_eq_mul_of_isPeriodIdentity",
    "New.Exchange.exists_thetaLarge_eq_smul_of_isPeriodIdentity", "New.Exchange.rowColExchangeIdentity_of_periods",
    "New.Exchange.exists_rowColExchangeIdentity_sum", "New.Exchange.exists_rowColExchangeIdentity_of_even_rank",
    "New.Exchange.exchange_of_matches", "New.Exchange.exists_quotMeasure_mul_eq_mul_integral_pairTheta",
    "New.Exchange.exists_equalRankThetaRatio_sq_eq", "New.Exchange.exists_equalRankThetaRatio_const_ne_zero",
    "New.Exchange.exists_equalRankThetaRatio_eq_const", "New.Exchange.exchange_theorem",
    "New.Exchange.exchange_identity", "New.Rows.exists_stdClassSum_eq_mul_integral_modKernel",
    "New.Rows.exists_mul_stdClassSum_eq_integral_modKernel",
    "New.Rows.exists_mul_stdClassSum_modKernelStdSpace_eq_one", "New.Rows.exists_mul_stdClassSum_eq_carrierForm",
    "New.Rows.carrierForm_mem_rapidOfLevel_and_isAdelicHol", "New.Data.integral_carrierForm_mul_eq_card_mul_choiceFn",
    "New.Data.exists_mul_thirdExchangeLeftSide_eq_choiceFn", "New.Rows.exists_mul_firstFactorPairing_eq",
    "New.Rows.twistFactor", "New.Rows.twistFactor_mul_firstFactorPairing",
    "New.Rows.twistFactor_mul_inner_adjoint_glue", "New.Rows.inner_periodLift", "New.Rows.periodLift_injective",
    "New.Rows.twistFactor_ne_zero", "New.Data.adjoint_glue_goodLift", "New.Data.inner_goodLift_comparisonOp",
    "New.Data.isComparisonOperator_comparisonOp", "New.Data.heightLe_liftDeterminant_ratio",
    "New.Data.exists_hasSmallRatios_heightLe_liftDeterminant_div", "New.Data.integral_forms_long",
    "New.star_inequality", "New.Data.primeRemainder_le", "New.eventually_primeRemainder_natCast_le",
    "New.eventually_primeRemainder_le_rpow", "New.grh", "riemannHypothesis",
]


def build():
    p = grh.load()
    t = grh.read_refs()
    at = {(d.name, d.file, d.line): d for f in p.files.values() for d in f.decls}
    chain = [at[e["declaration"], e["file"], e["line"]] for e in reversed(t["chain"])]
    path = [d.name for d in chain]
    if path != PATH:
        i = next((i for i, (a, b) in enumerate(zip(path, PATH)) if a != b), min(len(path), len(PATH)))
        raise ValueError(f"T2: the chain of src/lean-refs.json has {len(path)} declarations and differs from PATH at "
                         f"step {i + 1}: the file gives {path[i:i + 2]}, PATH has {PATH[i:i + 2]}")
    if len(set(path)) != len(path) or path[-1] != "riemannHypothesis":
        raise ValueError("T2: the chain names a declaration twice, or does not end at riemannHypothesis")
    graph = t["graph"]
    for a, b in zip(path, path[1:]):
        if a in graph and b in graph and a not in graph[b]:
            raise ValueError(f"T2: src/lean-refs.json's graph does not have {b} referring to {a}, its chain does")
    n = len(chain)
    named = sum(1 for a, b in zip(chain, chain[1:]) if p.names(a, b))
    by_folder = collections.Counter(p.folder(d.file) for d in chain)
    files = list(dict.fromkeys(d.file for d in chain))
    kinds = collections.Counter(d.kind for d in chain)
    first = chain[0]

    c = Canvas(ID, f"The longest chain of declarations: {n} declarations from `{first.written}` to "
               "`riemannHypothesis`",
               f"T1 follows the `import` lines, file by file. This diagram follows the declarations themselves: "
               f"each of the {n} cards is one declaration, and the compiled form of each refers to the one before "
               "it. **Read it as text**, left to right and down: it starts at a declaration that refers to no other "
               f"declaration of the proof and ends at the first theorem of `Main.lean`, through {len(files)} files. "
               "The chain is one cut through the proof, not its outline: a declaration on it refers to many that "
               "are not on it. **The chain comes from a build** of the proof at this commit, read once into "
               "`lean-refs.json`; no Lean is built to draw the diagram, and the cards are read from the source "
               "text. A card says what a declaration states, not that it is proved.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): the source of every "
               "declaration on the chain for its signature, docstring, file and line; and `lean-refs.json` of this "
               f"repository for the chain, read by `tools/lean-refs.py` from a build with Lean {p.main['lean']} and "
               f"Mathlib at `{p.main['mathlib'][:10]}`. The counts and the abridgements are the diagram's own, "
               "computed or cut as marked.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1
    CW = (X1 - X0 - (NCOLS - 1) * G) / NCOLS

    def colx(i):
        return X0 + i * (CW + G)

    y = band(c, X0, c.y, "1 · The chain",
             "**An arrow from A to B**: the compiled B refers to A, in its type or its value, or through constants "
             "Lean made that no declaration of the source is. The number in a card's pill is its place on the "
             "chain. The colour is the folder of the declaration's file: grey for `Lib`, one colour for each folder "
             "of the argument, amber for the files at the top.")
    used = [f for f in grh.FOLDER_ACCENT if by_folder[f] and f not in ("Main", "New/Main", "Statements")]
    y += c.legend(X0, y, [("box", "grey", "`Lib`")] + [("box", grh.FOLDER_ACCENT[f], f"`{f}`") for f in used]
                  + [("box", "amber", "`New/Main`, `Main`"), ("arrow", "muted", "A → B: B refers to A")],
                  title="Legend") + 26

    def card(i, d):
        paras = [rich(x) for x in paragraphs(d.doc)] if d.doc else []
        foot = [linked(p.decl_url(d), code(f"{d.file}.lean:{d.line}", 52))]
        return dict(anchor=d.name, name=d.name, accent=grh.accent(d.file), pill=f"{i + 1} · {d.kind}",
                    formula=lean_block("\n".join(d.sig), columns(CW, fsize=12.5), 6),
                    say=abridge(paras[0], 420) if paras else None,
                    bullets=[] if paras else ["The source gives this declaration no docstring."], foot=foot,
                    title_mono=True, tsize=14, fsize=12.5)

    pos, rowof = {}, {}
    for r in range(0, n, NCOLS):
        items = [(d.name, card(r + j, d)) for j, d in enumerate(chain[r:r + NCOLS])]
        hh = max(node(c, 0, 0, CW, draw=False, size=S, **kw) for _, kw in items)
        for j, (q, kw) in enumerate(items):
            node(c, colx(j), y, CW, h=hh, size=S, **kw)
            pos[q], rowof[q] = (colx(j), y, CW, hh), r // NCOLS
        y += hh + VG
    y -= VG
    accent_of = {d.name: grh.accent(d.file) for d in chain}
    draw_arrows(c, pos, rowof, list(zip(path, path[1:])), accent_of.get, VG, G, X0, X1, NCOLS, colx)

    # ---------------------------------------------------------------------------------- the chain in numbers
    y += 60
    y = band(c, X0, y, "2 · The chain in numbers")
    runs = []
    for d in chain:
        f = p.folder(d.file)
        if runs and runs[-1][0] == f:
            runs[-1][1] += 1
        else:
            runs.append([f, 1])
    by_file = t["by_file"]
    tw = [300, 190, 150, 230]
    trows = [{"cells": [f"`{f}`", str(by_folder[f]), str(len({d.file for d in chain if p.folder(d.file) == f})),
                        f"{sum(v[2] for q, v in by_file.items() if p.folder(q) == f):,}"],
              "accent": grh.FOLDER_ACCENT.get(f, "grey")}
             for f in sorted(by_folder, key=lambda f: (-by_folder[f], f))]
    ht = c.table(X0, y, [("Folder", tw[0]), ("Declarations on the chain", tw[1]), ("Their files", tw[2]),
                         ("Declarations in the folder", tw[3])], trows, size=S)
    kx = X0 + sum(tw) + 60
    n_lib = sum(1 for d in chain if d.file.startswith("Lib/"))
    d = t["declarations"]
    c.card(kx, y, X1 - kx, "Reading the chain", [
        f"**How it was chosen.** `tools/lean-refs.py` joins {d['joined']:,} of the {d['read']:,} declarations the "
        "reader finds in the source to their compiled constants, takes “A refers to B” between them as the legend "
        "says, and walks down from `riemannHypothesis`: the longest chain, and among chains of that length the one "
        "whose names come first. That it is the longest is the tool's reading of the build; the diagram checks "
        "that the chain is the one recorded, and that every declaration on it is in the source at its file and "
        "line.",
        f"**Referring and naming.** At {named} of the {n - 1} steps the source text of the later declaration also "
        "names the earlier one, by the reading of names diagram R1 uses. At the others the reference is made "
        "where the text does not write the name: through a constant Lean made, a notation, an instance, or a name "
        "the reading of text does not resolve.",
        f"**Where it runs.** {n_lib} of its {n} declarations are in `Lib` and {n - n_lib} in the argument and "
        f"above; {', '.join(f'{k} {w}' for w, k in sorted(kinds.items(), key=lambda kv: (-kv[1], kv[0])))} by the "
        "keyword the source writes. In order, with the number of consecutive declarations in each folder: "
        + ", ".join(f"{f} {k}" if k > 1 else f for f, k in runs) + ".",
        "**What it does not show.** Diagram T1 draws the longest chain of imports, file by file, which is another "
        "chain; R1 draws the last step of this one with every reference among its declarations; and F9 counts "
        "which declarations the five theorems use at all.",
    ], "grey", size=13.5, tint=False, h=ht)
    return c
