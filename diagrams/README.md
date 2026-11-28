# Diagrams of the Lean proof of the Generalized Riemann Hypothesis for Dirichlet L-functions

Seven generated SVG posters of the proof in [lsernau/grh-lean](https://github.com/lsernau/grh-lean). They have
clickable links, adapt to light and dark, and are meant to be opened on their own and zoomed.

Nothing here builds the Lean source. The posters are read from the proof's repository at one pinned commit: the
803 Lean files of its readable edition, as text, and the five documents beside them.

## The posters

**Start here.**
- [R2](R2-topics-2026.11.27.svg) for orientation
- [R1](R1-main-theorems-2026.11.27.svg) for what is claimed and how the last step goes
- [F1](F1-glossary-2026.11.27.svg) for a word the other posters use
- [F3](F3-depth-2026.11.27.svg) for every file on one page

Three families.

- Read the proof at one level each: [R1](R1-main-theorems-2026.11.27.svg), [R2](R2-topics-2026.11.27.svg),
  [R3](R3-reduction-2026.11.27.svg)
- Follow one chain: [T1](T1-trace-deepest-2026.11.27.svg), the longest chain of imports
- View from another frame of reference: [F1](F1-glossary-2026.11.27.svg), the vocabulary;
  [F2](F2-literature-2026.11.27.svg), the citations; [F3](F3-depth-2026.11.27.svg), depth as geometry

[![The proof, topic by topic](R2-topics-2026.11.27.svg)](R2-topics-2026.11.27.svg)

| Id | Poster | What it shows |
|---|---|---|
| R1 | [`Main.lean`, theorem by theorem](R1-main-theorems-2026.11.27.svg) | The five theorems of `Main.lean`, the four definitions of `Statements.lean`, and the last step of the proof: the 10 declarations `INDEX.md` names in its table "The last step", the 9 of `New/Reduction/OneSidedBound`, `New.eventually_exists_data`, and the two lemmas of `New/Main`. Each card has the declaration's signature, its docstring, and `INDEX.md`'s sentence on it. An arrow from A to B: the source text of B names A. A reference band has the table of the five theorems, what the diagram read for itself, and the README's section "Checks", quoted. |
| R2 | [The proof, topic by topic](R2-topics-2026.11.27.svg) | The eight folders of the argument as cards, in the guide's order: the sections of each as `CONTENTS.md` lists them, with files and lines of code, and the folders it imports and is imported by. A table of the `import` lines between the folders, a card setting two sentences of the proof's documents beside what the import lines say, and a table of the 16 subjects of `Lib` with the folders that import each. |
| R3 | [The theorem and its reduction, file by file](R3-reduction-2026.11.27.svg) | The 17 files of `New/Reduction` and `New/Main`, `Statements` and `Main`: each card has the file's title and the opening of its head, the signature of its last theorem, its imports and the kinds of its declarations. An arrow from A to B: B imports A; thin where other drawn imports imply it. A table of the 20 files outside the folder that the drawn files import. |
| T1 | [The longest chain of imports](T1-trace-deepest-2026.11.27.svg) | 54 files from `Lib/Speed` to `Main`, each importing the one before it, as short cards in reading order, coloured by folder, with a table of the chain by folder. |
| F1 | [The words of the proof](F1-glossary-2026.11.27.svg) | The 46 entries of `GUIDE.md`'s glossary as cards: the word, its meaning quoted in full, and each of the 79 Lean names the guide gives, with its kind, file and line in the source. The guide's tables of letters and of sizes, quoted whole, and a table of the folders that declare the names. |
| F2 | [The proof as literature](F2-literature-2026.11.27.svg) | The 228 citations of `REFERENCES.md`: a table by citing folder and by the four states of the repository's comparison, the ten files that cite the most, the citations that carry a year by decade, the whole table grouped by state, and the 122 files whose citations were not part of the check, by folder. |
| F3 | [Depth as geometry](F3-depth-2026.11.27.svg) | Every file on one wheel: rings by breadth-first distance from `Main` along the `import` lines, sectors by folder, each file a dot in its folder's colour with its name along the radius, linked to the file. The 54 files of T1's chain and a shortest chain of 22 files to the one file in ring 21 are traced through the rings. The one poster on which all 803 files fit one page; a table gives how far each folder lies from `Main`. It is 4200 pixels wide, where the others are 3400. |

## Where the content comes from

Everything is read at build time from a checkout of the proof's repository, by `src/grh.py`.

- **The Lean files** (`grh/src/**/*.lean`), as text. Comments are taken out first, block comments by their
  nesting. An `import` line gives an import. A declaration is a line that starts with `theorem`, `lemma`, `def`,
  `abbrev`, `structure`, `class`, `instance` or `inductive`, after attributes and modifiers; its full name is the
  `namespace` lines open around it and the name written; its signature is its text up to the first `:=`, `where`
  or `|` outside brackets; its docstring is the `/-- … -/` before it. The fields of a structure are the lines
  indented by two spaces after its `where`. A file's head is its first `/-! … -/` block: the title is its `#`
  line, and `## Relation to the literature` is one of its sections.
- **`GUIDE.md`**: the table of topics (R2), the glossary and the tables of letters and sizes (F1), and two
  sentences R1 and R2 quote.
- **`CONTENTS.md`**: every file with its title and its count of code lines, under its topic and section. It gives
  the posters their order.
- **`INDEX.md`**: the table "The last step" (R1) and the tables of steps and of known results (R2 counts them).
- **`REFERENCES.md`**: the table of citations, the counts it states, and its list of files (F2).
- **`README.md`** of the edition, `comparator.json`, `Challenge.lean`, `lean-toolchain`, `lakefile.toml`, and the
  `README.md` at the top of the repository (R1).

`TEXT.md` says, for every kind of text on a poster, whether it is quoted, computed or written here.

## What is checked

The reader (`src/grh.py`) fails, for every poster, if:

- the checkout is not at `GRH_COMMIT`;
- `CONTENTS.md` lists a file the tree does not have, or the tree a file under `New` or `Lib` it does not list;
- a file's count of code lines in `CONTENTS.md` is not the count made here, or its title there is not the title
  in the file's head;
- a table of `GUIDE.md`, `INDEX.md` or `REFERENCES.md` has other columns than expected, or a row with the wrong
  number of cells, or names a file the tree does not have;
- `Main.lean` has anything but one import and its theorems; `Statements.lean` imports anything but `Mathlib`, or
  holds anything but definitions of a `Prop`; `comparator.json` does not name the theorems of `Main.lean` in
  order; `Challenge.lean` does not state the same names with the same propositions;
- the edition's `README.md` no longer hashes to `README_SHA256`, so that R1's subtitle and band 5 are re-read
  against the new text.

Each poster then compares what the files give with what it records, in both directions:

| Poster | What must match | The recorded value |
|---|---|---|
| R1 | the declarations to draw: `INDEX.md`'s last step, the declarations of `New/Reduction/OneSidedBound` and `New/Main`, `New.eventually_exists_data`, the theorems of `Main.lean` | `PLACE` |
| R1 | the pairs (A, B) of drawn declarations where the text of B names A | `EXPECTED`, 24 pairs |
| R1 | the last component of each drawn name is the last component of no other declaration | checked, not recorded |
| R1 | the lines of code with the word `sorry`, and those that begin with `axiom` | `N_SORRY`, `N_AXIOM`, both 0 |
| R1 | `INDEX.md`'s counts of files and lines for `Lib` and the rest are the tree's | checked against the document |
| R2 | the `import` lines between folders, counted | `IMPORTS`, `LIB_IMPORTS` |
| R2 | the files nothing imports; the length of the longest chain of imports | `UNIMPORTED`, `N_CHAIN` |
| R2 | the two quoted sentences are still in `README.md` and `GUIDE.md` | `SAID_LIB`, `SAID_LAYERS` |
| R2 | `GUIDE.md`'s topics and their sections are `CONTENTS.md`'s; `README.md`'s counts of files are the tree's | checked against the documents |
| R3 | the `import` lines between the drawn files | `EXPECTED`, 19 pairs |
| R3 | the files outside the folder that the drawn files import | `OUTSIDE`, 20 files |
| T1 | the chain, computed from the import lines, and that none is longer | `PATH`, 54 files |
| F1 | the counts of words, Lean names, letters and sizes in the guide's tables | `N_WORDS`, `N_NAMES`, `N_LETTERS`, `N_SIZES` |
| F1 | the Lean names that are not exactly one declaration or field of the source | `UNRESOLVED`, none |
| F1 | the names by the folder that declares them | `WHERE` |
| F2 | the citations by state, and in all; the counts the document states are those of its table | `COUNTS`, `N_CITATIONS` |
| F2 | the files outside the check and those that give places; the document's own count of them | `N_UNCHECKED` |
| F2 | citations by folder and state; files outside the check by folder; the ten files that cite most; years by decade | `BY_FOLDER`, `UNCHECKED_BY_FOLDER`, `TOP`, `YEARS`, `N_NO_YEAR` |
| F3 | how many files are at each distance from `Main`; the files `Main` does not reach | `DEPTHS`, `UNREACHED`, none |
| F3 | the shortest chain from `Main` to the farthest file; every step of T1's chain is an import | `FARTHEST`, 22 files; T1's `PATH` |
| F3 | every sector's fullest rings fit the circle, and every sector's label fits inside the rim | checked, not recorded: the build fails and names the constant to change |

The generator then fails on any of these, for every poster: a character outside the embedded fonts; two texts
that overlap; a text off the canvas; a word wider than its table cell; two cards that overlap; an id drawn twice;
a link to a card no poster draws; a link out that is not to the proof's repository at the pinned commit; an anchor
that is not an XML name.

Three scripts of the `proof-posters` plugin check the set from outside (`CLAUDE.md` says where the plugin is):
`check-expectations.py`, that every module records its expectations as literals and reads them;
`determinism.py`, that two builds with different hash seeds give the same bytes; `check-links.py`, that every
link lands and every target is framed.

**What is not checked.** No Lean is built, so nothing here says that a declaration is proved, that a docstring
or a head says what its declaration says, or that a name in one declaration's text is the declaration Lean
would resolve it to. The meanings in the glossary and the states of the citations are the proof repository's,
quoted.

## Regenerating

```sh
uv run python diagrams/gen-diagrams.py          # all
uv run python diagrams/gen-diagrams.py R3       # one; exits 1 with a NOTE if its anchors moved: run again
```

Needs Python 3.12 or later and a checkout of lsernau/grh-lean at `GRH_COMMIT`, at `../grh-lean` or at
`GRH_LEAN`. The output is `diagrams/<ID>-<slug>-<date>.svg`, and `manifest.json`, the registry of the links
between posters: every poster's file, title, counts and anchors. The date is `DATE` in `src/lib.py`, the only
date in the output. Python 3.12.12 and 3.14.0 give the same bytes. The names on
F3's wheel are set along the radius and placed by a spacing rule of their own, since the library's overlap check
does not see rotated text.

## In CI

`.github/workflows/posters.yml` checks the proof out at the pin (sparse: `grh/` and the files at the top),
regenerates with Python 3.12, and fails on a `WARNING`, an `ERROR`, or a byte that differs from the committed
files. Its first run, on pull request 1, passed; it has not yet been seen to fail on a moved pin (`PLAN.md`,
Phase 2).

That check reads the proof at the pin, so it passes whatever the proof's repository does afterwards.
`.github/workflows/sources.yml` runs `python3 tools/check-pin.py` daily, which asks GitHub and needs no checkout.
It fails when the default branch of lsernau/grh-lean has a commit `GRH_COMMIT` does not have or no longer holds
the pin, when the pin names no commit there, or when `README_SHA256` is not the hash of the edition's `README.md`
at the pin. Its report lists the commits, counts the changed files that are where the posters read, and says
whether `README.md` differs at the branch's head, which is whether R1's subtitle and band 5 are to be re-read on
a move. It only reports: no pin moves and no poster changes until someone moves `GRH_COMMIT`. Its first run, by
hand on `main`, passed; it has not yet been seen to fail (`PLAN.md`, Phase 2).

## Files

| File | What it is |
|---|---|
| `gen-diagrams.py` | finds `src/d_*.py`, builds each, writes the SVGs and `manifest.json` |
| `manifest.json` | every poster's file, title, cards, arrows, anchors and link counts |
| `src/grh.py` | the reader: the pin, the Lean files as text, the documents' tables, names and imports |
| `src/lib.py` | the drawing library: the canvas, text measured with the fonts' own widths, tables, the themes, the links |
| `src/cards.py` | the card with its Lean panel, the arrow router of a grid, and the layering of a graph into rows |
| `src/topic.py` | a folder poster, from a folder's files and import lines (R3) |
| `src/d_f3_depth.py` | F3: the wheel, its rings, its sectors and the placing of the names; `DEPTHS`, `UNREACHED`, `FARTHEST` |
| `src/d_<id>_<slug>.py` | one module for each poster: `ID`, `SLUG`, its recorded expectations, `build()` |
| `src/metrics.py`, `src/fonts/` | the advance widths and the six embedded faces, written by `tools/build-fonts.py` |
| `TEXT.md`, `PAGE.md` | what on a poster is whose words; the grey of the light page |

## Fonts

Every poster embeds six faces of Noto Sans, Noto Sans Mono and Noto Sans Math, subset to the characters in `WANT`
(`tools/build-fonts.py`), and lays its text out with their advance widths (`src/metrics.py`), so that a browser
draws each line at the width it was measured at. The subset is riemann-diagrams' with 102 characters added, the
symbols this proof's signatures, docstrings and documents use; `ᗮ` is in none of the Noto faces and no poster
draws it. A character a poster draws that is not in the subset is a WARNING, and so a failure.

## Attribution

The Lean declarations and the documents quoted are lsernau/grh-lean's, Copyright 2026 Anthropic, PBC, Apache
License 2.0; `../NOTICE` says what is quoted and how. The fonts are The Noto Project Authors', SIL OFL 1.1
(`src/fonts/OFL.txt`). The drawing library is TOPAK's, by way of riemann-diagrams, Apache-2.0, same author as
this repository.
