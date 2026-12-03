# Diagrams of the Lean proof of the Generalized Riemann Hypothesis for Dirichlet L-functions

Twenty-three generated SVG posters of the proof in [lsernau/grh-lean](https://github.com/lsernau/grh-lean). They have
clickable links, adapt to light and dark, and are meant to be opened on their own and zoomed.

No Lean is built to draw a poster. The posters are read from the proof's repository at one pinned commit: the
803 Lean files of its readable edition, as text, and the six documents beside them; for F4, also the 794
Lean files of its compact edition and that edition's `README.md` and `GUIDE.md`; for F5 and F6, a file counted
from the Lean files of both editions, `src/lean-tactics.json`; and for R1, T2, F9 and F10, a file read once from a
build of the proof at the pin, `src/lean-refs.json`.

## The posters

**Start here.**
- [R2](R2-topics-2026.11.27.svg) for orientation
- [R1](R1-main-theorems-2026.11.27.svg) for what is claimed and how the last step goes
- [F1](F1-glossary-2026.11.27.svg) for a word the other posters use
- [F3](F3-depth-2026.11.27.svg) for every file on one page

Three families.

- Read the proof at one level each: [R1](R1-main-theorems-2026.11.27.svg), [R2](R2-topics-2026.11.27.svg),
  [R3](R3-reduction-2026.11.27.svg); and four more folders as R3 draws its own: [R4](R4-derivatives-2026.11.27.svg),
  [R5](R5-determinant-2026.11.27.svg), [R6](R6-one-lift-2026.11.27.svg), [R7](R7-appendix-2026.11.27.svg); and the three largest
  section by section: [R8](R8-upper-bound-2026.11.27.svg), [R9](R9-spanning-2026.11.27.svg), [R10](R10-congruences-2026.11.27.svg);
  and the background, `Lib`, subject by subject: [R11](R11-lib-2026.11.27.svg)
- Follow one chain: [T1](T1-trace-deepest-2026.11.27.svg), the longest chain of imports;
  [T2](T2-trace-declarations-2026.11.27.svg), the longest chain of declarations
- View from another frame of reference: [F1](F1-glossary-2026.11.27.svg), the vocabulary;
  [F2](F2-literature-2026.11.27.svg), the citations; [F3](F3-depth-2026.11.27.svg), depth as geometry;
  [F4](F4-editions-2026.11.27.svg), the two editions; [F5](F5-tactics-2026.11.27.svg) and
  [F6](F6-tactic-areas-2026.11.27.svg), the tactics the proof is written in and where they are;
  [F7](F7-results-2026.11.27.svg), the results; [F8](F8-mathlib-2026.11.27.svg), what is adapted from Mathlib;
  [F9](F9-used-2026.11.27.svg), what the five theorems use; [F10](F10-weight-2026.11.27.svg), the weight of
  every file

[![The proof, topic by topic](R2-topics-2026.11.27.svg)](R2-topics-2026.11.27.svg)

| Id | Poster | What it shows |
|---|---|---|
| R1 | [`Main.lean`, theorem by theorem](R1-main-theorems-2026.11.27.svg) | The five theorems of `Main.lean`, the four definitions of `Statements.lean`, and the last step of the proof: the 10 declarations `INDEX.md` names in its table "The last step", the 9 of `New/Reduction/OneSidedBound`, `New.eventually_exists_data`, and the two lemmas of `New/Main`. Each card has the declaration's signature, its docstring, and `INDEX.md`'s sentence on it. An arrow from A to B: the source text of B names A. A reference band has the table of the five theorems, what the diagram read for itself, and the README's section "Checks", quoted. |
| R2 | [The proof, topic by topic](R2-topics-2026.11.27.svg) | The eight folders of the argument as cards, in the guide's order: the sections of each as `CONTENTS.md` lists them, with files and lines of code, and the folders it imports and is imported by. A table of the `import` lines between the folders, a card setting two sentences of the proof's documents beside what the import lines say, and a table of the 16 subjects of `Lib` with the folders that import each. |
| R3 | [The theorem and its reduction, file by file](R3-reduction-2026.11.27.svg) | The 17 files of `New/Reduction` and `New/Main`, `Statements` and `Main`: each card has the file's title and the opening of its head, the signature of its last theorem, its imports and the kinds of its declarations. An arrow from A to B: B imports A; thin where other drawn imports imply it. A table of the 20 files outside the folder that the drawn files import. |
| R4 | [Derivatives of theta functions, file by file](R4-derivatives-2026.11.27.svg) | The 23 files of `New/Derivatives`, drawn as R3 draws `New/Reduction`: a card for each file, 28 arrows for the `import` lines between them, and a table of the 20 files outside the folder that they import. The title is the guide's title of the topic, and the subtitle gives the guide's sections and the folders that import the folder, counted. |
| R5 | [Lower bound: the determinant, file by file](R5-determinant-2026.11.27.svg) | The 33 files of `New/Determinant`, drawn as R3 draws `New/Reduction`: a card for each file, 43 arrows for the `import` lines between them, and a table of the 38 files outside the folder that they import. The title is the guide's title of the topic, and the subtitle gives the guide's sections and the folders that import the folder, counted. |
| R6 | [Lower bound: one lift, file by file](R6-one-lift-2026.11.27.svg) | The 24 files of `New/OneLift`, drawn as R3 draws `New/Reduction`: a card for each file, 29 arrows for the `import` lines between them, and a table of the 28 files outside the folder that they import. The title is the guide's title of the topic, and the subtitle gives the guide's sections and the folders that import the folder, counted. |
| R7 | [Supplement, file by file](R7-appendix-2026.11.27.svg) | The 9 files of `New/Appendix`, drawn as R3 draws `New/Reduction`: a card for each file, 9 arrows for the `import` lines between them, and a table of the 7 files outside the folder that they import. The title is the guide's title of the topic, and the subtitle gives the guide's sections and the folders that import the folder, counted. |
| R8 | [Upper bound: a composite lift, section by section](R8-upper-bound-2026.11.27.svg) | The 55 files of `New/UpperBound` in the 6 sections the guide gives the folder: a card for each section with the title and lines of code of every file in it; a table of the `import` lines between the sections, 20 in all; and a table of the 54 files outside the folder that its files import. |
| R9 | [Spanning: a second moment, section by section](R9-spanning-2026.11.27.svg) | The 91 files of `New/Spanning` in the 7 sections the guide gives the folder: a card for each section with the title and lines of code of every file in it; a table of the `import` lines between the sections, 48 in all; and a table of the 54 files outside the folder that its files import. |
| R10 | [Lower bound: congruences, section by section](R10-congruences-2026.11.27.svg) | The 53 files of `New/Congruences` in the 6 sections the guide gives the folder: a card for each section with the title and lines of code of every file in it; a table of the `import` lines between the sections, 19 in all; and a table of the 44 files outside the folder that its files import. |
| R11 | [`Lib`, subject by subject](R11-lib-2026.11.27.svg) | The 495 files of `Lib` in the 16 subjects `CONTENTS.md` gives them: a card for each subject with its sections and the title and lines of code of every file in it; a table of the `import` lines between the subjects and the two files at the top, 462 between subjects and 537 inside one; and a table of the 208 `import` lines by which the folders of the argument enter `Lib`. No file of `Lib` imports a file outside it. A file of `Lib` has no card of its own. |
| T1 | [The longest chain of imports](T1-trace-deepest-2026.11.27.svg) | 54 files from `Lib/Speed` to `Main`, each importing the one before it, as short cards in reading order, coloured by folder, with a table of the chain by folder. |
| T2 | [The longest chain of declarations](T2-trace-declarations-2026.11.27.svg) | 109 declarations from `New.FinPlace` in `Lib/Adelic/Adeles/Basic` to `riemannHypothesis`, the compiled form of each referring to the one before it, as `lean-refs.json` records: each a card with its signature, the opening of its docstring, its keyword and its line, in 21 files; and the chain by folder, with at how many of its 108 steps the text of the later declaration also names the earlier one (96). |
| F1 | [The words of the proof](F1-glossary-2026.11.27.svg) | The 46 entries of `GUIDE.md`'s glossary as cards: the word, its meaning quoted in full, and each of the 79 Lean names the guide gives, with its kind, file and line in the source. The guide's tables of letters and of sizes, quoted whole, and a table of the folders that declare the names. |
| F2 | [The proof as literature](F2-literature-2026.11.27.svg) | The 228 citations of `REFERENCES.md`: a table by citing folder and by the four states of the repository's comparison, the ten files that cite the most, the citations that carry a year by decade, the whole table grouped by state, with each citation a link to the work where `src/papers.toml` has an address for it (185 of the 228) and a column that says how the address was found, and the 122 files whose citations were not part of the check, by folder. |
| F3 | [Depth as geometry](F3-depth-2026.11.27.svg) | Every file on one wheel: rings by breadth-first distance from `Main` along the `import` lines, sectors by folder, each file a dot in its folder's colour with its name along the radius, linked to the file. The 54 files of T1's chain and a shortest chain of 22 files to the one file in ring 21 are traced through the rings. The one poster on which all 803 files fit one page; a table gives how far each folder lies from `Main`. It is 4200 pixels wide, where the others are 3400. |
| F4 | [The two editions, side by side](F4-editions-2026.11.27.svg) | The readable edition (`grh/`) beside the compact one (`grh-compact/`), in four bands. The five theorems of `Main.lean`, the same text in both, and the 17 files that state or frame them, each compared with its counterpart byte for byte. Each edition in numbers, and the 16 subjects of `Lib` with files, lines of code as numbers and as bars, and declarations. The folders of the argument, 8 in one edition and 21 in the other, the compact ones grouped as the compact guide groups them, with a table of the compact declarations whose name a readable folder also declares. The declarations the two guides call Theorems A, B and C and the rest of the last step, paired by the documents' words, and the signatures of A, B and C as each edition writes them. |
| F5 | [How the proof is written](F5-tactics-2026.11.27.svg) | The tactic steps of the readable edition's source, counted from its text: 152,624 steps in 16,882 declarations with a tactic block. The twelve families to scale, each family's words with the words added to the grouping here, the 30 words used most, the steps of the families trust and left-in (five `sorry`, all in `Challenge.lean`; no search left in), the compact edition's 52,600 steps beside the readable edition's by family and by word, the words no family holds, and the attributes written most. |
| F6 | [Where the tactics are](F6-tactic-areas-2026.11.27.svg) | The same steps by folder: a table of the 8 folders of the argument and the 16 subjects of `Lib` with files, declarations, steps and the share of each of nine families, each folder's mix as a bar, the 28 directories with the most steps, the declarations by how many steps their tactic block has, the 24 with the most, and the 15 declarations of the last step with the steps of each. |
| F7 | [The results](F7-results-2026.11.27.svg) | `INDEX.md`'s tables “Steps of the argument” (81 rows) and “Known results” (235 rows), whole and in the document's order under the folder of each row's file, with the related work or sources as the document writes them; the rows by folder, with the 45 files of its table “General lemmas”; the ten rows that name the most files; and how many of the 803 files the three tables name. |
| F8 | [What is adapted from Mathlib](F8-mathlib-2026.11.27.svg) | `ATTRIBUTION.md`'s table of 126 declarations that adapt one of Mathlib's, whole, each linked to its line where the reader finds it by name (123 of 126); the rows by folder of the proof and by directory of `Mathlib/`; and its table of the copyright and author lines of the 116 Mathlib files. No Mathlib file was read. |
| F9 | [What the five theorems use](F9-used-2026.11.27.svg) | What a build of the proof at the pin showed, from `lean-refs.json`: the axioms each of the five theorems reaches (`Classical.choice`, `Quot.sound`, `propext`) and how many constants; the 64,456 compiled constants by kind and how many are used; by folder, the declarations joined to a compiled constant and those the five theorems do not use (522 of 23,228); the 12 files with the most; and the 522 listed by folder, each with its keyword and a link to its line. |
| F10 | [The weight of a file](F10-weight-2026.11.27.svg) | Every one of the 803 files with two measures: its lines of code, counted from the text, and the declarations it declares that are joined to a compiled constant, with those of them the five theorems do not use (`lean-refs.json`). By folder, each folder's share of the 299,902 lines and of the 22,706 declarations used; the 14 files with the most declarations used and the 14 with the most lines, each with the other measure beside it; and all 803 files by folder in `CONTENTS.md`'s order. |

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
- **`src/papers.toml`**, for F2: not the proof's, this repository's own data. For each citation of that table, by
  its text, the address its row links to and how it was found (`via`), or why it has none (`none`). The
  addresses were looked up on 2026.12.03 on Crossref and zbMATH Open, sending a citation's title, an author's
  surname and its year and nothing else; the file's head says what each `via` means. Every DOI was checked
  against its own Crossref record; every address was asked for once and answered, except the 26 on zbmath.org,
  which refuse an automated request and whose records were read by id through zbMATH Open's interface.
- **`README.md`** of the edition, `comparator.json`, `Challenge.lean`, `lean-toolchain`, `lakefile.toml`, and the
  `README.md` at the top of the repository (R1).
- **The compact edition** (`grh-compact/`), for F4 alone, read by `load_compact` in `src/grh.py`: its Lean files
  by the same rules; its `README.md` (the counts of its section "Layout", two sentences, and the names of the
  main inequality, the one-sided bound and `New.grh`); its `GUIDE.md` (the names of Theorems A, B and C, the
  reading order, and the theorem each folder mainly serves); and the list of files beside `src` in each edition,
  as git lists them at the pin.
- **`src/lean-tactics.json`**, for F5 and F6, read by `read_tactics` in `src/grh.py`. `tools/tactics.py` writes it
  from every `.lean` file of both editions with `count-tactics.py` of the plugin's `reading-tactics` skill, rule
  2, which states where it starts a declaration and a step and where it is wrong, and sorts the words by
  `tools/tactic-families.toml`: the plugin's families with 58 words added that this proof writes.
  `tools/meta-tactics.json` records the commit, the rule, the script's hash and the families file's hash. The
  posters read this file and not the source because the counting script is the plugin's and not in this
  repository; the tool gives the same bytes when run again.
- **`src/lean-refs.json`**, for R1, T2, F9 and F10, read by `read_refs` in `src/grh.py`. It is the one file here that
  comes from a build. `tools/lean-refs.py` writes it from a checkout of the proof at the pin in which
  `lake exe cache get` and `lake build` have run (one to two hours on 12 cores, about 8 GB): it runs
  `tools/lean-refs.lean` there with the proof's toolchain, which imports the 803 compiled modules and prints, for
  each of their 64,456 constants, the constants its type and value refer to, and for each theorem of `Main.lean`
  the axioms it reaches; and the proof's own `scripts/PrintAxioms.lean`, which is `#print axioms` for each. It also reads the names declared by an export of the five theorems made
  in the same build with `lean4export` (4.5 GB), to compare them with its own walk; and the verdict of a run of the checker nanoda on that export, from the
  run's log and configuration. The tool joins the reader's declarations to those constants by file and name, walks
  from the five theorems, and writes summaries only: the counts, the axioms, per file the constants and
  declarations and how many are used, the 522 declarations not used, the longest chain of declarations from
  `riemannHypothesis`, and the references among the declarations of `Main`, `New/Main`, `New/Reduction` and
  `New/Determinant/Twist/LongForms`. `tools/meta-lean-refs.json` records the commit, the toolchain, Mathlib's
  commit, the Lean script's hash, nanoda's commit and those files. The tool's head defines "joined", "used" and "refers to"; it
  gives the same bytes when run again on the same build.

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

And for F2 (`_read_papers`), if `src/papers.toml` has no entry for a citation of the table, or an entry that is no
citation; an entry that is not `url` and `via`, or `none`; a `via` it does not know; an entry found by hand or as
zbMATH's one record without a `note`; or an address on a host that is not one of `PAPER_HOSTS`.

And for F5 and F6 (`read_tactics`), if `lean-tactics.json` no longer hashes to `LEAN_TACTICS_SHA256`; was counted
at another commit than the pin; records, for either edition, another hash of the `.lean` files than the checkout's
files give now; or gives a folder of `src` other files than the reader finds.

And for R1, T2, F9 and F10 (`read_refs`), if `lean-refs.json` no longer hashes to `LEAN_REFS_SHA256`; was read from a
build at another commit than the pin, or with another toolchain or Mathlib than the proof's files pin; records
another hash of the readable edition's `.lean` files than the checkout's files give now; gives `src` other files
than the reader finds, or a file more declarations than the reader finds in it; counts other declarations than
the reader does, or counts that do not add up; names a declaration (not joined, not used, on the chain) that the
reader does not find at that file and line with that keyword; holds a graph of other declarations than the
reader finds in the graph's files; or names other theorems than `Main.lean`'s.

Each poster then compares what the files give with what it records, in both directions:

| Poster | What must match | The recorded value |
|---|---|---|
| R1 | the declarations to draw: `INDEX.md`'s last step, the declarations of `New/Reduction/OneSidedBound` and `New/Main`, `New.eventually_exists_data`, the theorems of `Main.lean` | `PLACE` |
| R1 | the pairs (A, B) of drawn declarations where the text of B names A | `EXPECTED`, 24 pairs |
| R1 | the same pairs are the references `lean-refs.json` records among the drawn declarations | `EXPECTED`, the same 24 pairs |
| R1 | the last component of each drawn name is the last component of no other declaration | checked, not recorded |
| R1 | the lines of code with the word `sorry`, and those that begin with `axiom` | `N_SORRY`, `N_AXIOM`, both 0 |
| R1 | `INDEX.md`'s counts of files and lines for `Lib` and the rest are the tree's | checked against the document |
| R2 | the `import` lines between folders, counted | `IMPORTS`, `LIB_IMPORTS` |
| R2 | the files nothing imports; the length of the longest chain of imports | `UNIMPORTED`, `N_CHAIN` |
| R2 | the two quoted sentences are still in `README.md` and `GUIDE.md` | `SAID_LIB`, `SAID_LAYERS` |
| R2 | `GUIDE.md`'s topics and their sections are `CONTENTS.md`'s; `README.md`'s counts of files are the tree's | checked against the documents |
| R3 | the `import` lines between the drawn files | `EXPECTED`, 19 pairs |
| R3 | the files outside the folder that the drawn files import | `OUTSIDE`, 20 files |
| R4 | the `import` lines between the files of `New/Derivatives`; the files outside it that they import | `EXPECTED`, 28 pairs; `OUTSIDE`, 20 files |
| R5 | the `import` lines between the files of `New/Determinant`; the files outside it that they import | `EXPECTED`, 43 pairs; `OUTSIDE`, 38 files |
| R6 | the `import` lines between the files of `New/OneLift`; the files outside it that they import | `EXPECTED`, 29 pairs; `OUTSIDE`, 28 files |
| R7 | the `import` lines between the files of `New/Appendix`; the files outside it that they import | `EXPECTED`, 9 pairs; `OUTSIDE`, 7 files |
| R4 to R7 | the folder is one topic of `GUIDE.md`, and `topic.FOLDER_POSTER` gives it to this poster | checked, not recorded |
| R8 | the sections of `New/UpperBound` with their files; the `import` lines between sections; the files outside the folder that its files import | `FILES`, 6 sections; `IMPORTS`; `OUTSIDE`, 54 files |
| R9 | the sections of `New/Spanning` with their files; the `import` lines between sections; the files outside the folder that its files import | `FILES`, 7 sections; `IMPORTS`; `OUTSIDE`, 54 files |
| R10 | the sections of `New/Congruences` with their files; the `import` lines between sections; the files outside the folder that its files import | `FILES`, 6 sections; `IMPORTS`; `OUTSIDE`, 44 files |
| R8 to R10 | each section is one subfolder or file the guide names, and every file `CONTENTS.md` puts in it is under that name | checked, not recorded |
| T1 | the chain, computed from the import lines, and that none is longer | `PATH`, 54 files |
| R11 | the subjects of `Lib` in `CONTENTS.md`'s order, with the two files at the top, and the files of each; the `import` lines between them | `FILES`, 18; `IMPORTS` |
| R11 | the files outside `Lib` that a file of `Lib` imports; the README still says `Lib` imports nothing from `src/New` | `OUTSIDE`, none; checked against the document |
| R11 | the `import` lines of each folder of the argument that name a file of `Lib`, by subject | `LIB_IMPORTS` |
| T2 | the chain `lean-refs.json` records, from the declaration that refers to no other up to `riemannHypothesis`; each declaration on it is in the source at its file and line; where both ends of a step are in the file's graph, the graph has the reference | `PATH`, 109 declarations |
| F1 | the counts of words, Lean names, letters and sizes in the guide's tables | `N_WORDS`, `N_NAMES`, `N_LETTERS`, `N_SIZES` |
| F1 | the Lean names that are not exactly one declaration or field of the source | `UNRESOLVED`, none |
| F1 | the names by the folder that declares them | `WHERE` |
| F2 | the citations by state, and in all; the counts the document states are those of its table | `COUNTS`, `N_CITATIONS` |
| F2 | the rows of the table by how `src/papers.toml` found their link, and those with none | `LINKS`: 185 rows linked, 43 not |
| F2 | the files outside the check and those that give places; the document's own count of them | `N_UNCHECKED` |
| F2 | citations by folder and state; files outside the check by folder; the ten files that cite most; years by decade | `BY_FOLDER`, `UNCHECKED_BY_FOLDER`, `TOP`, `YEARS`, `N_NO_YEAR` |
| F3 | how many files are at each distance from `Main`; the files `Main` does not reach | `DEPTHS`, `UNREACHED`, none |
| F3 | the shortest chain from `Main` to the farthest file; every step of T1's chain is an import | `FARTHEST`, 22 files; T1's `PATH` |
| F4 | the six quoted sentences are still in the `README.md` at the top, and in the compact edition's `README.md` and `GUIDE.md` | `SAID` |
| F4 | how each file beside `src`, `Main.lean` and `Statements.lean` compares with its counterpart; the paths under `src` both editions have | `FILES`, 17 files; `N_PATHS` |
| F4 | each edition's files, lines, lines of code, comments, docstrings and declarations by keyword; the compact edition folder by folder | `SIZES`, `COMPACT`, 40 folders |
| F4 | each edition's counts of lines round to its README's, and its counts of files are its README's | checked against the documents |
| F4 | the folders of `Lib` only one edition has; the compact guide's groups are the folders of the compact `New` | `LIB_ONLY`, `SERVES` |
| F4 | the compact declarations with a name the readable edition declares, by folder, and those with the same signature text | `SHARED`, `SHARED_LIB`, `N_SHARED` |
| F4 | the declarations of the last step in each edition, as the documents name them; each is exactly one declaration; the theorems of the two `Main.lean` are the same text | `STEPS`, 7 rows |
| F4 | no row of a table with bars wraps, and no bar is wider than its column | checked, not recorded: the build fails and says which |
| F5 | each edition's totals: files, declarations, those with a tactic block, steps, steps in a family, unclassified steps and words, `sorry` tokens | `TOTALS` |
| F5 | each edition's steps by family, in order of size; its twelve words with the most steps | `COUNTS`, `TOP` |
| F5 | every step of the families trust and left-in, in each edition | `FINDINGS`, 5 and 5 |
| F5 | every such step is a `sorry` in `Challenge.lean`, the token occurs nowhere else, and no line of code under `src` holds the word (the reader's own count, as on R1) | checked, not recorded |
| F5 | the three declarations counted by eye have the steps the card says; the compact README still has the sentence band 6 quotes; the editions' largest families differ | checked, not recorded |
| F6 | the steps in each folder; the folders add up to the edition's totals | `COUNTS`, 31 folders |
| F6 | the declarations with a tactic block by their steps; the three with the most | `HISTOGRAM`, `LONGEST` |
| F6 | the declarations of the last step are `INDEX.md`'s and `Main.lean`'s, each at the line the reader finds it, with its steps; those with no declaration of that name | `NAMED`, 15; `ABSENT`, none |
| F7 | the rows of `INDEX.md`'s three tables; the rows by folder | `COUNTS`, `BY_FOLDER` |
| F7 | the files the tables name: by the steps, by the known results, by both, the general lemmas, by none, and the tree's | `FILES` |
| F7 | the ten rows that name the most files; the two phrases of the document's opening that the subtitle rests on | `TOP`; checked, not recorded |
| F8 | the rows of `ATTRIBUTION.md`'s first table, the files of the proof and of Mathlib they name, and the rows of its second table, whose files must be those | `COUNTS` |
| F8 | the rows by folder of the proof, and by directory of `Mathlib/` | `BY_FOLDER`, `TOP` |
| F8 | the declarations not found in their files by name | `UNRESOLVED`, 3 |
| F9 | the compiled constants and those used; the declarations read, joined, used and not used | `COUNTS` |
| F9 | the axioms each of the five theorems reaches, by the tool's walk and by `#print axioms`, the same for each; `sorryAx` is not among them | `AXIOMS`, 3 |
| F9 | the export of the five theorems: the names it declares, those that are constants of the proof, and those of them the walk does not reach, all recursors; it declares every constant the walk reaches, and the same three axioms | `EXPORT` |
| F9 | the independent checkers the export was given to, each with its version and the declarations it checked without an error; each was told to permit the three axioms and no other | `CHECKED`, nanoda |
| F9 | by folder: files, declarations joined, declarations not used; the 12 files with the most declarations not used | `BY_FOLDER`, `TOP` |
| F9 | the two quoted sentences are still in the first paragraph of the README's section “Checks” | checked against the document |
| F10 | the files, the lines of code, the compiled constants and those used, the declarations joined and those used; the files are those of `CONTENTS.md` with `Statements` and `Main` | `TOTALS` |
| F10 | by folder: files, lines of code, declarations joined and used; the 14 files with the most declarations used | `BY_FOLDER`, `TOP` |
| F3 | every sector's fullest rings fit the circle, and every sector's label fits inside the rim | checked, not recorded: the build fails and names the constant to change |

The generator then fails on any of these, for every poster: a character outside the embedded fonts; two texts
that overlap; a text off the canvas; a word wider than its table cell; two cards that overlap; an id drawn twice;
a link to a card no poster draws; a link out that is not to the proof's repository at the pinned commit; an anchor
that is not an XML name.

Three scripts of the `proof-posters` plugin check the set from outside (`CLAUDE.md` says where the plugin is):
`check-expectations.py`, that every module records its expectations as literals and reads them;
`determinism.py`, that two builds with different hash seeds give the same bytes; `check-links.py`, that every
link lands and every target is framed.

**What is not checked.** No work that F2 links was opened: an address was found by its title, author and year, and
not compared with the passage a file cites. Whether an address still answers is not checked at a build.
No Lean is built by the generator, so its checks do not say that a declaration is
proved, that a docstring or a head says what its declaration says, or, outside R1's 25 declarations, that a name
in one declaration's text is the declaration Lean would resolve it to. What `lean-refs.json` holds was read from
one build on one machine; the generator checks the file against the source's bytes and declarations and cannot
check which constant refers to which, that the chain on T2 is the longest, or the axioms. Of the export only the
names it declares were read here; it was given to one independent checker, nanoda, whose run was made by hand and
whose verdict the tool reads from a log, so the generator cannot repeat it. The other two checkers the proof's
README names, and Comparator, were not run. 15 of the reader's 23,243 declarations are joined to
no compiled constant and are counted neither as used nor as not used. The meanings in the glossary and the states of the citations are the proof repository's,
quoted. On F4 a name in both editions is a matter of text: nothing says the two declarations state the same, and
the compact edition's lines of code are not checked against a document file by file, since it has none that
lists them, only against its README's rounded totals. On F5 and F6 a count is of words in the text: no tactic
was run, a tactic called by another is not seen, and the words the rule misreads are counted with the tactics no
family holds. The counting script itself is not checked here; three declarations were counted by eye against it.
The families are a grouping, and the 58 words added to it were sorted by name and use, not checked against Lean
or Mathlib.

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

`.github/workflows/posters.yml` checks the proof out at the pin (sparse: `grh/`, `grh-compact/` and the files at the top),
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
| `src/grh.py` | the reader: the pin, the Lean files as text, the documents' tables, names and imports; the compact edition, for F4 |
| `src/lib.py` | the drawing library: the canvas, text measured with the fonts' own widths, tables, the themes, the links |
| `src/cards.py` | the card with its Lean panel, the arrow router of a grid, and the layering of a graph into rows |
| `src/topic.py` | a folder poster, file by file (R3 to R7) or section by section (R8 to R10), from a folder's files and import lines; which poster draws which folder |
| `src/lean-tactics.json` | the tactic steps of both editions, counted from their text by `../tools/tactics.py`; pinned by `LEAN_TACTICS_SHA256` |
| `src/papers.toml` | an address for each citation of `REFERENCES.md`'s table, or why there is none; this repository's own data, read by F2 |
| `src/lean-refs.json` | what the compiled declarations refer to, read from a build of the proof by `../tools/lean-refs.py`; pinned by `LEAN_REFS_SHA256` |
| `src/tactics.py` | what F5 and F6 share: the families' colours and the bars |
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
