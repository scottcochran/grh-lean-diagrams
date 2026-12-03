# Whose words are on a poster

Every sentence on a poster is one of four kinds: quoted from the proof's repository, computed at build time,
framing written here, or an interpretation written here that the build guards. This document says which is which,
so that a reader can tell the proof's words from this repository's. The proof's repository is
[lsernau/grh-lean](https://github.com/lsernau/grh-lean) at the pinned commit; `../NOTICE` gives its licence.

## 1. Quoted from the Lean files

| What | Where it is drawn | How it is marked |
|---|---|---|
| A declaration's signature: its text up to the first `:=`, `where` or `|` outside brackets | the Lean panel of a card on R1, R3 to R7 and T2 | a white panel in the code face; wrapped, and cut at 6, 7 or 9 lines with "… n more lines" |
| The theorems of `Main.lean` and the definitions of `Statements.lean`, whole | R1, bands 1 and 4 | the same panel |
| A docstring | R1: the first paragraph in italics, the next four as bullets; T2: the first paragraph in italics | italics, and the card's key; abridged at a sentence end with " …" |
| The opening of a file's head | R3 to R7 and T1, in italics | italics; abridged with " …" |
| A file's title | the title of a card on R3 to R7 and T1; the tables of R3 to R10; a line of a section card on R8 to R10 and of a subject card on R11 | the card's title; cut with " …" on T1 past 96 characters |
| The signatures of Theorems A, B and C in each edition, and the first paragraph of each docstring | F4, band 4: the Lean panel of a card, and the line in italics | the same panel, cut at 14 lines; italics, abridged with " …"; the pill names the edition |
| The theorems of the two `Main.lean`: name, proposition, proof term | F4, band 1, a table in the code face | the code face; the build fails unless both editions give the same text |
| Sections of the head of `New/Reduction/MainInequality` | R1, the card "The main inequality and its inputs" | a card with the pill "quoted"; its footer says which sections |

Markdown emphasis is dropped, line breaks become spaces, and the items of a list are joined by "·" where a
footer says so. Nothing else is changed.

## 2. Quoted from the documents

| What | From | Where |
|---|---|---|
| The sentence on each declaration of the last step | `INDEX.md`, "The last step" | R1, a card's footer, in quotation marks |
| The paragraph naming the three theorems | `GUIDE.md`, section 1 | R1, in italics |
| The section "Checks", both paragraphs | the edition's `README.md` | R1, band 5, cards with the pill "quoted" |
| The section "Status" | the `README.md` at the top of the repository | R1, band 5 |
| Topic titles; section titles | `GUIDE.md`; `CONTENTS.md` | R2, card titles and bullets |
| Two sentences on the layout | `README.md`, `GUIDE.md` | R2, band 2, in quotation marks |
| The tables “Steps of the argument” and “Known results”, whole; the opening paragraphs | `INDEX.md` | F7, bands 2 and 3, as table rows; band 1, in quotation marks |
| Both tables, whole; the opening paragraph | `ATTRIBUTION.md` | F8, bands 2 and 3, as table rows, a long name broken after a dot, slash or underscore; band 1, in quotation marks |
| The title of a topic and of each of its sections | `GUIDE.md` | R4 to R10: the poster's title, and the subtitle, the topic's title in quotation marks; on R8 to R10 the titles of the section cards |
| What each subject of `Lib` holds | `CONTENTS.md`, the headings under `Lib` | R2, band 3 |
| A word and its meaning | `GUIDE.md`, the glossary | F1: the card's title, and the line in italics, in full |
| The tables of letters and of sizes | `GUIDE.md`, sections 2 and 3 | F1, band 2, whole |
| A citation and its state | `REFERENCES.md` | F2, band 2, whole; the legend's state names |
| What a "place" and "at second hand" mean | `REFERENCES.md` | F2, band 1, in quotation marks |
| The two lines of "Two editions" | the `README.md` at the top of the repository | F4, the subtitle, in quotation marks |
| What the compact edition says of the readable one, and of its own proofs | the compact edition's `README.md` | F4, the subtitle and band 2, in quotation marks |
| The reading order of `src/New` and the theorem each folder mainly serves | the compact edition's `GUIDE.md`, section 2 | F4, band 3, in quotation marks; the group rows of its table are read from the same two sentences |

## 3. Computed

Numbers and lists filled into a sentence at build time. The wording is this repository's; the data is the
files'.

- Counts of files, of lines of code, of declarations by keyword, of `import` lines, of citations.
- **Names**, **Named by**, **Imports**, **Imported by** in a card's footer, and every arrow.
- The title and the subtitle of R4 to R10: the guide's title of the topic, its sections, and the folders that
  import the folder, counted. On R8 to R10, every count in a card's footer and both tables.
- On F7 and F8, the tables of band 1 and every number in "Reading the counts".
- On R11, every count in a card's footer and pill and both tables; the order of the cards is `CONTENTS.md`'s,
  and their placing in three columns is the poster's.
- On F10, every number: the lines of code are counted from the source, the declarations and those used are read
  from `src/lean-refs.json`, and the shares are computed from the two.
- On F9, every table and every number, and the list of band 3; on T2, the chain, its arrows, the table of its
  foot and every number in "Reading the chain". They are read from `src/lean-refs.json`, which was read from a
  build of the proof; the file, line and keyword of a declaration are the source's.
- The tables of R2, the foot of R3 to R7, T1's foot, F1's band 3 and F2's bands 1 and 3.
- The length of the longest chain of imports below a file, and the chain T1 draws.
- On F3: a file's ring and its place in its sector, the two chains, and the table of folders by ring.
- The colour of a card: the folder of its file (`FOLDER_ACCENT` in `src/grh.py`). The hues carry no meaning.
  On F4 alone a colour is an edition, and its legend says so.
- On F5 and F6: every count of steps, declarations and files, every share, every bar, and the lists of words,
  directories and declarations. They are read from `src/lean-tactics.json`, which is counted from the source.
- On F4: every number of its tables, the percentages, the bars (8 px for 1,000 lines of code, one scale for the
  poster), and how each file compares with its counterpart.
- The file and line at the foot of a card, and the link to it.

## 4. Written for this repository

Framing: titles, subtitles, band headings and the paragraph under each, legends, the "How to read a card" card,
the "Sources" and "State drawn" lines, and the caveats that no Lean was built and that a card says what is stated,
not that it is proved.

Interpretations, each computed or behind a check that fails the build when the data stops supporting it:

| Poster | Sentence | What guards it |
|---|---|---|
| R1 | the band paragraphs: A, B and C are the inputs of the main inequality; `New.grh` turns the one-sided bound into the theorem | `EXPECTED`: the arrows they describe are the recorded ones |
| R1 | "What this diagram read for itself" | every number is computed; `N_SORRY`, `N_AXIOM` |
| R1 | the subtitle's account of the repository, and "Read: this diagram" | `README_SHA256` |
| R2 | the folders cannot be drawn as layers | computed: the pairs that import each other both ways are listed |
| R2 | every file but `Main` is imported by another | `UNIMPORTED` |
| R3 | the subtitle: the three theorems' proofs come in as imports | `OUTSIDE` |
| T1 | where the chain runs; how it was chosen | computed from `PATH`; the ties are counted |
| F1 | the folder with the most names is the one R3 draws | a check that it is `New/Reduction` |
| F2 | "Reading the counts" and "what this diagram is not" | every number is computed |
| F2 | "The links are a lookup, not a reading": how many rows link, by how the address was found | `LINKS`; computed from `src/papers.toml` |
| R8 to R10 | "Reading the table": the sections are not layers | computed: the pairs that import each other both ways are listed, from `IMPORTS` |
| F3 | "In numbers": every file is reached; the ring where the argument ends; the ring the longest chain stays within | `UNREACHED`, `DEPTHS`; every number is computed |
| F3 | far from the theorems is not the same as high above the foundations | computed: the longest chain below the files beyond T1's rings, beside T1's length |
| F4 | "Read: what the same five theorems is": one file of statements, the same lines of theorems, the same frame | `FILES`, `N_PATHS`; the build fails unless the theorems of the two `Main.lean` are the same text |
| F4 | "Reading the sizes": the READMEs' round numbers hold; the compact edition is not bare; every subject shrinks | `SIZES`, `COMPACT`; every number is computed, and the rounding is checked |
| F4 | "Reading the names": a name in both is not a statement in both; no folder is said to become another | `SHARED`, `SHARED_LIB`, `N_SHARED`; every number is computed |
| F4 | "Read: names and places, not statements": the pairing is the documents'; Theorem A is two declarations and one | `STEPS`; computed from it |
| F5 | "What was found": every `sorry` is in `Challenge.lean`; no search was left in | `FINDINGS`, `TOTALS`; a check that the files under `src` hold no `sorry` |
| F5 | "Reading the two": the largest family differs; the rule misreads the compact edition more | `COUNTS`, `TOTALS`; both are checked, and every number is computed |
| F6 | the subtitle and "The tree in numbers": where the steps are | `COUNTS`; every number is computed |
| F6 | "Read with care": the last step is short as text; six of its declarations are terms | `NAMED`; computed from it |
| F7 | "Reading the counts": the steps are not all in `New`; not every file is in the index | computed from the tables; `FILES`, `BY_FOLDER` |
| F7 | the subtitle: the document calls its sorting a working classification | a check that its opening still says so |
| F8 | "Reading the counts": why three names are not found (two unnamed instances, one `class abbrev`) | `UNRESOLVED` |
| F8 | "The Mathlib commit": which of the document's two commits `lakefile.toml` pins | computed |
| R1 | the subtitle and "What this diagram read for itself": the arrows read from text are the references Lean records | a check against `lean-refs.json`; `EXPECTED` |
| T2 | "Referring and naming": at how many steps the text also names the earlier declaration | computed |
| F9 | the subtitle and "Reading the counts": three axioms and no other; no theorem rests on a `sorry` | `AXIOMS`, and a check that `sorryAx` is not in it |
| F9 | "The export": the two readings of the build agree on what is used | `EXPORT`, and checks that the export declares every constant the walk reaches and that the rest are recursors |
| F9 | "An independent checker": nanoda accepted the export, permitting the three axioms | `CHECKED`, and a check that it permitted `AXIOMS` and reported no error |
| F9 | "Reading the table": most files are used whole; the files with no declaration used | computed from `lean-refs.json`; `BY_FOLDER`, `TOP` |
| R11 | "Reading the table", both: the subjects are not layers; the most imported; the subjects no file outside `Lib` imports | computed from the import lines; `IMPORTS`, `LIB_IMPORTS` |
| F10 | "Reading the weights": long is not the same as heavy; the extremes; the files that declare nothing used | computed from the two measures; `TOTALS`, `TOP` |
| F10 | band 1's paragraph: what a larger share of declarations used than of lines means | computed shares; the sentence is a reading of the ratio and no more |
| F9 | "Not used is not unproved"; "What the count does not say" | framing: the list is of declarations that compiled |

## 5. Relations the source does not state

- **An arrow on R1** is inferred: the source text of one declaration holds an identifier whose last component is
  the other's name. Lean's own resolution is not run to draw it; the build fails unless the pairs are also the
  references `src/lean-refs.json` records among the drawn declarations. The pairs are recorded in `EXPECTED`.
- **A declaration joined to a compiled constant**, on T2 and F9, is `tools/lean-refs.py`'s matching: the constant
  of the same file with the same name, a private name's prefix left out, or the one constant of the file whose
  name ends with the name as written. Lean keeps no such table in what was read.
- **"Refers to"** on T2 and **"used"** on F9 are that tool's definitions, stated in its head: a reference in a
  compiled type or value, followed through constants no declaration is joined to; and reached by a walk from the
  five theorems. A declaration can refer to more than its text names.
- **A name of the glossary** is matched to a declaration by the rule in `Proof.resolve` (`src/grh.py`): `D.x` is
  `New.Data.x`, `P.x` is `New.Parameters.x`, the prefix `New.` may be left out. The guide states the first two
  conventions; the matching is this repository's.
- **A thin arrow on R3 to R7** is an import that other drawn imports imply. The file still has the `import` line.
- **The work a citation links to** on F2 is this repository's finding, not the document's: `REFERENCES.md` gives
  no identifier. `src/papers.toml` records each address with how it was found, and the column "Link found by"
  shows it row by row. Where a citation gives authors and a year and no title, the link is to the one record
  zbMATH Open holds for them, and where it holds several there is no link.
- **The decade of a citation** on F2 is the last four-digit year in its text. `REFERENCES.md` has no year column.
- **A ring on F3** is the fewest `import` lines from `Main` to a file. The proof's documents give no such
  measure; `CONTENTS.md` orders files so that each comes after what it imports, which is a different one. The
  width of a sector is set by how its names fit, and is not a size.

- **A name in both editions** on F4 is a match of text: a declaration's full name with a leading `New.` left
  out, since the readable edition declares in the namespace `New` and the compact edition does not. Neither
  edition's documents say that a declaration of one is a declaration of the other. The counts are recorded in
  `SHARED`, `SHARED_LIB` and `N_SHARED`.
- **A row of F4's table of the last step** pairs declarations of the two editions that their documents call by
  the same words ("A, short forms", "the one-sided bound"). The documents do not pair them; the rows are
  recorded in `STEPS`. Whether paired declarations state the same is not compared.
- **A tactic step** on F5 and F6 is a word where the counting rule says a step starts. The source marks no
  steps; the rule is `count-tactics.py`'s, by indentation and a few tokens, and it is wrong in the ways its
  docstring lists.
- **A family** is a grouping of tactic words that neither Lean nor the proof makes. Each family's sentence is the
  `proof-posters` plugin's, shown as the grouping's own words; the words added here are in
  `tools/tactic-families.toml`, and F5 names them.

## 6. What is not used

The bodies of proofs beyond the names in them, and the comments inside proofs, are not read for any poster. The compact edition (`grh-compact/`) is read for F4, and counted for F5; of it `ATTRIBUTION.md` and
`REFERENCES.md` are compared with the readable edition's as bytes and not read further. The compact edition was
not built; `src/lean-refs.json` is of the readable edition alone.
