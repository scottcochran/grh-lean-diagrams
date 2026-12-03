# Development plan

Written 2026.11.27, with the first six posters. It is a plan, not a record: nothing below is built unless the
README says so. Phases 1, 4, 5 and 6 are built. Phase 2, the build in CI,
has run and passed, and has been seen to fail when it should (2026.12.03); its daily check of the pin against the
proof's repository has run once, by hand, and passed. Phase 3, releases and a site, is done but for one test: `v0.1.0`
to `v0.7.0` are published, and the site serves the last. Of Phase 7, R11 and F10 are built, and one independent checker of three has been run.

This repository is patterned on [riemann-diagrams](https://github.com/scottcochran/riemann-diagrams), which draws
Alpöge's Lean proof from a blueprint of it. The method is the same; the source is not. The differences are under
"Decisions" below.

## Goal

Diagrams that let a reader see the Lean proof of the Generalized Riemann Hypothesis for Dirichlet L-functions in
[lsernau/grh-lean](https://github.com/lsernau/grh-lean) as a structure: what is claimed, what the claim reduces
to, which folders carry the argument, and what each rests on. Every diagram is generated from that repository at a
pinned commit, and its build fails when the files no longer say what the diagram draws.

R1 shows the top of the tree (the five theorems and the last step of the proof), R2 the map of the folders, R3
the first folder from the inside, file by file, T1 one chain of imports through the whole, F1 the vocabulary, F2
the citations, F3 every file on one wheel by its distance from `Main`, F4 the readable edition beside the
compact one, and F5 and F6 the tactics the source is written in and where they are. What is drawn in full is the top of the proof and its frame. The seven other folders of the
argument and the sixteen subjects of the background are counted on R2; R3 to R11 draw them from the inside.

## Rules the design keeps

1. **Every node is read from the files at build time.** A diagram's own words are marked as its own; everything
   else is the proof repository's, and a build fails rather than draw something stale.
2. **The arrows are checked.** A drawn arrow that the source does not make, or a source edge between drawn nodes
   with no arrow, fails the build. Each diagram records what it expects, so a change in the source shows up as a
   failing check, not a silent redraw.
3. **The source is pinned.** `diagrams/src/grh.py` records one commit, `GRH_COMMIT`. Moving it is a deliberate
   change: bump the pin, regenerate, fix what the checks report, never loosen the checks.
4. **The output is deterministic.** Unchanged inputs give unchanged bytes, so a diff in an SVG means the source
   moved under a diagram. The CI workflow fails on the first such byte.
5. **No Lean is built to draw a poster.** A declaration is found by its keyword, its name by the `namespace`
   lines around it, an arrow between declarations by one's text naming the other. That is a reading of the source
   text. Every poster says so, and no diagram claims that a statement is proved. The `import` lines are exact, and
   the posters that draw them say what an import does and does not show. Since Phase 5 one derived file,
   `lean-refs.json`, is read from a build of the proof, by a person running `tools/lean-refs.py`, outside the
   generator and outside CI; the posters that read it say that it comes from a build, and the generator checks
   it against the source as it checks the other derived file (Decisions, 9).
6. **Standard library only** for the posters, so that anyone with Python 3.12 can regenerate them.
7. **The page matches the content.** In the light theme the page behind the cards is a grey matched to the mean
   luminance of the content (`diagrams/PAGE.md`); the dark theme is as the library had it.

## Decisions

Taken on 2026.11.27, where this repository departs from riemann-diagrams.

1. **The source is the proof's own repository, not a blueprint.** There is no blueprint of this proof. The
   repository documents itself: every file has a head with a title, and `GUIDE.md`, `CONTENTS.md`, `INDEX.md` and
   `REFERENCES.md` give the reading order, the glossary, every file's title and size, the results and the
   citations. The posters read those and the Lean files. So the unit of most posters is a file or a folder, where
   riemann-diagrams' is a blueprint statement, and R1 alone draws single declarations.
2. **The readable edition is drawn, not the compact one.** The repository holds the proof twice: `grh/`, about
   300,000 lines with heads and docstrings, and `grh-compact/`, about 76,000 lines. The documents the
   posters read are the readable edition's. F4 compares the two (Phase 6). This decision first said the compact
   edition has neither heads nor docstrings; F4's reading found that it has both, shorter (its note, below).
3. **One pin.** Everything is read from one commit of one repository. riemann-diagrams has three pins, re-read
   hashes for web pages and four derived files; here there is `GRH_COMMIT` and one re-read hash, `README_SHA256`.
   Since F5 there is also one derived file, `lean-tactics.json`, pinned by `LEAN_TACTICS_SHA256` and counted at
   the same commit; since Phase 5 a second, `lean-refs.json`, pinned by `LEAN_REFS_SHA256` and read from a build
   at the same commit.
4. **No map set.** riemann-diagrams draws every poster twice, the second time quoting nothing, because its
   sources were unlicensed. grh-lean is under the Apache License 2.0, so the posters quote it with attribution
   (`NOTICE`) and there is one set.
5. **No Graphviz family.** riemann-diagrams began as Graphviz diagrams, since retired in favour of the posters.
   This repository starts with the posters, and `pyproject.toml` has no dependency.
6. **The plugin is used, not copied.** The method is the `proof-posters` plugin that riemann-diagrams publishes.
   `.claude/settings.json` enables it from that marketplace, pinned since 2026.12.03 to its tag
   `proof-posters-v0.5.0` (plugin version 0.5.0), so that the skills change here only when the pin is moved, and
   `proof-posters.toml` tells its scripts where this repository's parts are. The poster recipe, `.claude/skills/drawing-posters/`, is this repository's own.
7. **An anchor is a name of the source**: a declaration's full name (`New.grh`), a file's module name
   (`New.Reduction.MainInequality`), a folder's (`New.Reduction`), or `word-` and a glossary word. A code run that
   names one links to its card; a file or folder no poster draws links to the proof's repository at the pin.
8. **The fonts were rebuilt** with 102 more characters, the symbols the proof's signatures, docstrings and
   documents use beyond riemann-diagrams' subset (`tools/build-fonts.py`, `WANT`). One of them, `ᗮ`, is in none
   of the Noto faces; no poster draws it yet, and one that does will fail on it.
9. **The references come from a build made here, and from no export** (2026.12.03, the custodian's choice).
   riemann-diagrams reads a published export and a public build cache, so that no Lean is built. grh-lean
   publishes neither: its README gives the commands. So the proof was built once at `GRH_COMMIT`, with its own
   toolchain and Mathlib commit, and `tools/lean-refs.lean` read the compiled modules. The build is not part of
   the generator or of CI, and a poster is still drawn from files alone; what depends on the build is one
   derived file, which anyone with the build can write again and compare. The plugin's verdicts on an arrow
   (`direct`, `through`, `beside`) are not used: R1 asks one question, whether the arrows read from text are the
   references recorded, and the answer is yes or a failing build.

## Phases

### Phase 1: the first posters

Six posters and what they need: the reader of the proof's files (`grh.py`), the card and arrow code
(`cards.py`), the generator, the manifest and the links between posters.

- **R1**, `Main.lean` theorem by theorem: the five theorems, the four definitions of `Statements.lean`, and the
  25 declarations of the last step, with arrows where one declaration's text names another.
- **R2**, the proof topic by topic: the eight folders of the argument, a table of the `import` lines between
  them, and the subjects of `Lib`.
- **R3**, the theorem and its reduction, file by file: the 17 files of `New/Reduction` and the three above them,
  laid out from their import lines by `topic.py`.
- **T1**, the longest chain of imports: 54 files from `Lib/Speed` to `Main`.
- **F1**, the glossary: 46 words, each with the Lean names the guide gives for it, found in the source.
- **F2**, the citations: the 228 that were compared with their sources, by state and by folder.

**Done when** all six build clean against the pinned commit, their recorded expectations are exactly what the
files give, the output is byte-identical over two runs with different hash seeds, and every link lands.

**Built 2026.11.27** (commit `05467d4`). `check-expectations.py`
reports 6 modules and 27 expectations under 26 names, all literals; `determinism.py` reports the 7 files
byte-identical over two rounds; `check-links.py` reports 915 links, 563 to the source at its pin, 237 within a
poster and 115 to another poster's card. All six were looked at in both themes, rendered with Chromium. What the
reading found that the plan did not foresee:

- The count of code lines made here (a line that is not blank once comments are taken out) is the count
  `CONTENTS.md` gives, for all 801 files it lists, and the totals are `INDEX.md`'s. The build now fails if any
  file differs, and each title in `CONTENTS.md` must be the title in the file's head.
- All 79 Lean names of the glossary, and those of the guide's tables of letters and sizes, are exactly one
  declaration or structure field of the source. Two of them are fields of `Data`, so the reader learned to read
  a structure's fields.
- `INDEX.md`'s table of the last step does not join up by itself: `New.star_inequality` reaches the one-sided
  bound through two lemmas of `New/Reduction/OneSidedBound` that the table does not name, and the prime number
  theorem through a third. R1 draws every declaration of that
  file, and `New.eventually_exists_data`.
- The folders of the argument are not layers. Ten of the 28 pairs import each other both ways, as the guide
  says. R2 draws a table of counts where riemann-diagrams' R2 draws arrows.
- `New/Reduction/Data/FieldsAndPlaces` is imported by no file of its own folder; it is used by way of
  `New/Derivatives`. R3 draws it in the first row, with no arrow.

### Phase 2: the build in CI

A GitHub Actions workflow that checks the proof out at the pinned commit, regenerates every poster, and fails on
a `WARNING`, an `ERROR` or any byte that differs from the committed SVGs.

**Done when** a pull request that moves the pin without regenerating fails, and one that regenerates passes.

**Half done 2026.11.27**: `.github/workflows/posters.yml`. It reads `GRH_COMMIT` from `grh.py`, resolves it
through the GitHub API, checks the proof out sparse (the readable edition and the repository's `README.md`) and
regenerates with Python 3.12. Its first run was on pull request 1 (run 46099567298, at commit `fd8cdbd`): the pin
resolved to `72fead102f663d5c7a407964a13dc0cf9d977207`, the seven posters were regenerated with Python 3.12.16 on
Linux, and the committed files were the regenerated ones, byte for byte; the job took 14 seconds. It ran
again on `main` when pull request 1 was merged (run 46099634890, at the merge commit `5d9b586`) and passed. So a
pull request that regenerates passes. The other half is untested: no pull request has moved the pin without
regenerating, so the workflow has not been seen to fail. Locally, Python 3.12.12 and 3.14.0 give the same bytes
for all seven posters and the manifest.

**The failing half, seen 2026.12.03**, on a throwaway branch, `ci-must-fail-test`, in pull request 16, a draft
closed without merging, its branch deleted. lsernau/grh-lean has one commit, so the pin could not be moved to
another; the branch made the two things a moved pin without a regeneration would make, one push each, with 21
posters in the tree:

- A committed poster that is not the one the source gives: R2's SVG edited by hand to say 804 files for 803.
  Run 47148060638 at `3b1e144`: the generator passed, and the step "The committed posters are the regenerated
  ones" failed, naming `diagrams/R2-topics-2026.11.27.svg` and printing the line that differs.
- A recorded expectation the source does not bear out: the pair (`New.zeros_on_line`, `LFunction_eq_zero_re`)
  taken out of R1's `EXPECTED`, the edit of R2 taken back. Run 47148243093 at `f063d00`: the step "Regenerate the
  posters" failed with R1's error, which names the pair, and the byte comparison was skipped.

So `posters.yml` fails on a stale poster and on a failing check, and says which. Not seen: a pin that names
another commit, or none, since there is no other commit to name; the step that resolves the pin has only ever
succeeded.

**The pin against the proof's repository: written 2026.11.28, not run.** `posters.yml` reads the proof at the
pin, so a new commit upstream fails nothing. `.github/workflows/sources.yml`, as riemann-diagrams' workflow of
that name, runs daily and by hand, and only reports: `tools/check-pin.py` reads `GRH_COMMIT` and `README_SHA256`
from `grh.py`, asks GitHub for the commit the pin names, the head of the default branch and the edition's
`README.md` at both, and exits 1 when the branch has a commit the pin does not have, no longer holds the pin, or
the hash does not hold at the pin, and 2 when GitHub could not be asked. Run locally against lsernau/grh-lean it
reports that `main` is at the pin, `72fead102f663d5c7a407964a13dc0cf9d977207`, and that `README_SHA256` is the
file's hash there, and exits 0. Its other answers were seen on a scratch copy pointed at other repositories,
since lsernau/grh-lean has one commit: a branch 15 commits and 1 commit past the pin, a `README.md` that differs
at the head and one that does not, a hash that does not hold, a pin that names no commit, a branch that does not
hold the pin (GitHub's "diverged"), a comparison longer than GitHub lists, a repository that is not there and
GitHub out of reach. Not seen: the workflow itself, which GitHub runs only once it is on `main`, and the mail a
failed scheduled run sends. GitHub turns a schedule off after 60 days without activity in the repository, which
is likely here ("Risks"); a run by hand turns it back on.

**Run 2026.11.28, and passed; not seen to fail.** `sources.yml` reached `main` with pull request 8 (merge commit
`a040f48`) and was run by hand there once (run 46199311588, 22:58 UTC, with Python 3.12.16). Its one job passed
in 9 seconds. `tools/check-pin.py` reported what it reports locally: `GRH_COMMIT` = `72fead102f` names
`72fead102f663d5c7a407964a13dc0cf9d977207` of lsernau/grh-lean, `main` there is at the pin, `README_SHA256` is
`grh/README.md` at the pin, "The pins hold." So the workflow's token can ask what the script asks, and the
passing half is seen in CI. Not seen: a run GitHub starts on the schedule (the first is due 2026.11.29, 06:23
UTC); a failing run, since the proof's repository has not moved, so the script's other answers are known only
from the scratch copy above; and the mail a failed scheduled run sends.

### Phase 3: releases and a site

As riemann-diagrams' Phase 5: a release is an annotated, signed `vMAJOR.MINOR.PATCH` tag on `main`, pushed by the
custodian, never moved, and a workflow builds from the tag, writes `pins.json` and `SHA256SUMS`, and publishes the
SVGs as assets; a Pages workflow serves them. A published release is not edited: one found wrong gets a successor
tag. The numbers mean:

| Part | When it changes | What a reader of a cited poster has to do |
|---|---|---|
| MAJOR | The checks change: what a poster is verified against, or Phase 5 replaces arrows read from text with references Lean records | Re-read every poster: the arrows may mean something else |
| MINOR | `GRH_COMMIT` moves, a poster is added or removed, or an `EXPECTED` or `PATH` changes | Re-read the posters the tag message names |
| PATCH | Layout, wording or library changes; the pin and every `EXPECTED` and `PATH` unchanged | Nothing: the same cards and arrows, drawn again |

Before 1.0, releases stay at `0.x`. The first release, `v0.1.0`, would be the seven posters now on `main`.

- **`release.yml`** runs on a pushed `v*` tag. It refuses a tag that is not the custodian's, not annotated, not
  `vMAJOR.MINOR.PATCH` or not on `main`; runs `posters.yml` on the tag; writes `pins.json`
  (`tools/release-pins.py`: the tag, `GRH_COMMIT` and the commit it resolves to, this repository's commit, the
  Python, the run; from the release after `v0.3.0`, also the editions read, `README_SHA256`, and
  `LEAN_TACTICS_SHA256` with what the tactics file was counted with) and `SHA256SUMS`; creates the release with the SVGs, the two files and notes
  (`tools/release-notes.py`); then calls `pages.yml`.
- **`pages.yml`** publishes one release to GitHub Pages: the tag's SVGs at their paths in the tree, `pins.json`, and
  an index (`tools/pages-index.py`: `diagrams/README.md` at the tag, rendered, above the list of posters). It
  checks every file against the release's `SHA256SUMS` before it deploys, and reads `pins.json` back from the
  live site afterwards, failing unless it names the tag. It can be run by hand from `main` with an existing tag.
- **The site is public.** A Pages site is public even while the repository is private. Switching Pages on
  publishes nothing; the first release deployed publishes its posters, its `pins.json` and the rendered
  `diagrams/README.md`. Both steps are the custodian's to decide; `github-settings` has the calls.

**Done when** `v0.1.0` is published from a tag by the workflow, its `SHA256SUMS` matches the committed SVGs at the
tagged commit, the site serves that tag, and a tag that is unannotated or off `main` is refused.

**Written 2026.11.27, not run.** Both workflows and the three scripts are in the tree. The staging steps were
rehearsed locally under a stand-in tag name, with no tag made: `pins.json`, `SHA256SUMS` over the seven SVGs and
`pins.json`, the notes, and the index page, which was opened in a browser. What only a run can show has not been
seen: the tag checks, the release, the deployment and the site. Pages was switched on the same day, at the
custodian's word: the source is GitHub Actions, the `github-pages` environment allows `main` and `v*` tags, GitHub
reports the site as public at `https://scottcochran.github.io/grh-lean-diagrams/`, and it answers 404, since
nothing has been deployed. Two hand steps remain, in order: the custodian signs and pushes `v0.1.0`, which
publishes the posters; then the release is checked against the tree and the site (`verify-release.py` of the
plugin).

**Done 2026.11.27, but for one test.** `v0.1.0` was cut from `5a0c6dc`, the head of `main`: an annotated tag,
signed and pushed by the custodian, its signature good. `release.yml` ran once (run 46104328235) and every job
passed on its first run: the tag checks, the posters check called from `posters.yml`, the release, and the
build and deploy of `pages.yml`. The release has 9 assets, the seven SVGs, `pins.json` and `SHA256SUMS`, and its
notes open with the tag message. `verify-release.py v0.1.0` reports that the 7 assets match the tree at the tag,
that `pins.json` names `v0.1.0`, and that the site serves `v0.1.0`; `pins.json` is the workflow's own and is not
compared with the tree. Read from the site as well: the index answers as HTML, a poster as `image/svg+xml`, and
each of the seven SVGs is byte for byte the file at the tag. The posters are public from this release on, at
`https://scottcochran.github.io/grh-lean-diagrams/`; the repository was private when the release was cut and was
made public later the same day ("Open", 5), so the links the index makes to it now open. Not tested: that a tag that is unannotated, off `main` or not the
custodian's is refused. No such tag was pushed, and the tag ruleset would keep one from being removed
afterwards.

**`v0.2.0`, 2026.12.03.** MINOR: F4 added, `GRH_COMMIT` unchanged. Cut from `ab6b6ed`, the merge of pull request
10: an annotated tag, signed and pushed by the custodian, its signature good. `release.yml` ran once (run
47072357189) and every job passed: the tag checks, the posters check, the release, and the build and deploy of
`pages.yml`, whose last step read `v0.2.0` back from the site. The release has 10 assets, the eight SVGs,
`pins.json` and `SHA256SUMS`. `verify-release.py v0.2.0`, run after `v0.3.0` was published, reports that the 8
assets match the tree at the tag and that `pins.json` names `v0.2.0`; it also reports that the site serves
`v0.3.0` and not `v0.2.0`, as it must, since the site serves the latest release. So the site was not read by
that script while it served `v0.2.0`; the deploy job's own check is the record of that.

**`v0.3.0`, 2026.12.03.** MINOR: F5 and F6 added, `GRH_COMMIT` unchanged, `LEAN_TACTICS_SHA256` new. Cut from
`3a3d5dc`, the merge of pull request 11: an annotated tag, signed and pushed by the custodian, its signature
good. `release.yml` ran once (run 47076393674) and every job passed on its first run. The release has 12
assets, the ten SVGs, `pins.json` and `SHA256SUMS`. `verify-release.py v0.3.0` reports that the 10 assets match
the tree at the tag, that `pins.json` names `v0.3.0`, and that the site serves `v0.3.0`; `pins.json` is the
workflow's own and is not compared with the tree. `pins.json` records `GRH_COMMIT` and the edition `grh` only:
it names neither the compact edition, which F4 to F6 read, nor `LEAN_TACTICS_SHA256`. The tag message states
that hash. `tools/release-pins.py` was changed afterwards to record both, with `README_SHA256` and what the
tactics file was counted with, and `tools/release-notes.py` to print them; run locally under the tag's name
and read, not yet run by a release. Not tested, as for `v0.1.0`: that a tag that is unannotated,
off `main` or not the custodian's is refused.

**`v0.4.0`, 2026.12.03.** MINOR: R4 to R10, F7 and F8 added, `GRH_COMMIT` unchanged. Cut from `18485a2`, the
merge of pull request 13: an annotated tag, signed and pushed by the custodian, its signature good.
`release.yml` ran once (run 47124849077) and every job passed on its first run: the tag checks, the posters
check, the release, and the build and deploy of `pages.yml`. The release has 21 assets, the nineteen SVGs,
`pins.json` and `SHA256SUMS`. `verify-release.py v0.4.0`, run while it was the latest release, reported that the
19 assets match the tree at the tag, that `pins.json` names `v0.4.0`, and that the site serves `v0.4.0`; run
again after `v0.5.0`, it reports the same of the assets and of `pins.json`, and that the site serves `v0.5.0`,
as it must. `pins.json` is the first to name both editions, `README_SHA256`, and `LEAN_TACTICS_SHA256` with what
the tactics file was counted with: the change to `tools/release-pins.py` noted under `v0.3.0` has now been run
by a release.

**`v0.5.0`, 2026.12.03.** MINOR: T2 and F9 added, `GRH_COMMIT` unchanged, `LEAN_REFS_SHA256` new. R1 has one
check more, against `lean-refs.json`, which the table above counts as MAJOR; before 1.0 it took a MINOR, and the
tag message says so. Cut from `1ba6aaa`, the merge of pull request 14: an annotated tag, signed and pushed by
the custodian, its signature good. `release.yml` ran once (run 47146624649) and every job passed on its first
run. The release has 23 assets, the twenty-one SVGs, `pins.json` and `SHA256SUMS`. `verify-release.py v0.5.0`
reports that the 21 assets match the tree at the tag, that `pins.json` names `v0.5.0`, and that the site serves
`v0.5.0`; `pins.json` is the workflow's own and is not compared with the tree. It records both derived files,
`LEAN_TACTICS_SHA256` and `LEAN_REFS_SHA256`, the second with the commit, toolchain, Mathlib commit and Lean
script it was read with. The build of the proof that `lean-refs.json` was read from is not an asset of the
release and is kept nowhere public; the release run did not repeat it. Not tested, as for `v0.1.0`: that a tag
that is unannotated, off `main` or not the custodian's is refused.

**`v0.6.0`, 2026.12.03.** MINOR: no poster added or removed, `GRH_COMMIT` and the three hashes unchanged; F2 reads
`diagrams/src/papers.toml`, is checked against it, and links 185 of its 228 citations to the works they cite. By
the pin, the posters and every `EXPECTED` and `PATH` alone it would have been a PATCH, and `release-facts.py`
suggested one; a check added to a poster took a MINOR, as R1's did in `v0.5.0`, and the tag message says so.
Cut from `31eb54e`, the merge of pull request 18: an annotated tag, signed and pushed by the custodian, its
signature good. `release.yml` ran once (run 47154910502) and every job passed on its first run. The release has
23 assets, the twenty-one SVGs, `pins.json` and `SHA256SUMS`. `verify-release.py v0.6.0` reports that the 21
assets match the tree at the tag, that `pins.json` names `v0.6.0`, and that the site serves `v0.6.0`;
`pins.json` is the workflow's own and is not compared with the tree. `papers.toml` has no pin of its own and
`pins.json` does not name it: it is a file of this repository at the tagged commit, which `pins.json` gives.
Twenty of the posters are byte for byte the files of `v0.5.0`. Not settled: `NOTICE` does not say which licence
`papers.toml` is under. Not tested, as for `v0.1.0`: that a tag that is unannotated, off `main` or not the
custodian's is refused.

**`v0.7.0`, 2026.12.03.** MINOR: R11 and F10 added, `GRH_COMMIT` unchanged, `LEAN_REFS_SHA256` moved to
`ac183d9c369c` with nanoda's verdict on the export. F9 has one check more, `CHECKED`, which took a MINOR before
1.0 as R1's and F2's did; the tag message says so. Cut from `b9f6e5a`, the merge of pull request 22: an
annotated tag, signed and pushed by the custodian, its signature good. `release.yml` ran once (run 47163726391)
and every job passed on its first run. The release has 25 assets, the twenty-three SVGs, `pins.json` and
`SHA256SUMS`. `verify-release.py v0.7.0` reports that the 23 assets match the tree at the tag, that `pins.json`
names `v0.7.0`, and that the site serves `v0.7.0`; `pins.json` is the workflow's own and is not compared with
the tree. It records `LEAN_REFS_SHA256` with what the file was read with, nanoda's commit `7aa17cf6d5` among it.
Of the twenty-one posters of `v0.6.0`, R1 and F5 are byte for byte the same, F9 differs in its text, and the
other eighteen in links to R11 only. The checker's run and the build it rests on are not assets of the release
and are kept nowhere public; the release run repeated neither. `NOTICE` at this tag says that `papers.toml` is
under CC BY 4.0, which was not settled at `v0.6.0`. Not tested, by decision ("Open", 6): that a tag that is
unannotated, off `main` or not the custodian's is refused.

### Phase 4: the other folders from the inside

R3 is one folder of eight. `topic.py` draws any folder from a few lines: its `EXPECTED` imports and its `OUTSIDE`
files. The seven others, with their sizes:

| Folder | Files | Lines of code |
|---|---|---|
| `New/Derivatives` | 23 | 7,669 |
| `New/UpperBound` | 55 | 21,744 |
| `New/Spanning` | 91 | 39,368 |
| `New/Determinant` | 33 | 13,759 |
| `New/OneLift` | 24 | 10,681 |
| `New/Congruences` | 53 | 22,283 |
| `New/Appendix` | 9 | 3,328 |

Derivatives, OneLift, Determinant and Appendix are poster-sized as they are. UpperBound, Congruences and
Spanning are not: 91 full cards with their imports would be taller than any poster of riemann-diagrams. They need
a decision first: one poster for each section of `CONTENTS.md` (Spanning has seven), or one card for each section
with the files listed inside. Then the subjects of `Lib`, the same way, where a reader wants one.

**The four small folders built 2026.12.03 as R4 to R7** (commit `0a2db5d`): R4
`New/Derivatives` (23 files, 28 `import` lines between them, 20 files imported from outside), R5
`New/Determinant` (33, 43, 38), R6 `New/OneLift` (24, 29, 28) and R7 `New/Appendix` (9, 9, 7). The ids follow
the guide's order of the four; the three large folders take the next ones. Each module records `EXPECTED` and
`OUTSIDE` and nothing else: `topic.folder_poster` fills the title from the guide's title of the topic and the
subtitle from the guide's sections and from the files outside the folder that import it, counted by folder. So
no sentence on these posters says what a folder does in this repository's words. `topic.FOLDER_POSTER` says
which poster draws which folder; a module whose id it does not give fails the build, and R2's card for a folder
links to its poster by it. `GRH_COMMIT` did not move.

Four posters of the last release changed in their links only, with every recorded value as it was: a file of
the four folders named on R2, R3, F2 or F3 now opens its card on R4 to R7 and no longer the file in the
proof's repository; R2's four cards for these folders link to the posters' headers; and F3's note on where a
name links was reworded. `check-expectations.py` reports 14 modules and 58 expectations under 46 names, all
literals; `determinism.py` 15 files byte-identical over two rounds; `check-links.py` 2,786 links, 1,710 to the
source at its pin, 563 within a poster and 513 to another poster's card. The four were looked at in both
themes, rendered with Chrome, in whole and in parts at zoom; no arrow was seen to cross a card. Not checked: a
link opened in a browser.

**The three large folders built 2026.12.03 as R8 to R10**, section by section ("Open", 3, decided for section
cards): R8 `New/UpperBound` (55 files in 6 sections, 20 `import` lines between sections, 54 files imported
from outside), R9 `New/Spanning` (91 in 7, 48, 54) and R10 `New/Congruences` (53 in 6, 19, 44). A card is a
section of the guide, with the title and lines of code of every file in it and counts of `import` lines in its
footer. The sections are not layers: 3 pairs of R8's sections, 6 of R9's and 3 of R10's import each other
both ways. So each poster draws a table of the imports between sections, as R2 does for the folders. Each module records `FILES` (the sections with their files), `IMPORTS` and `OUTSIDE`;
`topic.section_poster` reads the rest, and fails unless each section is one subfolder or file the guide names
and holds the files `CONTENTS.md` puts in it. What is lost against R3 to R7: a file of these three folders has
no card, so no head, no signature and no arrow of its own; its path links to the proof's repository. With these
three every folder of the argument has a poster. The subjects of `Lib` are drawn on R11 (Phase 7).

### Phase 5: the references Lean records

Every arrow on R1 is a reading of text: one declaration's source names another. Lean records the real references
in the compiled files, and an export of the five theorems with all they depend on gives them
(`lake env leanexport Main -- …`, in the proof's `README.md`). Neither is published; a build takes one to two
hours on 12 cores with 24 GB of memory. With the references, R1's arrows can be checked, a poster can say which
declarations the five theorems use and which of the "several hundred" they do not (the README's words), and the
weight of each file can be counted in declarations used, not lines. The plugin's `extracting-lean-deps` is the
method; it needs a published export or a build cache, so the first step is to ask upstream for one or build it.

**Built 2026.12.03: the derived file, R1's check, T2 and F9.** The proof was built here at `GRH_COMMIT`
72fead102f with Lean v4.35.0 and Mathlib at 56a005855e, Mathlib's compiled files from its cache: `lake build`
ran 9,852 jobs in 70 minutes on 12 cores and ended without an error. `tools/lean-refs.lean`, run in that build,
imports the 803 compiled modules and prints what each of their 64,456 constants refers to and the axioms each
theorem of `Main.lean` reaches; `tools/lean-refs.py` checks the build against `tools/meta-lean-refs.json` (the
commit, no `.lean` file changed, the toolchain, Mathlib's commit, the Lean script's hash, and that `lake build
--no-build` finds nothing to do), joins the reader's declarations to the constants, and writes
`diagrams/src/lean-refs.json`, 274 kB, pinned by `LEAN_REFS_SHA256`. Run twice on the same raw output, with
`PYTHONHASHSEED` 0 and 1, it gives the same bytes. The export the README describes was also made in that build,
with lean4export 3.1.0 (its commit `5a9a355dc6`, built with the same toolchain): 4.5 GB in 17 minutes. The tool
reads the names it declares and records where they and its own walk differ. What the file says:

- Each of the five theorems reaches `Classical.choice`, `Quot.sound` and `propext` and no other axiom, through
  219,964 to 219,975 constants, the library's included. Lean's `#print axioms`, run by the proof's
  `scripts/PrintAxioms.lean` in the same build, gives the same three, and so does the README.
- 23,228 of the 23,243 declarations the reader finds are joined to a compiled constant of the same file, 72 of
  them by the name as written alone. The 15 not joined are where the reader misreads a name (`class abbrev`,
  `class inductive`, a name written with universe names, two instances without a name).
- A walk from the five theorems reaches 49,823 of the 64,456 constants and 22,706 of the 23,228 declarations.
  522 declarations are not used; the README says "several hundred". 567 of the 803 files have none, and one
  file, `New/Spanning/RemainingTerms/Denominators`, has no constant the walk reaches.
- The export declares 222,117 names, the same three axioms among them. 50,283 are constants of the proof: all
  49,823 the walk reaches, and 460 recursors, which an export writes with every inductive type. No constant the
  walk reaches is missing from it.
- R1's 24 arrows, read from the source text, are exactly the references recorded among its 25 declarations.
- The longest chain of declarations from `riemannHypothesis` has 109, from `New.FinPlace`.

`read_refs` in `diagrams/src/grh.py` checks the file at every build of the posters: its hash, its commit, the
toolchain and Mathlib commit against the proof's files, the hash of the `.lean` files it was built from against
the checkout's, its files and counts against the reader's, and every declaration it names against the source. R1
now fails unless its arrows are also the recorded references. **T2**, the longest chain of declarations, records
`PATH`, 109 names. **F9**, what the five theorems use, records `COUNTS`, `AXIOMS` and `EXPORT` (two new names in
`expected_names`), `BY_FOLDER` and `TOP`. `check-expectations.py` reports 21 modules and 81 expectations under
48 names; `check-links.py` 5,061 links; `determinism.py` 22 files.

Not done, and said on the posters: of the export only the declared names were read; it was not given to an
independent checker, and Comparator was not run; which constant refers to which cannot be checked by the generator; the weight of a file is given as declarations used and not used (`by_file`), and no
poster yet draws it file by file; the compact edition was not built. `tools/release-pins.py` records the file
and its meta file in a release's `pins.json`.

### Phase 6: other frames

- **The two editions.** `grh/` against `grh-compact/`: the same five theorems, the folders of each, where the
  compact edition names Theorems A, B and C differently (`Data.short_forms`, `Data.enough_forms`,
  `Data.integral_forms_long`), and what each folder's size becomes.

  **Built 2026.11.29 as F4** (commit `609f033`). The reader gained `load_compact`
  (`grh.py`): the compact edition's Lean files by the same rules, and what its `README.md` and `GUIDE.md` say. The
  build checks 11 recorded values (`SAID`, `FILES`, `N_PATHS`, `SIZES`, `COMPACT`, `LIB_ONLY`, `SERVES`,
  `SHARED`, `SHARED_LIB`, `N_SHARED`, `STEPS`), that each edition's counts of lines round to its README's, and
  that the theorems of the two `Main.lean` are the same text. `check-expectations.py` now reports 8 modules and
  41 expectations under 40 names, all literals; `determinism.py` the 9 files byte-identical over two rounds;
  `check-links.py` 1,939 links, 1,450 to the source at its pin, 252 to another poster's card and 237 within a
  poster. F4 was looked at in both themes, rendered with Chrome. CI's sparse checkout now takes `grh-compact/`
  as well, and `tools/check-pin.py` counts changed files under it; neither has run since. What the reading found
  that this entry did not foresee:

  - `Statements.lean` has the same bytes in both editions and `Main.lean` the same code with other comments; 9
    of the 17 files compared have the same bytes. Of the 74 paths under `src` that both editions have, no other
    file is the same.
  - The compact edition is not bare: 792 of its 794 files have a `/-! … -/` comment, none with a title, and 6,149
    of its 10,386 declarations have a docstring. Counted here it has 76,149 lines of code, the readable edition
    299,902; both round to the READMEs' numbers.
  - Only Theorem A is named differently: two declarations in the readable edition
    (`span_short_integralRamified_eq_top`, `indexLe_normalizedPoincare`), one in the compact
    (`Data.short_forms`). B and C have the same names but for the namespace `New`, which the compact edition does
    not declare in. The one-sided bound is `eventually_primeRemainder_le_rpow` in one and
    `eventually_primeError_le_rpow` in the other.
  - The folders of `New` do not correspond: 8 against 21. The compact guide groups its folders by the theorem
    each mainly serves, and F4 draws that grouping. The only bridge computed is names: 4,922 compact declarations
    have a name the readable edition declares, 688 of them with the same signature text. Whether any two state
    the same is not compared, and the compact README says some steps of the readable edition use other arguments.
  - `Lib` has the same 16 subjects in both. `Lib/Cohomology` and `Lib/PadicComparison` share almost no names
    with their readable namesakes (3 of 719 and 1 of 276 declarations).
- **How the proof is written.** Not in the first plan: the plugin gained `reading-tactics` with its version
  0.5.0. The tactic steps of the source, by family and word, and where in the tree they are.

  **Built 2026.12.03 as F5 and F6** (commit `4501e09`), after riemann-diagrams' F11 and F12. `tools/tactics.py` writes
  `diagrams/src/lean-tactics.json` (135 kB of summaries) from every `.lean` file of both editions with the
  plugin's `count-tactics.py`, rule 2, and `tools/tactic-families.toml`, the plugin's families with 58 words
  added; `tools/meta-tactics.json` records the commit, the rule and the two hashes. The count takes 5 seconds,
  and a second run gave the same bytes. The posters read the file and not the source because the script is the
  plugin's, which CI does not have. The build checks `LEAN_TACTICS_SHA256`, the file's commit against the pin,
  the hash of the `.lean` files of each edition against the hash the file records, and its folders against the
  reader's; F5 records `TOTALS`, `COUNTS`, `TOP` and `FINDINGS` for both editions, F6 `COUNTS`, `HISTOGRAM`,
  `LONGEST`, `NAMED` and `ABSENT`. `check-expectations.py` reports 10 modules and 50 expectations under 46
  names, all literals; `determinism.py` 11 files byte-identical over two rounds; `check-links.py` 2,101 links,
  1,561 to the source at its pin, 303 to another poster's card and 237 within a poster. Both posters were looked
  at in both themes, rendered with Chrome. What the reading found:

  - The readable edition has 152,624 steps in 16,882 declarations with a tactic block, of 23,844 declarations
    in 805 files. Structure, simp and rewriting hold 88.1% of them. 478 steps (0.3%) are under 265 words no
    family holds, most of them structure fields the rule misreads.
  - There are five `sorry` in each edition, all in `Challenge.lean`, and no search left in. No file under `src`
    holds the word. Whether the theorems' terms rest on `sorryAx` is Lean's to say after a build; not checked.
  - The compact edition is written differently: 52,600 steps, its largest family simp (34.0%) where the
    readable edition's is structure (56.3%), with `grind`, `aesop`, `simp_all` and `<;>` far more frequent.
    3.7% of its steps are under words no family holds, mostly names the rule takes for steps, so its counts
    are less exact.
  - `New` holds 40.0% of the readable edition's steps and `Lib` 59.9%; `New/Spanning` alone 13.6%. Half of the
    declarations with a tactic block have fewer than 8 steps; the longest has 88.
  - The 15 declarations of the last step hold 197 steps. Six are terms, the five theorems of `Main.lean` among
    them.
  - Not checked: the 58 added words against a Lean toolchain or a Mathlib checkout, so no poster says where a
    tactic comes from; the counting script beyond three declarations counted by eye (`New.grh`, 28 steps;
    `New.Data.indexLe_normalizedPoincare`, 2; `New.Data.enough_forms`, none); a link opened in a browser. CI has
    not run with the new file when this was written; it has since (Phase 3, `v0.3.0`).
- **What is adapted from Mathlib.** `ATTRIBUTION.md` lists each declaration that adapts one of Mathlib's, with the
  Mathlib file: by folder here and by area there.

  **Built 2026.12.03 as F8.** The reader gained `_read_attribution` (`grh.py`): both tables of the document,
  strictly, and the two Mathlib commits its opening names. The build checks `COUNTS` (126 rows, 95 files of the
  proof, 116 Mathlib files, 116 rows of the second table, whose files must be the first table's), `BY_FOLDER`,
  `TOP` (the rows by directory of `Mathlib/`) and `UNRESOLVED`. What the reading found: 113 of the 126
  declarations are in `Lib`; 123 are found in their files by name, and the three that are not are two instances
  without a name and one `class abbrev`, a keyword the reader does not take a declaration from;
  `lakefile.toml` pins Mathlib at the first of the document's two commits. Not checked: any file of Mathlib, so
  neither that a Mathlib name exists nor that a declaration adapts it; no Mathlib file is linked, since the
  posters link only to the proof's repository at its pin.
- **The results.** `INDEX.md`'s 81 steps of the argument and 235 known results, each with its file and its
  related work: the proof organised by what the documents class as known and as its own.

  **Built 2026.12.03 as F7.** The reader now also parses the document's table "General lemmas" (45 files). The
  build checks `COUNTS` (81, 235, 45), `BY_FOLDER`, `FILES` and `TOP`, and that the document's opening still
  calls its sorting a working classification. What the reading found: 24 of the 81 steps have their file in
  `Lib` and 8 of the 235 known results have theirs outside it; 67 steps give related work and 178 known results
  give sources; the three tables name 659 of the 803 files between them, and 144 files are in none, 137 of
  those in the folders of the argument. Not checked: any result against a source. The poster draws the
  document's sorting and does not say what is new.

  With R8 to R10, F7 and F8: `check-expectations.py` reports 19 modules and 75 expectations under 46 names, all
  literals; `determinism.py` 20 files byte-identical over two rounds; `check-links.py` 4,317 links, 2,707 to
  the source at its pin, 913 within a poster and 697 to another poster's card. The five were looked at in both
  themes, rendered with Chrome. F1, F3, F6 and R2 change in their links, and R4 to R7 in one sentence of their
  subtitles, which now names R8 to R10; every recorded value of the earlier posters is as it was. Not checked:
  a link opened in a browser.
- **Depth as geometry.** Every file on one figure, by the length of the chain of imports below it and by folder,
  with T1 drawn through.

  **Built 2026.11.27 as F3**, after riemann-diagrams' F6 (commit `05467d4`). Not as planned: the rings are the breadth-first distance from `Main`, F6's measure, and not the
  length of the chain below a file. That length runs to 53, and 54 rings leave no room for a name; the distance
  runs to 21. So T1's chain, which is the longest and not a shortest one, does not step outward ring by ring but
  doubles back through rings 0 to 12, and a second chain is drawn that does step outward, to the one file in
  ring 21. The build checks the histogram (`DEPTHS`), that `Main` reaches every file (`UNREACHED`, none) and that
  chain (`FARTHEST`). The poster is 4200 pixels wide, since 803 names need rings that wide: at 3400 the sectors
  need about 1.26 of the circle, at 4200 about 0.86. `check-expectations.py` now reports 7 modules and 30
  expectations under 29 names; `check-links.py` 1,768 links.
- **A trace of declarations.** T1 follows files. A chain from `riemannHypothesis` down through the declarations
  one's text names needs name resolution across files that R1 does only for unique names; it waits on Phase 5.
  **Built 2026.12.03 as T2**, from the references of Phase 5 and not from text: 109 declarations in 21 files.
  At 96 of its 108 steps the text of the later declaration also names the earlier one.
- **Links to the papers.** F2 links no citation. `REFERENCES.md` gives citations as text, some as a name and a
  year. The plugin's `linking-papers` finds stable links; here it would first need a list of works, which the
  document does not hold.
  **Built 2026.12.03**: `diagrams/src/papers.toml`, keyed by the citation's text, since the document has no ids.
  Of the 228 rows (225 distinct citations), 185 link to a work and 43 do not. By how the address was found: 117
  rows by Crossref's match on title, author and year, each DOI checked against its own record; 39 by zbMATH
  Open's record; 10 where the row gives authors and a year, or a journal and volume, and no title, and zbMATH
  Open holds exactly one record with them; 4 by the arXiv number the row gives; 15 by hand (SGA, the Stacks
  project, the DLMF, Bourbaki's Algebra, and two rows of Jantzen 2003 that another row names by title). Of the
  43 without a link, 31 name no single work (no title, several works, notes, or authors and a year that several
  records share) and 12 were not found; each entry says which. Where Crossref holds a first printing and a
  reprint, the first printing is taken; where its match was a review or another volume, zbMATH's record.
  Only a citation's title, an author's surname and its year were sent to the two services. All 128 addresses
  that are not on zbmath.org answered a request; the 26 on zbmath.org refuse an automated one, and their records
  were read by id through zbMATH Open's interface. The reader fails unless the file and the table have the same
  citations, and F2 records `LINKS`; `check-links.py` allows the seven hosts of `PAPER_HOSTS` and reports 205
  links out, a citation that wraps being a link on each line. F2 gained a column, "Link found by", so that a row with a link can be told from one without.
  Not done: no cited work was opened, so that an address holds the passage a file cites is not checked; the
  citations of the 122 files outside the document's table are not linked; and a build does not ask whether an
  address still answers.

### Phase 7: what is left to draw and to check

Planned 2026.12.03, after `v0.6.0`. The first two entries are built; the third is done for one checker of three.

- **The subjects of `Lib`, from the inside.** Phase 4 drew the eight folders of the argument; the 495 files of
  `Lib` are on R2 as sixteen subjects with counts, and on no poster by file. `CONTENTS.md` gives each subject a
  title and sections, as it does the folders of `New`, so `topic.py` can draw them: file by file where a subject
  is small (`Lib/Cyclotomic`, 5 files; `Lib/Analytic`, 10; `Lib/GLn` and `Lib/LocalGL`, 13 each; `Lib/CM`, 16;
  `Lib/PadicComparison`, 18), section by section where it is large (`Lib/General`, 68 files in 8 sections;
  `Lib/Weil`, 59 in 8; `Lib/Adelic`, 54 in 9; `Lib/Shimura`, 43 in 12; `Lib/ClassField`, 42 in 10;
  `Lib/DiscreteSeries`, 40 in 9). `Lib/Base` and `Lib/Speed` are one file each and need none. Each poster would
  record what R3 to R10 record: `EXPECTED` and `OUTSIDE`, or `FILES`, `IMPORTS` and `OUTSIDE`. To decide first:
  sixteen posters, which nearly doubles the set, or one poster for `Lib` that draws its sixteen subjects as R8
  draws sections, with a table of the imports between them, and file posters only for the largest. `GUIDE.md`'s
  table of topics covers `New` alone, so a subject's title and sections come from `CONTENTS.md`, and the check
  that a section is one the guide names does not carry over. What it would not show: what a file of `Lib` proves
  beyond its head, or whether a result is known, which is `INDEX.md`'s classification (F7).
  **Built 2026.12.03 as R11, one poster for `Lib`** (the custodian's choice between the two): a card for each
  of the 16 subjects with its sections and the title and lines of code of each of its files, 493 in all, in
  `CONTENTS.md`'s order, the cards filling three columns; a table of the `import` lines between the subjects
  and the two files at the top, `Lib/Speed` and `Lib/Base`; and a table of the lines by which the folders of
  the argument enter `Lib`. Of the 999 `import` lines between files of `Lib`, 537 stay inside a subject and 462
  cross; 37 pairs of subjects import each other both ways, so a table is drawn and no arrows; 208 lines of
  files outside `Lib` name a file of it, most of them `Lib/General` (49), `Lib/Weil` (34) and
  `Lib/DiscreteSeries` (26); one subject, `Lib/PadicComparison`, is imported by no file outside `Lib`. The
  module records `FILES`, `IMPORTS`, `OUTSIDE` (none) and `LIB_IMPORTS`, and fails unless the README still says
  that `Lib` imports nothing from `src/New`. No file poster for a single subject is drawn; one can be added
  with `topic.py` where a subject turns out to matter. A code run that names a subject's folder now opens its
  card on R11.
- **The weight of a file, in declarations used.** `lean-refs.json` already holds, for each of the 803 files, its
  compiled constants, its declarations joined to one, and how many of each the five theorems use (`by_file`); F9
  draws it by folder and for the twelve files with the most unused. A poster would draw every file: beside its
  lines of code, the declarations it declares and those used, so that a file's size and its share in the proof
  can be told apart. The frame could be F3's wheel with a sector's mark scaled by declarations used, or a table
  by folder in `CONTENTS.md`'s order. No new build is needed; it would record the totals and a top list, and
  fail with F9 when `LEAN_REFS_SHA256` moves. What it would not show: how much a declaration is used, only
  whether; a count of references to each declaration would need `tools/lean-refs.py` to write one more summary.
  **Built 2026.12.03 as F10**, as tables and not on F3's wheel: a wheel shows where a file is, and the two
  measures are to be read as numbers. Band 1 gives each folder's share of the 299,902 lines of code and of the
  22,706 declarations used, with the 14 files that have the most declarations used and the 14 with the most
  lines; one file, `New/OneLift/FalseLifts/BottomOfTower`, is in both lists. Band 2 lists all 803 files by
  folder in `CONTENTS.md`'s order with lines, declarations joined and declarations not used. `Lib` holds 59.2%
  of the lines and 61.0% of the declarations used. The module records `TOTALS`, `BY_FOLDER` and `TOP`, and
  fails unless the files of `lean-refs.json` are those of `CONTENTS.md` with `Statements` and `Main`. No new
  build and no change to `lean-refs.json`. What it does not show is as planned: whether a declaration is used,
  not how much.
- **Independent checking.** The proof's README says an export of the five theorems is accepted by the checkers
  nanoda, con-leche and con-ron, and that Comparator, run on `Challenge.lean` and `Main.lean`, accepted the
  proofs. Neither was repeated here: of the export (4.5 GB, sha256 `a28b40e7e90a`, which `lean-refs.json`
  records) only the declared names were read. The step would be to give that export to at least one checker and
  record its verdict as `lean-refs.json` records the export: the checker, its version, the export's hash, and
  what it said, read by F9, which would then say "checked by" where it now says "not given to". To find out
  first: what each checker needs in memory and time for 222,117 declarations, and whether this machine (24 GB)
  can run one; the README says Comparator needs 64 GB and a few hours on Linux with a stand-in for its sandbox,
  which this machine cannot give. If none can run here the entry stays open and the posters go on saying so. A
  checker's verdict would say that the kernel's rules accept the terms, not that the statements say what the
  mathematics means.
  **Done in part 2026.12.03: nanoda.** `nanoda_lib` 0.4.33 (commit `7aa17cf6d5`, built with cargo 1.98.1) was
  given the export with a configuration that permits `propext`, `Classical.choice` and `Quot.sound` and makes
  any other axiom an error, with its Nat and String extensions on and 8 threads. It printed "Checked 222117
  declarations with no typechecker errors, 1 pretty printer errors: Unable to print axioms": every declaration
  of the export checked, and one message of its printer, which is not a check. The run took 142 seconds and
  10.7 GB at its peak, so memory was no obstacle. The custodian made the run; `tools/lean-refs.py` now takes
  `--nanoda`, the folder of the run, and records the verdict in `lean-refs.json` (`checked`), stopping unless
  the log says no typechecker error, the count is the export's, the configuration names the export, and the
  checkout is at the commit `tools/meta-lean-refs.json` records. F9 records `CHECKED`, a new name in
  `expected_names`, and says "given to nanoda" where it said "not given to". What ties the log to the export's
  bytes is the configuration's path and the count, not a hash: nanoda prints none. Still open: con-leche and
  con-ron, which the Lean reference lists as kernels of the Lean FRO, in Lean and in Rust, and whose
  repositories were not looked up; and Comparator, which this machine cannot run.

## Risks

- **The reading of names is not Lean's.** A name written in one file may mean a declaration the reader takes for
  another when `open` or a local notation is in play. R1 guards against the case it can see (a last component
  shared by two declarations fails the build) and, since Phase 5, fails unless its arrows are the references a
  build recorded. The other posters that read names from text (F1, F4, F8) have no such check.
- **The build cannot be repeated in CI.** `lean-refs.json` needs an hour or two of building and 8 GB, so CI reads
  the file and checks it against the source. A pin move means building again before R1, T2, F9 and F10 can be drawn.
- **The upstream is not maintained.** Its README says so. The pin may never need to move, and then the checks
  that guard a move are never exercised. If it does move, the documents may be regenerated wholesale, and a
  poster's expectations with them. Nothing in the build notices a move; `sources.yml` asks daily (Phase 2),
  while its schedule is on.
- **A link can go stale or be wrong.** F2's addresses were found by title, author and year, not by reading the
  work; DOIs are stable, and a zbMATH record or an arXiv page nearly so, but nothing at a build asks. A wrong
  link is fixed in `src/papers.toml` and goes out with the next release.
- **A file card says little about a long file.** A head's opening and the last theorem's signature stand for
  hundreds of lines. The cards say what they show; a reader who wants the file follows the link.
- **Size.** T1 has 54 cards, F2 a table of 228 rows. The posters of Phase 4 are larger.

## Open

1. **The failing half of CI.** Phase 2 is done when a branch that moves the pin without regenerating has been
   seen to fail, as riemann-diagrams tested its workflow on a throwaway branch. Seen 2026.12.03 (Phase 2), as far
   as a repository of one commit allows: a stale poster and a failing check each fail the workflow.
5. **The repository is public**, since 2026.11.27, at the custodian's word, after `v0.1.0`. Before the change
   the history was read for what it would show: the commit emails are the ones riemann-diagrams' public history
   already carries, and no committed file at any commit holds a local path, a token or a key. The links the
   site's index makes to the tree and to the release page now open for any reader. `github-settings` was run
   again: private vulnerability reporting and the approval of fork pull requests, both refused before, are set,
   and secret scanning with push protection is on, as on riemann-diagrams. Scanning for generic patterns still
   reads back disabled, there as here. Nothing is left open under this item.
2. **Whether upstream wants to hear of it.** The posters check the proof's documents against its files and found
   them in agreement everywhere they looked. That is worth a note to the authors, and so would be any
   disagreement a later poster finds. **Decided 2026.12.03, the custodian's choice: nothing is sent upstream.**
   What was found is written down here instead, in `FINDINGS.md`, a derived document: each line names the poster
   and the recorded value it rests on, and it is read again when the pin moves or a poster's record changes.
3. **The large folders** (Phase 4): decided 2026.12.03 for section cards, one poster a folder; built as R8 to R10.
4. **A build or an export** (Phase 5): decided 2026.12.03 for a build made here (Decisions, 9); done.
6. **The refusal of a bad tag is a stated gap.** No tag that is unannotated, off `main` or not the custodian's
   has been pushed to see `release.yml` refuse it. Decided 2026.12.03 to leave it untested: a bad tag that got
   through could not be removed under the tag ruleset, and a published tag is never touched. The done notes of
   Phase 3 say "not tested" for this reason.
7. **The licence of `papers.toml`.** Decided 2026.12.03: CC BY 4.0, as the documentation, though the file is
   under `diagrams/src/`; `NOTICE` says so. `v0.6.0` was tagged before `NOTICE` said it.
