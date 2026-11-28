#!/usr/bin/env python3
"""Write a release's pins.json: the tag, the pin of the proof and the commit it resolves to, the commit of this
repository, the generator's Python, and the workflow run.

    python3 tools/release-pins.py TAG GRH_COMMIT FULL_COMMIT > pins.json

Run by .github/workflows/release.yml, which reads GRH_COMMIT from diagrams/src/grh.py and resolves it through the
GitHub API. The commit of this repository and the run come from the workflow's environment (GITHUB_SHA,
GITHUB_RUN_ID, GITHUB_SERVER_URL, GITHUB_REPOSITORY); outside a workflow they are written as "local". The Pages
site serves the file, and its deploy job reads the tag back from it. Standard library only.
"""
import json
import os
import platform
import sys


def main(tag, pin, full):
    env = os.environ
    here = f"{env.get('GITHUB_SERVER_URL', 'https://github.com')}/{env.get('GITHUB_REPOSITORY', 'scottcochran/grh-lean-diagrams')}"
    sha, run = env.get("GITHUB_SHA", "local"), env.get("GITHUB_RUN_ID", "local")
    print(json.dumps({
        "tag": tag,
        "proof": {"pin": pin, "commit": full, "edition": "grh",
                  "url": f"https://github.com/lsernau/grh-lean/commit/{full}"},
        "generator": {"commit": sha, "url": f"{here}/commit/{sha}"},
        "python": platform.python_version(),
        "run": {"id": run, "url": f"{here}/actions/runs/{run}"},
    }, indent=1))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
