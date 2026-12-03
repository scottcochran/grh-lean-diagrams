# GRH proof diagrams

Diagrams of the Lean 4 proof of the Riemann Hypothesis and of the Generalized Riemann Hypothesis for Dirichlet
L-functions in [lsernau/grh-lean](https://github.com/lsernau/grh-lean): twenty-three generated posters of what the proof
claims, how its last step goes, which folders carry the argument and what they rest on, the repository's two
editions of the proof side by side, the tactics the proof is written in, and which of its declarations the
five theorems use.

No Lean is built to draw a poster. The posters are read from the proof's repository at one pinned commit: the
803 Lean files of its readable edition (`grh/`), and the documents it keeps beside them, `README.md`, `GUIDE.md`,
`CONTENTS.md`, `INDEX.md`, `REFERENCES.md` and `ATTRIBUTION.md`. One poster, F4, also reads the 794 Lean files of the compact
edition (`grh-compact/`) and its `README.md` and `GUIDE.md`. Two, F5 and F6, read a file counted from the Lean
files of both editions, `diagrams/src/lean-tactics.json`, which the build checks against them. Four, R1, T2, F9 and F10, read
`diagrams/src/lean-refs.json`: what the compiled declarations refer to, read once from a build of the proof at the
pin by `tools/lean-refs.py`, and checked against the source at every build of the posters. One, F2, also reads
`diagrams/src/papers.toml`, this repository's own list of an address for each work the proof's `REFERENCES.md`
cites, which the build checks against that document's table. A declaration is found by its keyword and an import by its
`import` line; the build fails when the files no longer say what a poster draws
([diagrams/README.md](diagrams/README.md)).

The repository is patterned on [riemann-diagrams](https://github.com/scottcochran/riemann-diagrams), which draws
Alpöge's Lean proof from a blueprint of it. The proof drawn here is, in its own README's words, "a shorter
rewriting" of that one. It has no blueprint, so these posters read the proof's own files.

## Posters

Open them on their own and zoom in.

- [`Main.lean`, theorem by theorem](diagrams/R1-main-theorems-2026.11.27.svg): the five theorems, the four
  definitions of `Statements.lean` they are stated with, and the last step of the proof as 25 declarations, from
  the three theorems the proof calls A, B and C through the main inequality to the theorem in half-plane form,
  each with its Lean signature and its docstring.
- [The proof, topic by topic](diagrams/R2-topics-2026.11.27.svg): the eight folders of the argument with their
  sections, a table of which folder imports which, and the sixteen subjects of the background in `Lib`.
- [The theorem and its reduction, file by file](diagrams/R3-reduction-2026.11.27.svg): the 17 files of
  `New/Reduction` and the three files above them, each a card, laid out from their own import lines, with the
  files the folder imports from the rest of the proof.
- Four more folders of the argument, file by file, drawn the same way, each under the title the guide gives its
  topic: [`New/Derivatives`](diagrams/R4-derivatives-2026.11.27.svg), 23 files;
  [`New/Determinant`](diagrams/R5-determinant-2026.11.27.svg), 33; [`New/OneLift`](diagrams/R6-one-lift-2026.11.27.svg), 24;
  and [`New/Appendix`](diagrams/R7-appendix-2026.11.27.svg), 9.
- The three largest folders of the argument, section by section: a card for each section of the guide with the
  title of every file in it, a table of the import lines between the sections, and the files imported from
  outside: [`New/UpperBound`](diagrams/R8-upper-bound-2026.11.27.svg), 55 files in 6 sections;
  [`New/Spanning`](diagrams/R9-spanning-2026.11.27.svg), 91 in 7; and
  [`New/Congruences`](diagrams/R10-congruences-2026.11.27.svg), 53 in 6.
- [`Lib`, subject by subject](diagrams/R11-lib-2026.11.27.svg): the 495 files of background results in the 16
  subjects `CONTENTS.md` gives them, each a card with its sections and the title of every file, a table of the
  import lines between the subjects, and which folders of the argument import each.
- [The longest chain of imports](diagrams/T1-trace-deepest-2026.11.27.svg): 54 files, each importing the one
  before it, from the settings every file rests on to `Main.lean`, read as text.
- [The longest chain of declarations](diagrams/T2-trace-declarations-2026.11.27.svg): 109 declarations, the
  compiled form of each referring to the one before it, from `FinPlace` in `Lib/Adelic` to `riemannHypothesis`,
  each with its signature and the opening of its docstring.
- [The words of the proof](diagrams/F1-glossary-2026.11.27.svg): the 46 entries of the guide's glossary, each
  with its meaning and the Lean names the guide gives for it, found in the source and linked to their lines; and
  the guide's tables of letters and sizes.
- [The proof as literature](diagrams/F2-literature-2026.11.27.svg): the 228 citations the repository compared
  with their sources, by what the comparison found and by the folder that cites them, and the 122 files whose
  citations were not part of that check. 185 of the 228 are links to the work cited.
- [Depth as geometry](diagrams/F3-depth-2026.11.27.svg): all 803 files on one wheel, rings by distance from
  `Main.lean` along the import lines and sectors by folder, with the longest chain of imports and a shortest chain
  to the farthest file drawn through the rings.
- [The two editions, side by side](diagrams/F4-editions-2026.11.27.svg): the readable edition and the compact
  one: the files that state the five theorems, which are the same;
  the sizes, 299,902 lines of code against 76,149, by measure and by subject of `Lib`; the folders of the
  argument, 8 against 21, with the declarations whose names both editions have; and Theorems A, B and C as each
  edition names and states them.
- [How the proof is written](diagrams/F5-tactics-2026.11.27.svg): the 152,624 tactic steps of the readable
  edition's source, counted from its text, in twelve families and by word; the five `sorry`, all in
  `Challenge.lean`; and the compact edition's 52,600 steps beside them, where the largest family is `simp` and
  not the skeleton of `have`, `obtain` and `exact`.
- [Where the tactics are](diagrams/F6-tactic-areas-2026.11.27.svg): the same steps by folder, each folder's mix
  of families, the 28 directories with the most steps, how many steps a tactic block runs to, the 24 longest
  declarations, and the steps of the declarations of the last step.
- [The results](diagrams/F7-results-2026.11.27.svg): the 81 steps of the argument and the 235 known results as
  `INDEX.md` sorts them, each with its file and the related work or sources the document gives, counted by
  folder.
- [What is adapted from Mathlib](diagrams/F8-mathlib-2026.11.27.svg): the 126 declarations `ATTRIBUTION.md` lists as
  adapting one of Mathlib's, by folder of the proof and by area of Mathlib, with the copyright and author lines
  of the 116 Mathlib files it names.
- [What the five theorems use](diagrams/F9-used-2026.11.27.svg): what a build of the proof showed. Each of the
  five theorems rests on `propext`, `Classical.choice` and `Quot.sound` and no other axiom; a walk from them
  reaches 22,706 of the 23,228 declarations of the source that are joined to a compiled one; and the 522 it does
  not reach, listed by folder.
- [The weight of a file](diagrams/F10-weight-2026.11.27.svg): all 803 files, each with its lines of code, the
  declarations it declares and those the five theorems do not use; the two measures by folder; and the files
  with the most declarations used beside those with the most lines.

[![Main.lean, theorem by theorem](diagrams/R1-main-theorems-2026.11.27.svg)](diagrams/R1-main-theorems-2026.11.27.svg)

What on a poster is quoted, what is computed and what is written here is set out in
[diagrams/TEXT.md](diagrams/TEXT.md); why the light theme's page is a 93% grey, in
[diagrams/PAGE.md](diagrams/PAGE.md). A release is a version tag that carries every poster as a file, with
checksums and the pin they were drawn from, so a poster can be cited by release and fetched after the tree has
moved on; the first is `v0.1.0`. [The Pages site](https://scottcochran.github.io/grh-lean-diagrams/) serves the
posters of the latest release (`PLAN.md`, Phase 3). On a poster opened on its own, a name that
has a card on the same poster
or on another poster of the set is a link to it, and a file and line at the foot of a card link to the proof's
repository at the pinned commit; inside this README's embed the poster draws the same and links nowhere.

## Running the generator

Needs Python 3.12 or later, [uv](https://docs.astral.sh/uv/), and a checkout of
[lsernau/grh-lean](https://github.com/lsernau/grh-lean) at the pinned commit (`GRH_COMMIT` in
`diagrams/src/grh.py`), either beside this repository as `../grh-lean` or wherever `GRH_LEAN` points.

```sh
uv run python diagrams/gen-diagrams.py          # all twenty-three
uv run python diagrams/gen-diagrams.py R1 F2    # some
```

The generator uses the standard library only. Any `WARNING` or `ERROR` it prints is a failure. A run that moves a
poster's anchors exits 1 with a `NOTE` and asks to be run again, so that the links of every poster follow.

## What the posters are not

No Lean is built to draw them, and a card says what a declaration or a file states, not that it is proved. The
proof was built once, at the pin, with the Lean and the Mathlib it pins, on one machine: all 803 files compiled,
and `tools/lean-refs.py` read from the compiled files what `diagrams/src/lean-refs.json` holds. That is what F9
draws, and it is the only check of the proof's own README (R1 quotes that section) that was repeated here. The
export of the five theorems was made and the names it declares compared with that reading; it was also given
to one independent checker, nanoda, which checked its 222,117 declarations and reported no typechecker error.
The other two checkers the README names, and Comparator, were not run. The README also says that "no
mathematician has read it through".

On F2, 185 of the 228 citations are links to the work they cite, at an address looked up on Crossref and zbMATH
Open for this repository (`diagrams/src/papers.toml`); 43 have none, 31 because the citation names no single
work and 12 because the work was not found. A DOI was checked against its own record. No cited work was opened,
so that an address holds the passage a file cites was not checked, and where a citation gives only authors and
a year the link is to the one record zbMATH Open holds for them.

An arrow on R1 says that one declaration's source text names another. Lean resolves a name through namespaces
and `open` lines, and this reading does not; the build fails unless R1's 24 arrows are the references
`lean-refs.json` records among its 25 declarations. On T2 and F9, "refers to" and "used" are of compiled
declarations: 15 of the 23,243 declarations the reader finds in the source are joined to none and are counted
neither way, and that a declaration is not used does not say why. What `lean-refs.json` says of which declaration
refers to which cannot be checked without the build; the build of the posters checks its hash, its commit, the
bytes of the source it was built from and every declaration it names. An arrow on R3 or T1, and a ring on F3, is a matter of `import` lines, which are exact,
and say that a file may use another, not what it uses.

F4 compares the two editions' files, counts and names, and no statement or proof. A declaration of one edition
with the name of a declaration of the other is counted as that and no more: the compact edition's README says
that some of the readable edition's steps use other arguments. That the five theorems are stated in the same text
in both editions is read from the files; that either edition proves them is not checked here.

F5 and F6 count the words that open tactic steps in the source text, by a lexical rule of the `proof-posters`
plugin, and sort them into families that are the posters' own grouping. Nothing was elaborated: a count says how
the proof is written, not what a tactic did or how hard a step is, and a proof written as a term has no steps.
The rule misreads some words as steps; each poster says how many steps no family holds (478 of 152,624 in the
readable edition, 1,972 of 52,600 in the compact).

What the build does check is that the proof's documents and its files agree where a poster draws both. At the
pinned commit they do: every count of code lines in `CONTENTS.md`, every title, the totals in `INDEX.md` and
`README.md`, every Lean name of the guide's glossary, and the counts `REFERENCES.md` states of its own table.

## Files

| File | What it is |
|---|---|
| `diagrams/` | the posters, their generator and what it checks ([diagrams/README.md](diagrams/README.md)) |
| `diagrams/src/grh.py` | reads the proof at the pin: the Lean files as text, and the documents' tables |
| `diagrams/src/lib.py`, `cards.py`, `topic.py` | the drawing library, the card and the arrow router, and the folder poster |
| `diagrams/src/d_*.py` | one module for each poster, with what it expects the source to say |
| `diagrams/src/lean-tactics.json` | the tactic steps of both editions, counted from their text; written by `tools/tactics.py`, read by F5 and F6 |
| `diagrams/src/papers.toml` | an address for each citation of the proof's `REFERENCES.md`, or why there is none; this repository's own data, looked up on Crossref and zbMATH Open; read by F2 |
| `diagrams/src/lean-refs.json` | what the compiled declarations refer to, the axioms under the five theorems and the declarations they use; written by `tools/lean-refs.py` from a build of the proof, read by R1, T2, F9 and F10 |
| `tools/` | `build-fonts.py`, which builds the embedded fonts and their metrics; `measure-page.py`; what the release and Pages workflows run: `release-pins.py`, `release-notes.py`, `pages-index.py`; `tactics.py`, which writes `lean-tactics.json` with the plugin's counting script, its families file `tactic-families.toml` and what it was counted with, `meta-tactics.json`; `lean-refs.py`, which writes `lean-refs.json` from a build of the proof with the Lean script `lean-refs.lean`, and what it was read with, `meta-lean-refs.json`; and `check-pin.py`, which says whether the proof's repository has moved past the pin |
| `proof-posters.toml` | where the `proof-posters` skills find this repository's pin, checks and build |
| `PLAN.md` | what is planned, decided and done |
| `FINDINGS.md` | what reading the proof for the posters turned up, each line traced to a poster and the value it records |
| `CLAUDE.md`, `.claude/` | the rules every change keeps, and the poster recipe, for Claude Code sessions here |
| `.github/workflows/posters.yml` | regenerates at the pin and fails on any byte that differs |
| `.github/workflows/sources.yml` | runs `tools/check-pin.py` daily and fails when the proof's repository has a commit the pin does not have |
| `.github/workflows/release.yml`, `pages.yml` | a release from a pushed `v*` tag, and the Pages site that serves one release |
| `github-settings` | sets the repository's settings on GitHub that are not in the tree: the two rulesets (`main` is not rewritten, a `v*` tag is never moved), the Actions restrictions, Dependabot; its head says which calls wait on the repository being public |

## Skills

The method is written up as Claude Code skills in the `proof-posters` plugin, which
[riemann-diagrams](https://github.com/scottcochran/riemann-diagrams) publishes and `.claude/settings.json`
enables here. The plugin reads this repository's layout from `proof-posters.toml`. Drawing a poster is specific
to this repository and is in `.claude/skills/drawing-posters/`.

## Attribution

* **The Lean proof and its documents** are in [lsernau/grh-lean](https://github.com/lsernau/grh-lean), Copyright
  2026 Anthropic, PBC, under the Apache License 2.0. Its README says the Lean text and the documents were written
  by Claude, and that the proof "is Levent Alpöge's, with Claude": it is a shorter rewriting of Alpöge's Lean
  proof, published at <https://alpo.ge/remark.pdf>. The posters quote its declarations and documents, attributed
  and abridged where marked; this repository contains none of its files ([NOTICE](NOTICE)).
* **[Mathlib](https://github.com/leanprover-community/mathlib4)** and **[Lean](https://lean-lang.org)** underlie
  the formal proof.
* **riemann-diagrams**, by the same author as this repository, is where the method, the drawing library and the
  `proof-posters` plugin come from.
* **The Noto fonts** every poster embeds are Copyright 2022 The Noto Project Authors, under the SIL Open Font
  License 1.1 (`diagrams/src/fonts/OFL.txt`). The drawing library `diagrams/src/lib.py` is TOPAK's, Apache-2.0,
  by the same author as this repository.
* **The works the proof cites** are named as the proof's `REFERENCES.md` names them, on F2, and linked where an
  address was found. The addresses were looked up on [Crossref](https://www.crossref.org) and
  [zbMATH Open](https://zbmath.org).

## License

Code and tooling are Apache-2.0 ([LICENSE](LICENSE)); documentation, including the rendered diagrams, is CC BY 4.0
([LICENSE-DOCS](LICENSE-DOCS)). See [NOTICE](NOTICE) for how the split applies, and for what the diagrams quote
from the proof's repository, which stays under its own Apache License 2.0.
