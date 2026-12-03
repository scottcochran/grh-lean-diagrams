"""F2 — The proof as literature: the 228 citations the repository compared with their sources, by what the
comparison found, and where in the proof they are cited.

REFERENCES.md is the repository's own record of a check: each citation of 125 files was looked for, and the table
says what was found, from "compared, place confirmed" to "not compared, no place given". This diagram draws that
table whole, grouped by state, and counts it: by state (which must be the counts the document itself states), by
the folder of the citing files (BY_FOLDER), by decade where a citation carries a year (YEARS), and the files that
cite the most (TOP). The files whose citations were not part of the check are counted by folder
(UNCHECKED_BY_FOLDER). The document gives no identifiers. A citation in the table is a link to the work where
src/papers.toml, this repository's own data, has an address for it (LINKS); the reader checks that file against the
table both ways. No cited work was opened."""
import collections
import re

import grh
from cards import band
from grh import linked, rich
from lib import Canvas, fill

ID, SLUG = "F2", "literature"

W = 3400
S = 13

# The four states of REFERENCES.md, in the order drawn, with the colour of each.
STATES = [("compared, place confirmed", "teal"), ("place confirmed at second hand", "blue"),
          ("work found, no place given", "amber"), ("not compared, no place given", "red")]
# How many citations the table has in each state, in that order, and in all; how many files were not part of the
# check, and how many of those give places. The build fails if the table gives other counts, or if the document's
# own sentences state others than its table.
COUNTS = [66, 35, 119, 8]
N_CITATIONS = 228
N_UNCHECKED = (122, 68)
# Citations by the folder of the files that cite them, in the four states; a citation with files in two folders is
# counted in both.
BY_FOLDER = {
    "Lib/Adelic": [11, 4, 14, 2],
    "Lib/Analytic": [4, 0, 4, 0],
    "Lib/CM": [3, 10, 11, 1],
    "Lib/ClassField": [10, 2, 4, 0],
    "Lib/Cohomology": [5, 5, 4, 1],
    "Lib/Cyclotomic": [2, 1, 5, 0],
    "Lib/DiscreteSeries": [2, 5, 6, 1],
    "Lib/GLn": [3, 2, 3, 0],
    "Lib/GaloisRep": [1, 0, 9, 0],
    "Lib/General": [5, 0, 6, 0],
    "Lib/LocalGL": [3, 0, 3, 1],
    "Lib/PadicComparison": [1, 0, 3, 0],
    "Lib/PadicHodge": [3, 0, 1, 0],
    "Lib/Shimura": [4, 1, 1, 1],
    "Lib/SiegelWeil": [1, 0, 2, 0],
    "Lib/Weil": [6, 3, 14, 0],
    "New/Appendix": [0, 0, 1, 0],
    "New/Congruences": [0, 0, 2, 0],
    "New/Derivatives": [1, 0, 5, 0],
    "New/Determinant": [0, 0, 7, 0],
    "New/OneLift": [0, 0, 1, 0],
    "New/Reduction": [2, 2, 9, 0],
    "New/Spanning": [0, 0, 3, 1],
    "New/UpperBound": [2, 0, 4, 0],
}
# The files whose citations were not part of the check, by folder: (files, of them those that give places).
UNCHECKED_BY_FOLDER = {
    "Lib/Adelic": (5, 5),
    "Lib/Analytic": (2, 1),
    "Lib/CM": (3, 2),
    "Lib/ClassField": (7, 5),
    "Lib/Cohomology": (4, 3),
    "Lib/Cyclotomic": (1, 1),
    "Lib/DiscreteSeries": (7, 7),
    "Lib/GLn": (2, 1),
    "Lib/GaloisRep": (6, 5),
    "Lib/General": (2, 0),
    "Lib/LocalGL": (4, 4),
    "Lib/PadicComparison": (7, 6),
    "Lib/PadicHodge": (9, 5),
    "Lib/Shimura": (12, 9),
    "Lib/SiegelWeil": (7, 5),
    "Lib/Weil": (6, 5),
    "New/Appendix": (1, 0),
    "New/Congruences": (11, 0),
    "New/Derivatives": (2, 0),
    "New/Determinant": (1, 0),
    "New/OneLift": (5, 1),
    "New/Reduction": (1, 1),
    "New/Spanning": (10, 1),
    "New/UpperBound": (7, 1),
}
# The ten files with the most citations in the table, most first, then by path.
TOP = [
    ("Lib/CM/ChowlaSelberg", 8),
    ("Lib/Adelic/AutomorphicForms/Cuspidality", 7),
    ("Lib/CM/GoodReduction", 7),
    ("Lib/CM/Integrality/TorsionValues", 6),
    ("Lib/Adelic/TraceFormula/TraceComparison", 5),
    ("Lib/LocalGL/Green/CuspidalFunctions", 5),
    ("Lib/Adelic/Reduction/FiniteVolume", 4),
    ("Lib/Adelic/Witt/IwasawaDecomposition", 4),
    ("Lib/Analytic/PolyaVinogradov", 4),
    ("Lib/ClassField/HeckeL/ContinuationAtOne", 4),
]
# The citations that carry a year in their text, by decade (the last year in the text), and those that carry none.
YEARS = {1910: 2, 1930: 2, 1940: 2, 1950: 4, 1960: 12, 1970: 13, 1980: 19, 1990: 18, 2000: 23, 2010: 9, 2020: 2}
N_NO_YEAR = 122
# The rows of the table by how src/papers.toml found the address their citation links to, and those with no link.
LINKS = {"crossref": 117, "zbmath": 39, "zbmath-one": 10, "citation": 4, "hand": 15, "none": 43}
_YEAR = re.compile(r"(?<![\d.])(1[6-9]\d\d|20[0-2]\d)(?![\d.])")


def build():
    p = grh.load()
    refs = p.references
    order = [s for s, _ in STATES]
    by_state = collections.Counter(r["state"] for r in refs)
    if set(by_state) != set(order):
        raise ValueError(f"F2: REFERENCES.md has the states {sorted(by_state)}, the diagram knows {order}")
    counts = [by_state[s] for s in order]
    said = p.references_said
    if counts != COUNTS or len(refs) != N_CITATIONS:
        raise ValueError(f"F2: the table has {len(refs)} citations, {counts} by state; the diagram says "
                         f"{N_CITATIONS} and {COUNTS}")
    if said["total"] != len(refs) or said["states"] != dict(by_state):
        raise ValueError(f"F2: REFERENCES.md states {said['total']} citations, {said['states']} by state; its table "
                         f"has {len(refs)}, {dict(by_state)}")
    unchecked = (len(p.unchecked), sum(1 for _, star in p.unchecked if star))
    if unchecked != N_UNCHECKED or p.unchecked_said != unchecked:
        raise ValueError(f"F2: REFERENCES.md lists {unchecked} files outside the check and those that give places, "
                         f"states {p.unchecked_said}; the diagram says {N_UNCHECKED}")
    by_folder = collections.defaultdict(collections.Counter)
    for r in refs:
        for f in sorted({p.folder(q) for q in r["files"]}):
            by_folder[f][r["state"]] += 1
    got = {f: [by_folder[f][s] for s in order] for f in sorted(by_folder)}
    if got != BY_FOLDER:
        raise ValueError(f"F2: citations by folder and BY_FOLDER differ for "
                         f"{sorted(f for f in set(got) | set(BY_FOLDER) if got.get(f) != BY_FOLDER.get(f))}")
    un = collections.Counter(p.folder(q) for q, _ in p.unchecked)
    st = collections.Counter(p.folder(q) for q, star in p.unchecked if star)
    got_un = {f: (un[f], st[f]) for f in sorted(un)}
    if got_un != UNCHECKED_BY_FOLDER:
        raise ValueError("F2: the files outside the check, by folder, differ from UNCHECKED_BY_FOLDER: "
                         f"{sorted(f for f in set(got_un) | set(UNCHECKED_BY_FOLDER) if got_un.get(f) != UNCHECKED_BY_FOLDER.get(f))}")
    per_file = collections.Counter(q for r in refs for q in r["files"])
    top = sorted(per_file.items(), key=lambda t: (-t[1], t[0]))[:len(TOP)]
    if top != TOP:
        raise ValueError(f"F2: the files with the most citations are {top}, the diagram says TOP")
    years = collections.Counter()
    for r in refs:
        ys = _YEAR.findall(r["citation"])
        if ys:
            years[int(ys[-1]) // 10 * 10] += 1
    no_year = len(refs) - sum(years.values())
    if dict(sorted(years.items())) != YEARS or no_year != N_NO_YEAR:
        raise ValueError(f"F2: the years in the citations give {dict(sorted(years.items()))} and {no_year} without "
                         "one, the diagram says YEARS and N_NO_YEAR")
    cited = set(per_file)
    if cited & {q for q, _ in p.unchecked}:
        raise ValueError("F2: a file is both in the table and in the list of files outside the check")
    n_rel = sum(1 for f in p.files.values() if f.section("Relation to the literature"))
    links = collections.Counter(p.papers[r["citation"]].get("via", "none") for r in refs)
    if dict(links) != LINKS:
        raise ValueError(f"F2: src/papers.toml links the rows {dict(sorted(links.items()))}, the diagram says LINKS "
                         f"{LINKS}")
    n_linked = len(refs) - links["none"]
    why = collections.Counter("no work" if e["none"].startswith("names") else "not found"
                              for r in refs for e in [p.papers[r["citation"]]] if "none" in e)
    if set(why) - {"no work", "not found"} or sum(why.values()) != links["none"]:
        raise ValueError("F2: an entry of src/papers.toml without a link gives a reason the diagram does not sort")
    url = p.doc_url("REFERENCES.md")
    acc = dict(STATES)

    c = Canvas(ID, f"The proof as literature: the {len(refs)} citations that were compared with their sources, and "
               "what the comparison found",
               f"The heads of {n_rel} of the proof's {len(p.files)} files have a section “Relation to the "
               "literature”, which gives sources or related work. The repository records a check of some of "
               f"them: `REFERENCES.md` lists the {len(refs)} citations of {len(cited)} files that were compared "
               "with their sources, each with what was found, and names "
               f"{unchecked[0]} more files whose citations were not part of the check. This diagram draws that "
               "record: the citations by state and by the folder that cites them, the whole table, and the files "
               "left out. The states are the repository's, and so is the check: **this diagram compared no "
               "citation with its source**. It counts what the document says, and fails if the document's own "
               f"counts and its table disagree. {n_linked} of the {len(refs)} citations are links to the work, at "
               "an address looked up for this diagram; the document gives none, and no cited work was opened.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): `REFERENCES.md`, its table "
               "quoted whole, its counts and its list of files; the heads of the files under `src` for the count of "
               "sections “Relation to the literature”. The counts by folder and by decade are the diagram's own, "
               "and so are the addresses the citations link to (`src/papers.toml` of this repository, looked up on "
               "Crossref and zbMATH Open).",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1

    # ---------------------------------------------------------------------------------- band 1: the counts
    y = band(c, X0, c.y, "1 · What the comparison found, and where the citations are",
             f"{linked(url, '`REFERENCES.md`')} says of its states: “" + rich(re.search(
                 r"A place is a theorem.*?citation in another work\.", p.doc("REFERENCES.md"), re.S).group(0)) + "”")
    y += c.legend(X0, y, [("box", a, s) for s, a in STATES], title="States") + 26
    fw = [250] + [215] * 4 + [110]
    frows = []
    for f in sorted(got, key=lambda f: (-sum(got[f]), f)):
        frows.append({"cells": [f"`{f}`"] + [str(n) if n else "" for n in got[f]] + [str(sum(got[f]))],
                      "accent": grh.accent(f + "/x")})
    frows.append({"cells": ["all citations"] + [str(n) for n in counts] + [str(len(refs))], "accent": "grey"})
    c.text(X0, y + 15, "Citations by the folder that cites them", 15, "muted", bold=True)
    hf = c.table(X0, y + 30, [("Folder", fw[0])] + [(s, w) for (s, _), w in zip(STATES, fw[1:5])] + [("All", fw[5])],
                 frows, size=S)
    # the citing files with the most citations
    tx = X0 + sum(fw) + 50
    tw = [560, 110]
    c.text(tx, y + 15, f"The {len(TOP)} files that cite the most", 15, "muted", bold=True)
    ht = c.table(tx, y + 30, [("File", tw[0]), ("Citations", tw[1])],
                 [{"cells": [f"`{q}`", str(n)], "accent": grh.accent(q)} for q, n in top], size=S)
    # the decades, as bars
    dy = y + 30 + ht + 40
    c.text(tx, dy + 15, f"By decade, the {len(refs) - no_year} citations that carry a year", 15, "muted", bold=True)
    dy += 34
    peak = max(years.values())
    barw = sum(tw) - 150
    for dec in sorted(years):
        n = years[dec]
        c.text(tx, dy + 14, f"{dec}s", S, "muted")
        c.add(f'<rect x="{tx + 70}" y="{dy + 2}" width="{barw * n / peak:.1f}" height="15" rx="2" {fill("blue")}/>',
              dy + 17)
        c.text(tx + 70 + barw * n / peak + 8, dy + 14, str(n), S, "ink")
        dy += 23
    # the reading
    kx = tx + sum(tw) + 50
    n_new = sum(1 for r in refs if any(q.startswith("New/") for q in r["files"]))
    several = sorted((r for r in refs if len(r["files"]) > 2), key=lambda r: r["citation"])
    hk = c.card(kx, y + 30, X1 - kx, "Reading the counts", [
        f"**The document's own counts agree with its table.** It states {said['total']} citations and, by state, "
        + ", ".join(f"{said['states'][s]} {s}" for s in order) + f"; the rows of its table count the same.",
        f"**A place was confirmed for {counts[0] + counts[1]} of the {len(refs)}**, {counts[0]} against the source "
        f"itself and {counts[1]} at second hand. For {counts[2]} the work was found and the citation names no "
        f"place in it; {counts[3]} were not compared.",
        f"**`Lib` and the argument.** {len(refs) - n_new} of the {len(refs)} are cited only from `Lib`, the "
        f"background results; {n_new} are cited from a file of the argument.",
        (f"**Cited from several files.** {len(several)} citation{'s are' if len(several) != 1 else ' is'} cited "
         "from more than two files: "
         + "; ".join(f"{rich(r['citation'])} ({len(r['files'])} files)" for r in several) + ".")
        if several else "**No citation is cited from more than two files.**",
        f"**The years are the citations' own.** {len(refs) - no_year} citations carry a year in their text, and the "
        f"bars count the last year each gives, by decade; {no_year} carry none, so the bars are not the age of "
        "the literature the proof rests on.",
        f"**Outside the check** are the citations of {unchecked[0]} more files, {unchecked[1]} of which give "
        "places (band 3), and further citations in the checked files that stand outside the checked paragraphs, "
        "which the document does not count.",
    ], "grey", size=13.5, tint=False)
    y += 30 + max(hf, dy - y - 30, hk) + 60

    # ---------------------------------------------------------------------------------- band 2: the table
    y = band(c, X0, y, f"2 · The {len(refs)} citations, by state",
             "The table of `REFERENCES.md`, whole and in its order, grouped by state: the citation as the document "
             "writes it, and the files that cite it. Read down each column, then the next. The middle column is "
             "this diagram's, not the document's: where it names a lookup, the citation is a link that opens the "
             "work, or its record where no copy has a stable address.")
    flat = []
    for s in order:
        rows = [r for r in refs if r["state"] == s]
        flat.append(("group", s, len(rows)))
        flat += [("row", s, r) for r in rows]
    ncol, gap = 3, 36
    colw = (X1 - X0 - (ncol - 1) * gap) / ncol
    cw = [round(colw * 0.50), round(colw * 0.10), 0]
    cw[2] = colw - cw[0] - cw[1]
    found = {"crossref": "Crossref", "zbmath": "zbMATH", "zbmath-one": "zbMATH, one record", "citation": "arXiv",
             "hand": "by hand", "none": "no link"}
    if set(found) != set(LINKS):
        raise ValueError("F2: the words for how a link was found are not those of LINKS")
    per = -(-len(flat) // ncol)
    bottom = y
    for i in range(ncol):
        chunk = flat[i * per:(i + 1) * per]
        trows = []
        if chunk and chunk[0][0] == "row":
            trows.append({"group": f"{chunk[0][1]}, continued", "accent": acc[chunk[0][1]]})
        for kind, s, r in chunk:
            if kind == "group":
                trows.append({"group": f"{s} · {r} citations", "accent": acc[s]})
            else:
                e = p.papers[r["citation"]]
                paper = e.get("url")
                trows.append([linked(paper, rich(r["citation"])) if paper else rich(r["citation"]),
                              found[e.get("via", "none")], ", ".join(f"`{q}`" for q in r["files"])])
        h = c.table(X0 + i * (colw + gap), y, [("Citation", cw[0]), ("Link found by", cw[1]), ("Cited in", cw[2])], trows,
                    size=12.5)
        bottom = max(bottom, y + h)
    y = bottom + 60

    # ---------------------------------------------------------------------------------- band 3: outside the check
    y = band(c, X0, y, "3 · The files whose citations were not part of the check",
             f"`REFERENCES.md` ends with a list of {unchecked[0]} files and marks with a star the {unchecked[1]} that "
             "give places. By folder:")
    uw = [300, 190, 240]
    urows = [{"cells": [f"`{f}`", str(a), str(b)], "accent": grh.accent(f + "/x")}
             for f, (a, b) in sorted(got_un.items(), key=lambda t: (-t[1][0], t[0]))]
    urows.append({"cells": ["all", str(unchecked[0]), str(unchecked[1])], "accent": "grey"})
    hu = c.table(X0, y, [("Folder", uw[0]), ("Files not in the check", uw[1]), ("Of them, giving places", uw[2])],
                 urows, size=S)
    kx = X0 + sum(uw) + 50
    in_new = sum(a for f, (a, b) in got_un.items() if f.startswith("New/"))
    c.card(kx, y, X1 - kx, "Read: what this diagram is not", [
        "**It is not a bibliography.** A citation is drawn as the document writes it, with no author list or "
        "title added. Some rows are a name and a year, and the document says so (“no title given”).",
        f"**The links are a lookup, not a reading.** {n_linked} rows link to a work: {links['crossref']} by "
        f"Crossref's match on title, author and year, checked against the DOI's own record; {links['zbmath']} by "
        f"zbMATH Open's record; {links['zbmath-one']} where the row names authors and a year and zbMATH Open holds "
        f"exactly one such record; {links['citation']} by the arXiv number the row gives; {links['hand']} settled "
        f"by hand. {links['none']} rows have no link: {why['no work']} name no work, or several, or notes, or authors and "
        f"a year that several records share, and {why['not found']} were not found. The reasons are in "
        "`src/papers.toml`. That an address holds the passage a file cites was not checked.",
        "**It is not the check.** The states are the repository's record of its own comparison. Nothing here "
        "opened a cited work.",
        f"**It is not all of the proof's citations.** {n_rel} files have a section “Relation to the literature”; "
        f"the table covers the checked paragraphs of {len(cited)} of them and the list names {unchecked[0]} more, "
        f"{in_new} of those in the folders of the argument. What the other heads cite, neither the document nor "
        "this diagram counts.",
        "**It says nothing of what is new.** The proof's documents sort its files into `Lib`, known results, and "
        "`New`, and call that a working classification; a citation in a head is a source or related work, not a "
        "claim about the result beside it.",
    ], "red", size=13.5, h=hu)
    return c
