#!/usr/bin/env python3
"""Write diagrams/src/lean-tactics.json: the tactic steps written in the proof's Lean source, counted from its text.

    uv run python tools/tactics.py --skill <the plugin's skills/reading-tactics> > diagrams/src/lean-tactics.json

Reads every `.lean` file of both editions (`grh/` and `grh-compact/`) in the checkout of the proof with the
proof-posters plugin's count-tactics.py, whose docstring states the lexical rule and where it is wrong, and sorts
the words by tools/tactic-families.toml, this repository's copy of the plugin's families file with words added.
No Lean is built and nothing is elaborated: the counts are of words in the text. The plugin is not part of this
repository, which is why the posters read a file written here and not the source: --skill names the directory of
its reading-tactics skill (under ~/.claude/plugins/cache/riemann-diagrams/proof-posters/<version>/skills/).

It stops unless everything is what tools/meta-tactics.json records: the checkout at its `commit`, which must be
GRH_COMMIT, with no `.lean` file changed or untracked; the script's rule number; the hash of the script; the hash
of the families file. To move any of them, change the meta file first, run this, and update LEAN_TACTICS_SHA256
in diagrams/src/grh.py; F5 and F6 then say what they no longer expect.

The file holds summaries only. Under `editions`, for each edition:

- `files_sha256`: the SHA-256 of one `<sha256>  <path>` line per file read, in path order, the path from the top
  of the checkout. The build computes it again from the files it reads, so the file cannot stand for other bytes;
- `totals`, as count-tactics.py gives them, with `tactic_declarations` (declarations with at least one step) and
  `unclassified_words`;
- `families`: per family its sentence, the words added in this repository, its steps, the declarations with at
  least one of its steps, every word of it that was seen with its steps and declarations, and its words never
  seen;
- `unclassified`, the UNCLASSIFIED_TOP words no family holds with the most steps, and `unclassified_rest`, the
  steps and words beyond them; `attributes`, the ATTRIBUTES_TOP written most;
- `areas`: per folder (AREA below) its files, declarations, declarations with a `by`, steps, steps by family and
  unclassified steps;
- `histogram`: the declarations with at least one step, by how many steps they have, in the buckets BUCKETS;
- `findings`: every step of the families FINDINGS, with its word, file, declaration and line.

And for the readable edition alone, which the other posters draw:

- `subareas`, as `areas`, one directory deeper;
- `longest`: the LONGEST declarations with the most steps (steps, then file, then line), with file, line and
  steps by family;
- `named`: the declarations the documents name for the last step (the rows of INDEX.md's table "The last step")
  and the theorems of Main.lean, each with its file, line, steps and steps by family, or `absent` when the rule
  names no declaration so.

The area of a file is its folder as the posters use the word: the first two components of its path under `src`
(`New/Reduction`), or the file itself at the top (`New/Main`, `Main`); a file outside `src` is its path. Standard
library only, Python 3.12+.
"""
import collections
import hashlib
import importlib.util
import json
import pathlib
import re
import subprocess
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "diagrams" / "src"))
import grh  # noqa: E402

FAMILIES = ROOT / "tools" / "tactic-families.toml"
META = ROOT / "tools" / "meta-tactics.json"
UNCLASSIFIED_TOP = 45
ATTRIBUTES_TOP = 16
LONGEST = 24
BUCKETS = [1, 2, 4, 8, 16, 32, 64, 128, 256]   # lower bounds: 1, 2–3, 4–7, …, 256 and more
FINDINGS = ("trust", "left-in")


def area(rel):
    """-> (folder, the directory one deeper or None), for a path from the top of an edition."""
    parts = rel[:-len(".lean")].split("/")
    if parts[0] != "src":
        return "/".join(parts), None
    parts = parts[1:]
    if len(parts) <= 2:
        return "/".join(parts), None
    return "/".join(parts[:2]), ("/".join(parts[:3]) if len(parts) > 3 else "/".join(parts[:2]) + " (top level)")


def git(path, *args):
    r = subprocess.run(["git", "-C", str(path), *args], capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"tactics.py: git {' '.join(args)} failed in {path}: {r.stderr.strip()}")
    return r.stdout.strip()


def ranked(counter):
    return sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))


def lean_files(edition):
    top = grh.CHECKOUT / edition
    return sorted(f for f in top.glob("**/*.lean") if f.is_file() and ".lake" not in f.relative_to(top).parts)


def count(ct, data, family, edition, full, names):
    combinators = set(data["families"]["combinators"]["tactics"])
    ignore = set(data["ignore"]["words"])
    words, word_decls, fam_decls, attributes = (collections.Counter() for _ in range(4))
    areas = collections.defaultdict(collections.Counter)
    subareas = collections.defaultdict(collections.Counter)
    hist = collections.Counter()
    longest, findings, declared, digest = [], [], {}, hashlib.sha256()
    n_decl = n_by = n_tac = n_sorry = 0
    files = lean_files(edition)
    for f in files:
        rel = f.relative_to(grh.CHECKOUT / edition).as_posix()
        raw = f.read_bytes()
        digest.update(f"{hashlib.sha256(raw).hexdigest()}  {edition}/{rel}\n".encode())
        text = ct.blank(raw.decode("utf-8"))
        n_sorry += len(re.findall(r"(?<![A-Za-z0-9_'.])sorry(?![A-Za-z0-9_'?!])", text))
        for m in ct.ATTRIBUTE.finditer(text):
            for part in m.group(1).split(","):
                ws = [w for w in part.split() if w not in ("local", "scoped")]
                if ws:
                    attributes[ws[0]] += 1
        a, sub = area(rel)
        tallies = [areas[a]] + ([subareas[sub]] if sub else [])
        for t in tallies:
            t["files"] += 1
        for kind, name, line, body in ct.declarations(text):
            heads, has_by = ct.steps(body, family, combinators, ignore)
            n_decl += 1
            n_by += has_by
            c = collections.Counter(heads)
            byfam = collections.Counter()
            for w, n in c.items():
                byfam[family.get(w, "unclassified")] += n
            declared.setdefault(name, []).append({"file": rel, "line": line, "kind": kind, "steps": len(heads),
                                                  "families": dict(sorted(byfam.items()))})
            for t in tallies:
                t["declarations"] += 1
                t["with_by"] += has_by
                t["steps"] += len(heads)
                for k, n in byfam.items():
                    t["family:" + k] += n
            if not heads:
                continue
            n_tac += 1
            words.update(c)
            word_decls.update(c.keys())
            fam_decls.update(byfam.keys())
            hist[max(b for b in BUCKETS if b <= len(heads))] += 1
            longest.append((-len(heads), rel, line, name, dict(sorted(byfam.items()))))
            longest = sorted(longest)[:LONGEST]
            for w in sorted(c):
                if family.get(w) in FINDINGS:
                    findings.append({"word": w, "family": family[w], "file": rel, "declaration": name, "line": line,
                                     "steps": c[w]})

    fams = {}
    for name, entry in data["families"].items():
        seen = {w: {"steps": words[w], "declarations": word_decls[w]} for w in entry["tactics"] if words[w]}
        fams[name] = {"say": entry["say"], "added": entry["added"], "steps": sum(v["steps"] for v in seen.values()),
                      "declarations": fam_decls[name],
                      "words": dict(sorted(seen.items(), key=lambda kv: (-kv[1]["steps"], kv[0]))),
                      "never": [w for w in entry["tactics"] if not words[w]]}
    uncl = ranked(collections.Counter({w: n for w, n in words.items() if w not in family}))
    classified = sum(v["steps"] for v in fams.values())

    def tally(t):
        return {"files": t["files"], "declarations": t["declarations"], "with_by": t["with_by"], "steps": t["steps"],
                "unclassified": t["family:unclassified"],
                "families": {k: t["family:" + k] for k in fams if t["family:" + k]}}

    out = {"files_sha256": digest.hexdigest()}
    out["totals"] = {"files": len(files), "declarations": n_decl, "declarations_with_by": n_by,
                     "tactic_declarations": n_tac, "steps": sum(words.values()), "classified": classified,
                     "unclassified": sum(words.values()) - classified, "unclassified_words": len(uncl),
                     "sorry_tokens": n_sorry}
    out["families"] = dict(sorted(fams.items(), key=lambda kv: (-kv[1]["steps"], kv[0])))
    out["unclassified"] = [{"word": w, "steps": n, "declarations": word_decls[w]} for w, n in uncl[:UNCLASSIFIED_TOP]]
    out["unclassified_rest"] = {"words": len(uncl[UNCLASSIFIED_TOP:]),
                                "steps": sum(n for _, n in uncl[UNCLASSIFIED_TOP:])}
    out["attributes"] = [{"attribute": w, "uses": n} for w, n in ranked(attributes)[:ATTRIBUTES_TOP]]
    out["areas"] = {k: tally(areas[k]) for k in sorted(areas)}
    out["histogram"] = [{"from": b, "declarations": hist[b]} for b in BUCKETS]
    out["findings"] = sorted(findings, key=lambda x: (x["family"], x["file"], x["line"], x["word"]))
    if full:
        out["subareas"] = {k: tally(subareas[k]) for k in sorted(subareas)}
        out["longest"] = [{"declaration": name, "file": rel, "line": line, "steps": -n, "families": byfam}
                          for n, rel, line, name, byfam in longest]
        named = []
        for what, name, file in names:
            got = [d for d in declared.get(name, []) if d["file"] == f"src/{file}.lean"]
            named.append({"what": what, "declaration": name, **(got[0] if len(got) == 1 else
                                                                {"file": f"src/{file}.lean", "absent": True})})
        out["named"] = named
    return out


def main():
    args = sys.argv[1:]
    if len(args) != 2 or args[0] != "--skill":
        sys.exit(__doc__.split("\n\n")[1])
    skill = pathlib.Path(args[1]).expanduser().resolve()
    meta = json.loads(META.read_text(encoding="utf-8"))
    script = skill / "scripts" / "count-tactics.py"
    spec = importlib.util.spec_from_file_location("count_tactics", script)
    ct = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ct)
    fam_sha = hashlib.sha256(FAMILIES.read_bytes()).hexdigest()
    script_sha = hashlib.sha256(script.read_bytes()).hexdigest()
    if (ct.RULE, script_sha, fam_sha) != (meta["rule"], meta["script_sha256"], meta["families_sha256"]):
        sys.exit(f"tactics.py: rule {ct.RULE}, script {script_sha[:12]}… and families {fam_sha[:12]}…; "
                 f"{META.name} has rule {meta['rule']}, {meta['script_sha256'][:12]}… and "
                 f"{meta['families_sha256'][:12]}…")
    p = grh.load()                       # fails unless the checkout is at GRH_COMMIT
    if p.full != meta["commit"] or git(grh.CHECKOUT, "rev-parse", "HEAD") != meta["commit"]:
        sys.exit(f"tactics.py: the checkout is at {p.full}, {META.name} has {meta['commit']}")
    if git(grh.CHECKOUT, "status", "--porcelain", "--", "*.lean"):
        sys.exit(f"tactics.py: a .lean file in {grh.CHECKOUT} differs from the commit or is untracked")

    # the declarations the documents name for the last step, and the theorems of Main.lean
    names = []
    for row in p.last_step:
        for n in row["names"]:
            names.append(("INDEX.md, the last step", p.decl(n, row["file"]).name, row["file"]))
    names += [("Main.lean", t["name"], "Main") for t in p.main["theorems"]]

    data, family = ct.load_families(FAMILIES)
    out = dict(meta)
    out["what"] = ("tactic steps counted from Lean source text by a lexical rule; nothing was elaborated or built")
    out["editions"] = {e: count(ct, data, family, e, e == grh.EDITION, names) for e in (grh.EDITION, grh.COMPACT)}
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
