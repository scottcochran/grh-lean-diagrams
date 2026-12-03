# What the posters found

A record of what reading lsernau/grh-lean for these posters turned up, at `GRH_COMMIT` 72fead102f, as of
2026.12.03. It is derived: every line below is something a poster draws and the build checks, and names the
poster and the value it records, so that it can be traced and, when the pin moves, read again. Nothing here was
sent to the proof's authors; `PLAN.md`, "Open", 2, records that choice.

It is not a review of the proof. No statement was compared with the mathematics it formalises, no cited work was
opened, and "found" means found by these checks and no further.

## The documents and the files agree

Where a document of the proof states something its files also state, the build compares the two. At the pin
they agree everywhere it looks:

| What a document says | What it was compared with | Where |
|---|---|---|
| `CONTENTS.md`: a count of code lines and a title for each of 801 files | the count made from each file, and the title in its head | the reader, every poster |
| `CONTENTS.md` lists every file under `New` and `Lib`, and no other | the tree | the reader |
| `INDEX.md` and `README.md`: totals of files and lines for `Lib` and the rest | the tree | R1, R2 |
| `GUIDE.md`: 79 Lean names for the 46 words of its glossary | each name is one declaration or field in the source | F1, `N_NAMES`, `UNRESOLVED` (none) |
| `GUIDE.md`: the topics, their folders and sections | `CONTENTS.md`'s, and the tree's | R2, R4 to R10 |
| `REFERENCES.md`: 228 citations, and counts by state | its own table | F2, `COUNTS`, `N_CITATIONS` |
| `comparator.json` and `Challenge.lean`: five theorems | the names and propositions of `Main.lean` | the reader |
| `ATTRIBUTION.md`: the Mathlib files of its first table | those of its second | F8 |

No disagreement was found. Three places where a document and the files do not line up one to one, none of them
an error of the document:

- **`INDEX.md` does not name every file.** Its three tables name 659 of the 803 files; 144 are in none (F7,
  `FILES`). The document does not say that it lists every file.
- **Three of `ATTRIBUTION.md`'s 126 declarations are not found by name** in the file it gives: two are instances
  without a name and one is a `class abbrev`, which the posters' reader does not read as Lean does (F8,
  `UNRESOLVED`).
- **The sections of the three largest folders are not layers.** `GUIDE.md` gives a reading order; 3, 6 and 3
  pairs of sections of `New/UpperBound`, `New/Spanning` and `New/Congruences` import each other both ways (R8 to
  R10, `IMPORTS`).

## What a build showed

The proof was built once here, with the Lean and Mathlib it pins (`PLAN.md`, Phase 5). F9 draws what follows.

- **It compiles**, all 803 files, without an error.
- **The axioms are the three the README names.** Each of the five theorems rests on `propext`,
  `Classical.choice` and `Quot.sound` and no other, by a walk through the compiled files and by Lean's
  `#print axioms` (F9, `AXIOMS`).
- **522 declarations are not used by the five theorems**, of the 23,228 that could be matched to a compiled
  one (F9, `COUNTS`; the poster lists them). The README says "several hundred". 219 are in the folders of the
  argument and 303 in `Lib`. Every one of them compiled.
- **One file is not used at all.** The walk from the five theorems reaches no constant of
  `New/Spanning/RemainingTerms/Denominators`, a file of 10 declarations that one other file imports (F9, `TOP`).
- **The export agrees.** The README's export of the five theorems declares every constant the walk reaches, and
  460 recursors besides (F9, `EXPORT`).
- **An independent checker accepts it.** nanoda 0.4.33, given the export and told to permit the three axioms
  and no other, checked all 222,117 declarations and reported no typechecker error (F9, `CHECKED`). The run
  took 2.4 minutes on 8 threads and 10.7 GB at its peak.
- **The text reading of R1 was right.** The 24 arrows among the 25 declarations of the last step, read from the
  source text, are exactly the references Lean records (R1, `EXPECTED`).

## What the text shows

- **No `sorry` and no `axiom` under `src`.** The five `sorry` of the edition are in `Challenge.lean`, which
  states the theorems for Comparator and is not built (R1, `N_SORRY`, `N_AXIOM`; F5, `FINDINGS`).
- **No search was left in**: no `exact?`, `apply?` or `simp?` in either edition (F5, `FINDINGS`).
- **`Main` reaches every file** along the import lines, and nothing but `Main` is imported by no file (F3,
  `UNREACHED`; R2, `UNIMPORTED`).
- **The two editions state the five theorems in the same text** (F4, `STEPS`). That either proves them was not
  compared.

## The citations

`REFERENCES.md` gives citations as text. For F2 each of its 228 rows was looked up by title, author and year
(`diagrams/src/papers.toml`; F2, `LINKS`).

- **185 rows were matched to a work** and link to it.
- **31 rows name no single work**: no title, several works, notes, or authors and a year that several records
  share. The document says "no title given" of some of them itself.
- **12 rows were not found** on Crossref or zbMATH Open under the title and author given. Among them are
  citations of an unpublished book, of lecture notes, of a thesis and of seminar talks; `papers.toml` lists
  them.
- **One row may give a wrong number.** "Springer, Sém. Bourbaki 441 (1973/74)": the one talk by Springer in the
  Séminaire Bourbaki that zbMATH Open records is exposé 429 of 1972/73. Whether the citation or the lookup is at
  fault was not settled; the row has no link.
- **Two rows give a year other than the printing's**: Gaudron's paper, cited as 2006, was printed in 2008, and
  Tate's thesis of 1950 was printed in 1967. Both are linked, with a note.

## What was not looked at

The bodies of proofs beyond the names in them; any cited work; the citations of the 122 files outside
`REFERENCES.md`'s table; the compact edition beyond its files, sizes and names; whether a docstring or a head
says what its declaration says. The export was given to one independent checker of the three the README names, and Comparator was not run
(`PLAN.md`, Phase 7).
