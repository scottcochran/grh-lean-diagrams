#!/usr/bin/env python3
"""Write diagrams/src/lean-refs.json: what the proof's compiled declarations refer to, as Lean records it.

    uv run python tools/lean-refs.py --build <a built checkout's grh/> --raw <a file outside this repository> \\
        --export <the export> --nanoda <a folder> > diagrams/src/lean-refs.json

This is the one place a build of the proof is read. `--build` names the folder `grh/` of a checkout of the proof
at GRH_COMMIT in which `lake exe cache get` and `lake build` have been run (one to two hours on 12 cores; the
folder then holds about 8 GB). The posters do not need it: they read the file written here, and the build of the
posters checks that file against the source as it checks lean-tactics.json. No poster is drawn from a build.

tools/lean-refs.lean is run in that folder with the proof's own toolchain. It imports the 803 compiled modules and
prints, for every declaration in them, the declarations its type and its value refer to, and for each theorem of
Main.lean the axioms it reaches. That output is written to `--raw` (about 28 MB), or read from it when the file
is already there; its lines are sorted before they are hashed, so the order Lean printed them in does not count.
The proof's own `scripts/PrintAxioms.lean`, which is `#print axioms` for each of the five theorems, is run there
too, and what it prints is written beside the raw output, to `<raw>.axioms`, or read from it.

`--export` names a second reading of the same build, made beforehand: the export of the five theorems with all
they depend on, as the proof's README gives the command (4.5 GB, 17 minutes; `leanexport` is the program
lean4export, built for the toolchain):

    lake env leanexport Main -- riemannHypothesis riemannZeta_eq_zero_re LFunction_ne_zero_of_half_lt_re \\
        LFunction_eq_zero_re LFunction_eq_zero_re_of_isPrimitive > <the export>

Only the names it declares are read here, to compare them with the walk below. Its terms are not read here.

`--nanoda` names a folder that holds a run of the independent checker nanoda on that export, made beforehand: a
checkout of ammkrn/nanoda_lib at the commit the meta file records (`nanoda`), built with `cargo build --release`;
`nanoda-config.json`, the configuration it was run with; and `nanoda.log`, what it printed:

    /usr/bin/time -l nanoda_lib/target/release/nanoda_bin nanoda-config.json 2>&1 | tee nanoda.log

(2.4 minutes on 8 threads, 10.7 GB at its peak). This tool does not run the checker. It reads the verdict from
the log's first line and stops unless that line says every declaration was checked with no typechecker error,
their number is the number the export declares, the configuration names the export given here, and the log is
not older than the export. Nothing in the log names the export's hash: that the run was of these bytes rests on
the configuration's path and on the count.

It stops unless everything is what tools/meta-lean-refs.json records: the build folder at its `commit`, which
must be GRH_COMMIT, with no `.lean` file changed or untracked, and with nothing left for `lake build` to do; the
toolchain; Mathlib's commit in the manifest; the hash of tools/lean-refs.lean. To move any of them, change the
meta file first, run this, and update LEAN_REFS_SHA256 in diagrams/src/grh.py.

Words. A *constant* is a declaration of the compiled modules: what the source declares, and what Lean makes
beside it (constructors, recursors, projections, `_proof_1`, equation lemmas, matchers). A *declaration* is one
the posters' reader finds in the source text (grh.py). A declaration is *joined* to the constant of its file with
its name, a private name's prefix left out, or else to the one constant of its file whose name ends with the name
as written.

A constant is *used* by the five theorems when a walk from them reaches it: from a constant to every constant its
type or value refers to, from an inductive type to its constructors, from a constructor or a recursor to its
type. A declaration is used when its constant is. Declaration A *refers to* declaration B when A's constant
refers to B's in its type or value (for an inductive type, also in the types of its constructors), or reaches it
so through constants no declaration is joined to. So A refers to what its own `_proof_1` uses, and also to what
the type of a projection it applies mentions: it is at least what A's term names, and can be more.

The file holds summaries only:

- `files_sha256`, `files`: the hash and the number of the readable edition's `.lean` files, computed as
  tools/tactics.py computes them, so the build can check that the source it reads is the source that was built;
- `raw_sha256`: the hash of the sorted lines of the raw output;
- `constants`: how many, by kind, and how many of each kind are used;
- `theorems`: for each theorem of Main.lean the axioms it reaches and how many constants, the library's
  included, as tools/lean-refs.lean walked them; and `print_axioms`, the axioms Lean's `#print axioms` gives for
  it, in the order Lean prints them;
- `export`: the export's hash, the exporter and the Lean it names, how many names it declares and of which
  kinds, its axioms, how many of the proof's constants it declares, and where it and the walk differ: the
  constants it declares that the walk does not reach, by kind, and those the walk reaches that it does not
  declare, by name;
- `checked`: for each independent checker the export was given to, its name, version and commit, how many
  declarations it checked, the axioms it was told to permit, the kernel extensions it ran with, and any other
  message it printed;
- `declarations`: how many the reader finds, how many are joined by name and by the name as written, those not
  joined, and how many are used;
- `by_file`: per file `[constants, constants used, declarations joined, declarations used]`;
- `unused`: every joined declaration that is not used, with its kind, file and line;
- `chain`: the longest chain of declarations from `riemannHypothesis`, each referring to the next; among chains
  of that length, the one whose names come first;
- `graph_files`, the files and folders the meta file lists under `graph`, and `graph`: for every joined
  declaration of those files, the declarations of those files it refers to.

Standard library only, Python 3.12+.
"""
import collections
import hashlib
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "diagrams" / "src"))
import grh  # noqa: E402

META = ROOT / "tools" / "meta-lean-refs.json"
SCRIPT = ROOT / "tools" / "lean-refs.lean"
ROOTS = "Lib,New,Main,Statements"
_PRIVATE = re.compile(r"_private\.(?:.+?)\.0\.(.+)$")


def stop(msg):
    sys.exit("lean-refs.py: " + msg)


def run(cwd, *args):
    r = subprocess.run(list(args), cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        stop(f"{' '.join(args[:4])} failed in {cwd}: {(r.stderr or r.stdout).strip()[-600:]}")
    return r.stdout.strip()


def public(name):
    m = _PRIVATE.match(name)
    return m.group(1) if m else name


def check_build(build, meta, p):
    top = run(build, "git", "rev-parse", "--show-toplevel")
    if pathlib.Path(top) / grh.EDITION != build:
        stop(f"{build} is not the folder {grh.EDITION}/ of a checkout")
    if run(build, "git", "rev-parse", "HEAD") != meta["commit"] or p.full != meta["commit"]:
        stop(f"the build is at {run(build, 'git', 'rev-parse', 'HEAD')}, the posters at {p.full}, {META.name} has "
             f"{meta['commit']}")
    if run(build, "git", "status", "--porcelain", "--", "*.lean", "lakefile.toml", "lake-manifest.json",
           "lean-toolchain", "scripts"):
        stop(f"a .lean file or a file of the build's set-up in {build} differs from the commit or is untracked")
    toolchain = (build / "lean-toolchain").read_text(encoding="utf-8").strip()
    manifest = json.loads((build / "lake-manifest.json").read_text(encoding="utf-8"))
    mathlib = [q["rev"] for q in manifest["packages"] if q["name"] == "mathlib"]
    script = hashlib.sha256(SCRIPT.read_bytes()).hexdigest()
    got = {"toolchain": toolchain, "mathlib": mathlib[0] if len(mathlib) == 1 else None, "script_sha256": script}
    for k, v in got.items():
        if meta[k] != v:
            stop(f"{k} is {v}, {META.name} has {meta[k]}")
    run(build, "lake", "build", "--no-build")       # fails when a module is not built or is out of date


def read_raw(build, raw, modules, theorems):
    if not raw.exists():
        r = subprocess.run(["lake", "env", "lean", "--run", str(SCRIPT), ROOTS, ",".join(theorems), *modules],
                           cwd=build, capture_output=True)
        if r.returncode != 0:
            stop(f"lean-refs.lean failed: {r.stderr.decode()[-600:]}")
        raw.write_bytes(r.stdout)
    lines = sorted(raw.read_text(encoding="utf-8").splitlines())
    consts, axioms = {}, {}
    for line in lines:
        j = json.loads(line)
        if "of" in j:
            axioms[j["of"]] = j
        elif j["n"] in consts:
            stop(f"{raw} has {j['n']} twice")
        else:
            consts[j["n"]] = j
    return consts, axioms, hashlib.sha256(("\n".join(lines) + "\n").encode()).hexdigest()


def print_axioms(build, raw, theorems):
    """What `#print axioms` says of each theorem, from the proof's scripts/PrintAxioms.lean."""
    kept = raw.with_name(raw.name + ".axioms")
    if not kept.exists():
        kept.write_text(run(build, "lake", "env", "lean", "scripts/PrintAxioms.lean") + "\n", encoding="utf-8")
    said = dict(re.findall(r"^'(.+?)' depends on axioms: \[(.*?)\]$", kept.read_text(encoding="utf-8"), re.M))
    if sorted(said) != sorted(theorems):
        stop(f"{kept} does not give the axioms of the theorems of Main.lean: {sorted(said)}")
    return {t: [a.strip() for a in said[t].split(",") if a.strip()] for t in theorems}


def read_export(path):
    """-> what the export says of itself, {name: kind} for every name it declares, its hash. A line that declares
    is one whose first key is a kind of declaration; a line whose first key is `in` names a name."""
    kinds = (b"thm", b"def", b"axiom", b"opaque", b"quot", b"inductive")
    names, declared, digest, about = {0: ""}, {}, hashlib.sha256(), None
    with open(path, "rb") as f:
        for line in f:
            digest.update(line)
            key = line[2:line.index(b'"', 2)]
            if key == b"in":
                j = json.loads(line)
                pre, last = (j["str"]["pre"], j["str"]["str"]) if "str" in j else (j["num"]["pre"], str(j["num"]["i"]))
                names[j["in"]] = (names[pre] + "." if pre else "") + last
            elif key == b"meta":
                about = json.loads(line)["meta"]
            elif key in kinds:
                (k, v), = json.loads(line).items()
                parts = ([("inductive", x) for x in v["types"]] + [("ctor", x) for x in v["ctors"]]
                         + [("recursor", x) for x in v["recs"]]) if k == "inductive" else [(k, v)]
                for kind, x in parts:
                    if names[x["name"]] in declared:
                        stop(f"{path} declares {names[x['name']]} twice")
                    declared[names[x["name"]]] = kind
    if about is None:
        stop(f"{path} has no line that says what wrote it")
    return about, declared, digest.hexdigest()


def read_nanoda(folder, export, declared, meta):
    """-> what nanoda's run in `folder` says of the export, or stop."""
    config = json.loads((folder / "nanoda-config.json").read_text(encoding="utf-8"))
    log = folder / "nanoda.log"
    commit = run(folder / "nanoda_lib", "git", "rev-parse", "HEAD")
    if commit != meta["nanoda"] or run(folder / "nanoda_lib", "git", "status", "--porcelain", "--", "src", "Cargo.toml",
                                       "Cargo.lock"):
        stop(f"{folder}/nanoda_lib is at {commit} or is changed; {META.name} has {meta['nanoda']}")
    version = re.search(r'^version = "([^"]+)"', (folder / "nanoda_lib" / "Cargo.toml").read_text(encoding="utf-8"),
                        re.M).group(1)
    if pathlib.Path(config["export_file_path"]).resolve() != export or config.get("use_stdin"):
        stop(f"{folder}/nanoda-config.json names {config['export_file_path']}, not {export}")
    if log.stat().st_mtime < export.stat().st_mtime:
        stop(f"{log} is older than {export}: run the checker again")
    lines = log.read_text(encoding="utf-8").splitlines()
    m = re.match(r"Checked (\d+) declarations with no typechecker errors(?:, (\d+) pretty printer errors: \[)?", lines[0])
    if not m or int(m.group(1)) != len(declared):
        stop(f"{log} begins {lines[0]!r}; the export declares {len(declared)}")
    other = []
    if m.group(2):
        other = [ln.strip().strip(",").strip('"') for ln in lines[1:1 + int(m.group(2))]]
    if not config.get("unpermitted_axiom_hard_error", True) or config.get("unsafe_permit_all_axioms"):
        stop(f"{folder}/nanoda-config.json lets an axiom outside its list pass")
    return {"checker": "nanoda_lib", "version": version, "commit": commit, "declarations": int(m.group(1)),
            "typechecker_errors": 0, "permitted_axioms": sorted(config["permitted_axioms"]),
            "nat_extension": bool(config.get("nat_extension")), "string_extension": bool(config.get("string_extension")),
            "other_messages": other}


def main():
    args = sys.argv[1:]
    if len(args) != 8 or [args[i] for i in (0, 2, 4, 6)] != ["--build", "--raw", "--export", "--nanoda"]:
        stop("usage: lean-refs.py --build <a built checkout's grh/> --raw <file> --export <file> --nanoda <folder> "
             "> diagrams/src/lean-refs.json")
    build, raw, export, nanoda = (pathlib.Path(args[i]).resolve() for i in (1, 3, 5, 7))
    if ROOT in raw.parents or ROOT in export.parents or ROOT in nanoda.parents:
        stop("--raw, --export and --nanoda must be outside this repository")
    if not export.is_file():
        stop(f"no export at {export}: the head of this file gives the command that writes it")
    meta = json.loads(META.read_text(encoding="utf-8"))
    p = grh.load()                                   # fails unless the posters' checkout is at GRH_COMMIT
    check_build(build, meta, p)
    theorems = [t["name"] for t in p.main["theorems"]]
    modules = sorted(f.module for f in p.files.values())
    consts, axioms, raw_sha = read_raw(build, raw, modules, theorems)
    if sorted(axioms) != sorted(theorems) or {c["m"] for c in consts.values()} - set(modules):
        stop(f"{raw} was not written for these theorems and modules: delete it and run again")

    # the walk from the five theorems, over constants
    ctors = collections.defaultdict(list)
    for n, c in consts.items():
        if c["k"] == "ctor":
            ctors[n.rsplit(".", 1)[0]].append(n)

    def refs(n):
        c = consts[n]
        out = c["t"] + c["v"]
        if c["k"] == "inductive":
            out = out + ctors[n]
        elif c["k"] in ("ctor", "recursor"):
            out = out + [n.rsplit(".", 1)[0]]
        return out

    used, todo = set(theorems), list(theorems)
    while todo:
        for y in refs(todo.pop()):
            if y not in used:
                if y not in consts:
                    stop(f"a reference to {y}, which is no constant of the modules")
                used.add(y)
                todo.append(y)

    # join the reader's declarations to constants, file by file
    by_module = collections.defaultdict(dict)
    for n, c in consts.items():
        if public(n) in by_module[c["m"]]:
            stop(f"{c['m']} has two constants named {public(n)}")
        by_module[c["m"]][public(n)] = n
    const_of, decl_of, unjoined, by_suffix = {}, {}, [], 0      # Decl -> constant; constant -> Decl
    decls = [d for f in p.files.values() for d in f.decls]
    for f in sorted(p.files.values(), key=lambda f: f.path):
        here = by_module[f.module]
        for d in f.decls:
            n = here.get(d.name)
            if n is None:
                cand = [c for k, c in here.items() if k == d.written or k.endswith("." + d.written)]
                if len(cand) == 1 and cand[0] not in decl_of:
                    n, by_suffix = cand[0], by_suffix + 1
            if n is None or n in decl_of:
                unjoined.append({"declaration": d.name, "kind": d.kind, "file": f.path, "line": d.line})
            else:
                const_of[d], decl_of[n] = n, d

    # what a declaration refers to: joined declarations, met through constants that are none
    def mentions(n):
        """Types and values, and for an inductive type what its constructors' types refer to."""
        c = consts[n]
        out = c["t"] + c["v"]
        if c["k"] == "inductive":
            out = out + [y for k in ctors[n] for y in consts[k]["t"] if y != n]
        return out

    def through(n, memo={}):
        """The joined declarations a constant that is none reaches, through others that are none."""
        if n not in memo:
            memo[n] = set()
            for y in mentions(n):
                memo[n] |= {y} if y in decl_of else through(y)
        return memo[n]

    sys.setrecursionlimit(100000)
    refers = {}                                      # joined declaration's constant -> those it refers to
    for o in decl_of:
        out = set()
        for y in mentions(o):
            out |= {y} if y in decl_of else through(y)
        refers[o] = sorted(out - {o})

    # the longest chain from riemannHypothesis
    depth, state = {}, {}

    def deepest(n):
        if state.get(n) == 1:
            stop(f"the declarations refer to each other in a circle at {n}")
        if n not in depth:
            state[n] = 1
            best = min((deepest(y) for y in refers[n]), default=(0, []),
                       key=lambda c: (-c[0], [decl_of[x].name for x in c[1]]))
            depth[n] = (best[0] + 1, [n] + best[1])
            state[n] = 2
        return depth[n]

    start = by_module["Main"]["riemannHypothesis"]
    chain = deepest(start)[1]

    def entry(n):
        d = decl_of[n]
        return {"declaration": d.name, "kind": d.kind, "file": d.file, "line": d.line}

    kinds = collections.Counter(c["k"] for c in consts.values())
    kinds_used = collections.Counter(consts[n]["k"] for n in used)
    by_file = {}
    for f in sorted(p.files.values(), key=lambda f: f.path):
        cs = by_module[f.module].values()
        ds = [const_of[d] for d in f.decls if d in const_of]
        by_file[f.path] = [len(cs), sum(n in used for n in cs), len(ds), sum(n in used for n in ds)]
    prefixes = meta["graph"]
    drawn = sorted((n for n, d in decl_of.items()
                    if any(d.file == q or d.file.startswith(q + "/") for q in prefixes)),
                   key=lambda n: (decl_of[n].file, decl_of[n].line))
    names = {n: decl_of[n].name for n in drawn}
    if len(set(names.values())) != len(names):
        stop("two declarations of the graph's files have one name")

    files = grh.lean_files(grh.EDITION)
    out = dict(meta)
    out["what"] = ("what the compiled declarations of the proof refer to, read from a build of it at the commit; "
                   "the posters are not drawn from a build and check this file against the source")
    out["files_sha256"], out["files"] = grh.files_sha256(grh.EDITION, files), len(files)
    out["raw_sha256"] = raw_sha
    out["constants"] = {"all": len(consts), "used": len(used),
                        "kinds": {k: [kinds[k], kinds_used[k]] for k in sorted(kinds)}}
    printed = print_axioms(build, raw, theorems)
    out["theorems"] = [{"theorem": t, "axioms": axioms[t]["axioms"], "reached": axioms[t]["reached"],
                        "print_axioms": printed[t]} for t in theorems]
    about, declared, export_sha = read_export(export)
    if about["lean"]["version"] != meta["toolchain"].rsplit(":v", 1)[-1]:
        stop(f"{export} was written with Lean {about['lean']['version']}, the build with {meta['toolchain']}")
    missing = [t for t in theorems if t not in declared]
    if missing:
        stop(f"{export} does not declare {missing}: it is not the export of the five theorems")
    ours = {n for n in declared if n in consts}
    more = collections.Counter(consts[n]["k"] for n in ours - used)
    kinds_export = collections.Counter(declared.values())
    out["export"] = {"sha256": export_sha, "exporter": about["exporter"], "lean": about["lean"],
                     "declarations": len(declared), "kinds": dict(sorted(kinds_export.items())),
                     "axioms": sorted(n for n, k in declared.items() if k == "axiom"),
                     "of_the_proof": len(ours), "not_walked": dict(sorted(more.items())),
                     "walked_not_declared": sorted(used - ours)}
    out["checked"] = [read_nanoda(nanoda, export, declared, meta)]
    out.pop("nanoda")
    n_used = sum(n in used for n in decl_of)
    out["declarations"] = {"read": len(decls), "joined": len(decl_of), "joined_as_written": by_suffix,
                           "unjoined": unjoined, "used": n_used, "unused": len(decl_of) - n_used}
    out["by_file"] = by_file
    out["unused"] = [entry(n) for n in sorted((n for n in decl_of if n not in used),
                                              key=lambda n: (decl_of[n].file, decl_of[n].line))]
    out["chain"] = [entry(n) for n in chain]
    out["graph_files"] = out.pop("graph")
    out["graph"] = {names[n]: sorted(names[y] for y in refers[n] if y in names) for n in drawn}
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
