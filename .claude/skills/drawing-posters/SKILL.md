---
name: drawing-posters
description: "Adds a poster to grh-lean-diagrams or reworks one, applying proof-posters:recording-expectations with this repository's library: the diagrams/src/d_<id>_<slug>.py module and its recorded expectations, the grh.py reader of the proof's files, the link registry, the set built and deterministic, a look in both themes, and every doc that lists posters or checks. Use when asked for a new poster, frame or trace, or to change a poster's layout, wording or cards. Not for moving the source pin (proof-posters:moving-pins), reading the references Lean records (proof-posters:extracting-lean-deps), or tagging (proof-posters:cutting-releases)."
---

# Drawing posters

This skill is specific to this repository. The method is the plugin's **recording-expectations**
(`proof-posters:recording-expectations`): read every fact, record what you expect and compare it both ways, four
kinds of sentence, deterministic bytes, say what is not checked, update the docs that count. Read it first. This
skill is how each of those is done here, with this repository's library, and the shared rules are in `CLAUDE.md`.

## Contents

- Before writing
- The module
- The method, as this repository does it
- Build and look
- The docs a poster touches
- Check before you stop

## Before writing

- Read `PLAN.md` for the poster's entry (the phases list each poster before it is built) and the seven rules at
  its head. A poster with no plan entry gets one first, saying what it shows and what it does not.
- Pick the id and slug. R is a reading at one level, T a trace, F another frame. The id is the next free number
  in its family. The file name is `d_<id lowercase>_<slug with underscores>.py`, and the output is
  `<ID>-<slug>-<date>.svg`.
- Find the closest existing poster and start from its module:
  - a folder, file by file: `d_r4_derivatives.py`, the two recorded lists over `topic.folder_poster`, which
    fills the title and subtitle from the guide; add the folder to `topic.FOLDER_POSTER`. `d_r3_reduction.py`
    draws files outside its folder as well and writes its own subtitle, over `topic.build`; a folder too large
    for a card per file is drawn by section, `d_r9_spanning.py` over `topic.section_poster`;
  - declarations with arrows, laid out by hand: `d_r1_main_theorems.py` (`PLACE`);
  - a chain: `d_t1_deepest.py`, of files; `d_t2_trace_declarations.py`, of declarations;
  - a grid of cards from a table of a document: `d_f1_glossary.py`;
  - tables and counts: `d_r2_topics.py`, `d_f2_literature.py`; a table of a document drawn whole:
    `d_f7_results.py`, `d_f8_mathlib.py`;
  - a figure drawn directly in SVG: `d_f3_depth.py`, the wheel. Text set that way is not seen by the library's
    overlap check, so the module needs a placing rule of its own that fails when the text does not fit.

## The module

- Expose `ID`, `SLUG` and `build() -> Canvas`. The generator finds `d_*.py` on its own; there is no list to add it
  to.
- Read everything through `grh.load()`, which returns the proof at the pin, read once per run: `files` (each
  with `title`, `head`, `imports`, `decls`, `fields`, `code_lines`), `contents`, `topics`, `glossary`,
  `last_step`, `steps`, `known`, `references`, `main`; `resolve`, `decl`, `names`, `depth`, `under`, `folder`.
  A document's table a poster needs and the reader does not parse yet is parsed there, strictly: a changed
  header or a row of the wrong length raises. The compact edition is `grh.load_compact()`: its `files`, read by
  the same rules, and what its `README.md` and `GUIDE.md` say; F4 reads it. `grh.read_tactics()` is `lean-tactics.json`,
  the tactic steps of both editions counted by `tools/tactics.py` (F5, F6; `tactics.py` has their bars).
  `grh.read_refs()` is `lean-refs.json`, what the compiled declarations refer to, read from a build of the proof
  by `tools/lean-refs.py` (R1's check, T2, F9): a poster that reads it says that it comes from a build. A code
  run that names a path
  links to the readable edition, so a path of the compact edition is linked by hand (`k.file_url`,
  `k.folder_url`).
- **Anchors and links.** A card's anchor is a name of the source: a declaration's full name, a file's module
  name, a folder's, or `word-<slug>`. A code run whose text is an anchor, a path of a file or folder, or a key of
  the canvas's `aliases` links on its own, to the card on this poster or, through the manifest, on another; a
  file or folder no poster draws links to the proof's repository at the pin. If the poster should be where such
  a link from elsewhere lands, add it to `lib.HOME_ORDER` at the right priority. A link written by hand uses
  `grh.linked(url, text)` with `p.file_url`, `p.decl_url` or `p.doc_url`; any other address fails the build.
  The plugin's linking-posters is the method: `cards.node` draws the halo that frames a target.
- Standard library only. Python 3.12+.

## The method, as this repository does it

| recording-expectations | Here |
|---|---|
| 1. Read, don't restate | Everything comes from `grh.load()`. Nothing the proof's files say is typed into a module, except as a recorded expectation. |
| 2. Record what you expect | `EXPECTED` (edges as `(used, user)`), `PLACE`, `PATH`, `OUTSIDE`, count guards (`N_*`), tables of counts (`IMPORTS`, `BY_FOLDER`), top-k lists (`TOP`); the full list is `[build].expected_names` in `proof-posters.toml`, and a new name is added there. The build raises `ValueError` with both values and what to re-read. |
| 3. Four kinds of sentence | `diagrams/TEXT.md` is the rule. Quotations are in italics, a Lean panel, quotation marks or a card with the pill "quoted", and name their file. An interpretation is computed or guarded, and gets a row in TEXT.md, section 4. |
| 4. Deterministic bytes | The only date is `lib.DATE`. Sort every ranking by count, then by name. `vary_env` is `PYTHONHASHSEED` 0, then 1. |
| 5. Say what is not checked | No Lean is built to draw a poster; what `lean-refs.json` holds comes from one build and the generator cannot check its references; a card says what is stated, not that it is proved; an arrow between declarations is a reading of text; an import says a file may use another, not what it uses. |
| 6. The docs that count | The list under "The docs a poster touches", below. |

## Build and look

```sh
uv run python diagrams/gen-diagrams.py <ID>     # one poster; exits 1 with NOTE if anchors moved: run again
uv run python diagrams/gen-diagrams.py          # then all, so every poster's links follow
```

Then the plugin's three scripts, from the root of the repository: `check-expectations.py`
(recording-expectations), `determinism.py` (moving-pins) and `check-links.py` (linking-posters). CI runs none of
them.

Any WARNING or ERROR is a failure: a word too wide for its cell, two texts overlapping, a character outside the
font subsets (add it to `WANT` in `tools/build-fonts.py` and rebuild the fonts), or an anchor that is not an XML
name.

**Look at it** in both themes, opened on its own. Render with Chromium headless at the poster's own size, once
with `--blink-settings=preferredColorScheme=1` (light, the 93% grey page) and once with `=0` (dark), and read it
at zoom: a card's text, the arrows' ends, the legend against what is drawn. Then check that the links resolve.

## The docs a poster touches

A new poster or a changed one updates every place that lists or counts posters, in the same commit:

- `README.md`: the poster list, and any count ("nineteen posters").
- `diagrams/README.md`: "Start here" if it belongs there, the family list, the poster table, the checks table,
  and the files table.
- `diagrams/TEXT.md`: what it quotes, its interpretations and inferred relations.
- `PLAN.md`: the phase's note, with the commit and what the build checks.
- `proof-posters.toml`: `expected_names`, for a new kind of expectation.
- `CLAUDE.md` and this skill, if a rule or a recipe changed.

## Check before you stop

- recording-expectations' own list holds.
- `check-expectations.py`, `determinism.py` and `check-links.py` pass.
- The committed SVGs and manifest are the regenerated ones: `git status -- diagrams` is clean after a fresh run.
- The poster looks right in both themes.
- Every doc above that names posters or checks names this one. Files are staged by name.
