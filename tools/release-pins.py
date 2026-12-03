#!/usr/bin/env python3
"""Write a release's pins.json: the tag, the pin of the proof and the commit it resolves to, the editions read,
the re-read hash, the derived files with what each was counted or read with, the commit of this repository, the generator's
Python, and the workflow run.

    python3 tools/release-pins.py TAG GRH_COMMIT FULL_COMMIT > pins.json

Run by .github/workflows/release.yml, which reads GRH_COMMIT from diagrams/src/grh.py and resolves it through the
GitHub API. The editions (EDITION, COMPACT), README_SHA256, LEAN_TACTICS_SHA256 and LEAN_REFS_SHA256 are read here
from diagrams/src/grh.py, as text; what the tactics file was counted with from tools/meta-tactics.json, and what
the references file was read with from tools/meta-lean-refs.json. It stops unless each derived file hashes to its
pin and its meta file's commit is FULL_COMMIT, so that a release cannot record a derived file other than the one
its posters were drawn from. The commit of this
repository and the run come from the workflow's environment (GITHUB_SHA, GITHUB_RUN_ID, GITHUB_SERVER_URL,
GITHUB_REPOSITORY); outside a workflow they are written as "local". The Pages site serves the file, and its
deploy job reads the tag back from it. `proof.edition` is kept as it was in v0.1.0 to v0.3.0, the edition every
poster reads; `proof.editions` lists every edition a poster reads. Standard library only.
"""
import hashlib
import json
import os
import pathlib
import platform
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PINS = ROOT / "diagrams" / "src" / "grh.py"
TACTICS = ROOT / "diagrams" / "src" / "lean-tactics.json"
META = ROOT / "tools" / "meta-tactics.json"
REFS = ROOT / "diagrams" / "src" / "lean-refs.json"
META_REFS = ROOT / "tools" / "meta-lean-refs.json"


def pin_of(name, pattern):
    """The value grh.py assigns to `name`, read from its text as the workflows read GRH_COMMIT."""
    m = re.search(rf'^{name} = "({pattern})"', PINS.read_text(encoding="utf-8"), re.M)
    if not m:
        sys.exit(f"release-pins: {PINS.relative_to(ROOT)} assigns no {name}")
    return m.group(1)


def main(tag, pin, full):
    env = os.environ
    here = (f"{env.get('GITHUB_SERVER_URL', 'https://github.com')}/"
            f"{env.get('GITHUB_REPOSITORY', 'scottcochran/grh-lean-diagrams')}")
    sha, run = env.get("GITHUB_SHA", "local"), env.get("GITHUB_RUN_ID", "local")
    edition, compact = pin_of("EDITION", r"[\w.-]+"), pin_of("COMPACT", r"[\w.-]+")
    readme, tactics = pin_of("README_SHA256", "[0-9a-f]{64}"), pin_of("LEAN_TACTICS_SHA256", "[0-9a-f]{64}")
    held = hashlib.sha256(TACTICS.read_bytes()).hexdigest()
    meta = json.loads(META.read_text(encoding="utf-8"))
    if held != tactics:
        sys.exit(f"release-pins: {TACTICS.relative_to(ROOT)} hashes to {held}, LEAN_TACTICS_SHA256 is {tactics}")
    if meta["commit"] != full:
        sys.exit(f"release-pins: {META.relative_to(ROOT)} was counted at {meta['commit']}, the pin resolves to {full}")
    refs = pin_of("LEAN_REFS_SHA256", "[0-9a-f]{64}")
    held = hashlib.sha256(REFS.read_bytes()).hexdigest()
    meta_refs = json.loads(META_REFS.read_text(encoding="utf-8"))
    if held != refs:
        sys.exit(f"release-pins: {REFS.relative_to(ROOT)} hashes to {held}, LEAN_REFS_SHA256 is {refs}")
    if meta_refs["commit"] != full:
        sys.exit(f"release-pins: {META_REFS.relative_to(ROOT)} was read at {meta_refs['commit']}, the pin resolves "
                 f"to {full}")
    print(json.dumps({
        "tag": tag,
        "proof": {"pin": pin, "commit": full, "edition": edition, "editions": [edition, compact],
                  "url": f"https://github.com/lsernau/grh-lean/commit/{full}"},
        "reread": {"README_SHA256": {"sha256": readme, "file": f"{edition}/README.md"}},
        "derived": {"LEAN_TACTICS_SHA256": {"sha256": tactics, "file": TACTICS.relative_to(ROOT).as_posix(),
                                            "counted": meta},
                    "LEAN_REFS_SHA256": {"sha256": refs, "file": REFS.relative_to(ROOT).as_posix(),
                                         "read": meta_refs}},
        "generator": {"commit": sha, "url": f"{here}/commit/{sha}"},
        "python": platform.python_version(),
        "run": {"id": run, "url": f"{here}/actions/runs/{run}"},
    }, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
