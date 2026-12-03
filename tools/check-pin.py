#!/usr/bin/env python3
"""Say whether the proof's repository has moved past the pin, and whether the pins still hold there.

    python3 tools/check-pin.py

Reads GRH_COMMIT, REPO, EDITION, COMPACT and README_SHA256 from diagrams/src/grh.py, as text, and asks GitHub through the
gh CLI (signed in, or with GH_TOKEN set). Needs no checkout of the proof and changes nothing. It reports:

  - the commit GRH_COMMIT names in REPO, and the head of REPO's default branch;
  - the commits of that branch the pin does not have, and how many of the files they change are where the
    posters read (the two editions' folders and the top of the repository);
  - whether the edition's README.md at the pin hashes to README_SHA256, and, when the branch has moved, whether
    the file is the same at its head, so that it is known whether R1's subtitle and band 5 are to be re-read.

Exit 0: the branch's head is the pin, and the hash holds. Exit 1: the branch has commits the pin does not have,
or no longer holds the pin, or GRH_COMMIT names no commit there, or the hash does not hold. Exit 2: GitHub could
not be asked, or grh.py does not assign a pin; nothing is known. .github/workflows/sources.yml runs this daily.
It only reports: a move is taken in with the proof-posters:moving-pins skill. Standard library only.
"""
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
PINS = ROOT / "diagrams" / "src" / "grh.py"
SHOWN = 20          # the most commits listed, the newest
LISTED = 300        # GitHub lists no more changed files than this for a comparison


class Unknown(Exception):
    """GitHub could not be asked, or grh.py does not say what to ask."""


def pin(name, pattern):
    """The value grh.py assigns to `name`, read from its text as the workflows read GRH_COMMIT."""
    m = re.search(rf'^{name} = "({pattern})"', PINS.read_text(encoding="utf-8"), re.M)
    if not m:
        raise Unknown(f"{PINS.relative_to(ROOT)} assigns no {name}")
    return m.group(1)


def gh(path, raw=False):
    """GitHub's answer to a GET of `path`: JSON, or with `raw` a file's bytes. None where GitHub has nothing."""
    args = ["gh", "api", path] + (["-H", "Accept: application/vnd.github.raw"] if raw else [])
    try:
        r = subprocess.run(args, capture_output=True)
    except FileNotFoundError:
        raise Unknown("the gh CLI is not installed") from None
    if r.returncode:
        err = r.stderr.decode("utf-8", "replace").strip()
        if "HTTP 404" in err or "HTTP 422" in err:
            return None
        raise Unknown(f"gh api {path}: {err or 'failed'}")
    return r.stdout if raw else json.loads(r.stdout)


def readme_hash(repo, edition, sha):
    """The SHA-256 of the edition's README.md at a commit, or None if the commit has no such file."""
    body = gh(f"repos/{repo}/contents/{edition}/README.md?ref={sha}", raw=True)
    return None if body is None else hashlib.sha256(body).hexdigest()


def line(commit):
    c = commit["commit"]
    return f"  {commit['sha'][:10]}  {c['committer']['date'][:10]}  {c['message'].splitlines()[0]}"


def main():
    commit, repo = pin("GRH_COMMIT", "[0-9a-f]+"), pin("REPO", r"[\w.-]+/[\w.-]+")
    edition, recorded = pin("EDITION", r"[\w.-]+"), pin("README_SHA256", "[0-9a-f]{64}")
    compact = pin("COMPACT", r"[\w.-]+")        # the other edition, which F4 reads
    readme = f"{edition}/README.md"

    info = gh(f"repos/{repo}")
    if info is None:
        raise Unknown(f"GitHub has no repository {repo}")
    branch = info["default_branch"]

    at = gh(f"repos/{repo}/commits/{commit}")
    if at is None:
        print(f"GRH_COMMIT = {commit} names no commit of {repo}.")
        print("MOVED: the pin is gone from the proof's repository. The posters check can no longer check the proof "
              "out at it.")
        return 1
    full = at["sha"]
    print(f"GRH_COMMIT = {commit} names {full} of {repo}, committed {at['commit']['committer']['date'][:10]}.")

    head = gh(f"repos/{repo}/commits/{urllib.parse.quote(branch, safe='')}")
    if head is None:
        raise Unknown(f"GitHub has no commit for {repo}'s default branch, {branch}")
    head = head["sha"]

    moved = None
    if head == full:
        print(f"{branch}, the default branch, is at the pin: no commit is newer.")
    else:
        cmp = gh(f"repos/{repo}/compare/{full}...{head}")
        if cmp is None:
            raise Unknown(f"GitHub does not compare {full[:10]} with {head[:10]}")
        ahead, behind = cmp["ahead_by"], cmp["behind_by"]
        print(f"{branch}, the default branch, is at {head}.")
        if behind:
            lost = (f"{behind} commit{'s' * (behind != 1)} of the pin's history "
                    f"{'is' if behind == 1 else 'are'} not in it")
            moved = f"{branch} no longer holds the pin: {lost}, and it has {ahead} the pin does not have"
            print(f"It does not hold the pin ({cmp['status']}): {lost}.")
        else:
            moved = f"{repo} has {ahead} commit{'s' * (ahead != 1)} past GRH_COMMIT"
        commits = cmp["commits"]
        some = f"GitHub lists {len(commits)} of them; " if len(commits) < ahead else ""
        print(f"{ahead} commit{'s' * (ahead != 1)} the pin does not have"
              + (f": {some}the last {SHOWN} listed:" if len(commits) > SHOWN else ":"))
        for c in commits[-SHOWN:]:
            print(line(c))
        files = [f["filename"] for f in cmp.get("files") or []]
        read = [f for f in files if f.startswith((edition + "/", compact + "/")) or "/" not in f]
        if len(files) >= LISTED:
            print(f"{LISTED} or more files changed, of which GitHub lists {len(files)}: {len(read)} of those are "
                  f"under {edition}/ or {compact}/ or at the top of the repository, where the posters read.")
        else:
            print(f"{len(files)} file{'s' * (len(files) != 1)} changed, {len(read)} of them under {edition}/ or "
                  f"{compact}/ or at the top of the repository, where the posters read.")

    held = readme_hash(repo, edition, full)
    if held != recorded:
        print(f"README_SHA256 = {recorded[:12]}… is not {readme} at the pin, which "
              + (f"hashes to {held}." if held else "is not there."))
        print("MOVED: the recorded hash does not hold at the pin. The build fails on it.")
        return 1
    print(f"README_SHA256 = {recorded[:12]}… is {readme} at the pin.")
    if moved:
        now = readme_hash(repo, edition, head)
        if now == recorded:
            print(f"At {branch}'s head the file is the same: a move leaves README_SHA256 as it is.")
        else:
            print(f"At {branch}'s head the file " + ("differs" if now else "is gone")
                  + ": a move means re-reading R1's subtitle and the cards of its band 5 against it.")
        print(f"MOVED: {moved}. The posters are still those of the pin, and the posters check still passes. "
              "To take the move in, see the proof-posters:moving-pins skill.")
        return 1
    print("The pins hold.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 1:
        sys.exit(__doc__)
    try:
        sys.exit(main())
    except Unknown as e:
        print(f"NOT CHECKED: {e}")
        sys.exit(2)
