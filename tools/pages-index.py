#!/usr/bin/env python3
"""Write the index page of the Pages site for a release.

    python3 tools/pages-index.py TAG > site/index.html

Run by .github/workflows/pages.yml from a checkout of the tag. The page is diagrams/README.md at the tag, rendered
by GitHub's Markdown API (through the gh CLI, so GH_TOKEN must be set), above the list of the release's posters
from diagrams/manifest.json. The README's links are relative to diagrams/: a poster's resolves on the site under
diagrams/; anything else (a Markdown file, a directory, the NOTICE) goes to the repository on GitHub at the tag,
which a reader without access to the repository cannot open while it is private. Standard library only.
"""
import html
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPO = "https://github.com/scottcochran/grh-lean-diagrams"
STYLE = ('body{font:16px/1.5 -apple-system,Helvetica,Arial,sans-serif;max-width:56rem;margin:2rem auto;'
         'padding:0 1rem;color:#1f2328;background:#fff} li{margin:.4rem 0} h1,h2,h3{line-height:1.25}'
         'img{max-width:100%;height:auto}'
         'code{font-size:.9em;background:#f3f4f6;padding:.1em .3em;border-radius:4px}'
         'pre{background:#f3f4f6;padding:.8rem;overflow:auto} pre code{background:none;padding:0}'
         'table{border-collapse:collapse;display:block;overflow:auto}'
         'th,td{border:1px solid #d0d7de;padding:.3rem .6rem;vertical-align:top;text-align:left}'
         '.release{border-left:4px solid #d0d7de;padding-left:.8rem}'
         '@media (prefers-color-scheme:dark){body{background:#0d1117;color:#e6edf3} a{color:#4493f8}'
         'code,pre{background:#161b22} th,td,.release{border-color:#30363d}}')


def links(md, tag):
    """The README's relative links, sent to the site (a poster) or to the repository at the tag (anything else)."""
    def target(m):
        t = m.group(1)
        if re.match(r"(https?:|/|#|mailto:)", t):
            return m.group(0)
        if t.endswith(".svg"):
            return f"](diagrams/{t})"
        path = re.sub(r"^(\.\./)+", "", t) if t.startswith("../") else f"diagrams/{t}"
        kind = "tree" if path.endswith("/") else "blob"
        return f"]({REPO}/{kind}/{tag}/{path.rstrip('/')})"
    return re.sub(r"\]\(([^)\s]+)\)", target, md)


def code(t):
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(t))


def main(tag):
    md = links((ROOT / "diagrams" / "README.md").read_text(encoding="utf-8"), tag)
    # mode=markdown renders as a README is rendered, a newline a space; gfm is the comment mode, in which every
    # newline is a hard break, and the README is wrapped.
    body = subprocess.run(["gh", "api", "-X", "POST", "markdown", "-f", "mode=markdown", "-f", "text=" + md],
                          capture_output=True, text=True, check=True).stdout
    release = (f'<p class="release">The posters of release <a href="{REPO}/releases/tag/{tag}">{tag}</a>, served '
               'as SVG: open one and zoom in.</p>')
    if "</h1>" not in body:
        sys.exit("pages-index: the rendered README has no heading to put the release line under")
    body = body.replace("</h1>", "</h1>\n" + release, 1)
    out = ['<!doctype html>', '<html lang="en">', '<meta charset="utf-8">',
           '<meta name="viewport" content="width=device-width, initial-scale=1">',
           f'<title>GRH proof diagrams, {tag}</title>', f'<style>{STYLE}</style>',
           body, '<hr>', f'<h2>The posters of {tag}</h2>', '<ul>']
    manifest = json.loads((ROOT / "diagrams" / "manifest.json").read_text(encoding="utf-8"))
    for pid, p in manifest.items():
        out.append(f'<li><a href="diagrams/{p["file"]}">{pid}</a>: {code(p["title"])}</li>')
    out.append('</ul>')
    print("\n".join(out))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
