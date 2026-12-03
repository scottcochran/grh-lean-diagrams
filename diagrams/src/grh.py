"""Reading the proof at its pinned commit: the Lean files of the readable edition and the documents beside them,
and, for F4 alone, the compact edition at the same commit.

Everything a diagram says about the proof is derived here from the files, strictly: a checkout at another commit
than the one the diagrams were written against, a document whose tables no longer parse, a file CONTENTS.md lists
that the tree does not have, or a count of code lines that differs from the document's raises, so the generator
prints ERROR instead of drawing something stale.

No Lean is built. A declaration is found by its keyword at the start of a line, its full name by the `namespace`
lines around it, its signature by the text up to the first `:=` outside brackets. That is a reading of the source
text: it does not elaborate anything, and it does not know what `open`, `variable` or a notation does to a name.
The imports are exact, because `import` lines are.

  load()                 the proof (Proof), after the commit check; read once per run
  Proof.files            every Lean file: title, head, imports, declarations, code lines
  Proof.contents         CONTENTS.md: every file with its title and count of code lines, by topic and section
  Proof.topics           GUIDE.md, the table of the topics of `New`
  Proof.glossary, .letters, .sizes   GUIDE.md, sections 2 and 3
  Proof.last_step, .steps, .known    INDEX.md, its three tables of results
  Proof.references       REFERENCES.md: the citations that were compared with their sources, and the counts
  Proof.main             Main.lean, Statements.lean and comparator.json
  Proof.resolve(name)    a name as the documents write it (`D.enough_forms`) to the declarations it may mean
  Proof.names(a, b)      whether the source text of declaration b names declaration a
  load_compact()         the compact edition (Compact): its Lean files, read the same way, and what its README.md
                         and GUIDE.md say of its size, its folders and its three theorems
  read_tactics()         lean-tactics.json, the tactic steps of both editions counted from their text by
                         tools/tactics.py, checked against LEAN_TACTICS_SHA256, the pin and the files read here
  read_refs()            lean-refs.json, what the compiled declarations refer to, read from a build of the proof
                         by tools/lean-refs.py, checked against LEAN_REFS_SHA256, the pin and the files read here
  rich(md)               Markdown of the documents and docstrings to the drawing library's rich text
"""
import collections
import functools
import hashlib
import json
import os
import pathlib
import re
import subprocess
import tomllib

import lib

ROOT = pathlib.Path(__file__).resolve().parents[2]          # grh-lean-diagrams
CHECKOUT = pathlib.Path(os.environ.get("GRH_LEAN") or ROOT.parent / "grh-lean")

# The state the diagrams were written against: the commit of the proof's repository every file is read from. The
# build fails if the checkout is at another commit; bump it after reading what changed. CI checks the proof out at
# exactly this (.github/workflows/posters.yml).
GRH_COMMIT = "72fead102f"
REPO = "lsernau/grh-lean"
REPO_URL = "https://github.com/" + REPO
EDITION = "grh"            # the readable edition, the folder of the repository every poster is drawn from
COMPACT = "grh-compact"    # the compact edition, at the same commit; F4 alone reads it, to set it beside the other
# README.md of the edition, whose section "Checks" R1's band 5 quotes and its subtitle frames. The build fails if the file no
# longer hashes to this, so that the band's own cards are re-read against the new text rather than left standing.
README_SHA256 = "2b4950f6495cd801359292328c932a0cb8aaf3e6deafd67460e85825e5de6a7a"

# diagrams/src/lean-tactics.json, which F5 and F6 read: the tactic steps of both editions, counted from the text
# of their Lean files by tools/tactics.py with the proof-posters plugin's count-tactics.py. The build fails if the
# file no longer hashes to this, so that a recount is read before the posters are redrawn from it.
LEAN_TACTICS_SHA256 = "044000270b1a79627041df62b8333cf3f92e8fa7747bf1fa16d5a2468cf92aa3"

# diagrams/src/lean-refs.json, which R1, T2, F9 and F10 read: what the proof's compiled declarations refer to, read by
# tools/lean-refs.py from a build of the proof at the pin. It is the one thing here that comes from a build; no
# poster is drawn from one. The build of the posters fails if the file no longer hashes to this.
LEAN_REFS_SHA256 = "ac183d9c369cae135b7ed16c51d9679b4c2bbbdb1ec4bad7435c2aef5a3ed643"

# How an entry of src/papers.toml was found (its head says what each means), and the hosts a paper's address may
# be on. A link to any other address fails the build.
PAPER_VIA = ("crossref", "zbmath", "zbmath-one", "citation", "hand")
PAPER_HOSTS = ("https://doi.org/", "https://zbmath.org/", "https://www.numdam.org/", "https://eudml.org/",
               "https://arxiv.org/abs/", "https://stacks.math.columbia.edu/tag/", "https://dlmf.nist.gov/")

KINDS = ("theorem", "lemma", "def", "abbrev", "structure", "class", "instance", "inductive")
TOP_FOLDERS = ("New", "Lib")
# One colour per folder of the argument, the same on every poster; all of `Lib` is grey, the three files at the top
# (Main, Statements, New/Main) amber. The hues carry no meaning beyond telling the folders apart.
FOLDER_ACCENT = {"New/Reduction": "blue", "New/Derivatives": "teal", "New/UpperBound": "green",
                 "New/Spanning": "violet", "New/Determinant": "brown", "New/OneLift": "pink",
                 "New/Congruences": "red", "New/Appendix": "grey", "New/Main": "amber", "Main": "amber",
                 "Statements": "amber"}


def accent(path):
    """The colour of a file, by its folder."""
    return FOLDER_ACCENT.get("/".join(path.split("/")[:2]), "grey")


# ------------------------------------------------------------------------------------------------ git
def git_rev(path, pin, what):
    """The full commit of a checkout, checked against `pin`."""
    out = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True, text=True)
    if out.returncode:
        raise ValueError(f"{path}: not a git checkout; set GRH_LEAN to a checkout of {REPO}")
    full = out.stdout.strip()
    if not full.startswith(pin):
        raise ValueError(f"{what} is at {full[:10]}, the diagrams were written against {pin}")
    return full


def git_at(path, pin, what):
    """The commit of a checkout, ten characters, checked against `pin`; a dirty tree gets a trailing +. A fixed
    length, not git's --short, so that two checkouts with different object counts print the same."""
    full = git_rev(path, pin, what)
    dirty = subprocess.run(["git", "-C", str(path), "status", "--porcelain"], capture_output=True, text=True).stdout
    return full[:10] + ("+" if dirty.strip() else "")


def linked(url, text):
    """A link run, or the text alone when there is no target."""
    return f"[[@{url}|{text}]]" if url else text


# ------------------------------------------------------------------------------------------------ Lean, as text
_T0 = re.compile(r"/-|--")
_TN = re.compile(r"/-|-/")
_MODS = r"(?:(?:private|protected|noncomputable|nonrec|scoped|local|public|unsafe|partial)\s+)*"
_DECL = re.compile(r"^(?:@\[[^\]\n]*\]\s*)*" + _MODS + r"(theorem|lemma|def|abbrev|structure|class|instance|inductive)\b"
                   r"[ \t]*(?:\([^)\n]*\)[ \t]*)?([^\s({\[:⦃]*)")
_SCOPE = re.compile(r"^(?:noncomputable\s+|public\s+|private\s+|@\[expose\]\s+)*(namespace|section|mutual)\b[ \t]*(\S*)")
_END = re.compile(r"^end\b[ \t]*(\S*)")
_FIELD = re.compile(r"^  ((?:[^\W\d][\w'!?₀-₉]*[ \t]+)*[^\W\d][\w'!?₀-₉]*)[ \t]*(?:[(\[{⦃][^:]*)?:(?!=)")
_IDENT = re.compile(r"[^\W\d][\w.'!?₀-₉]*")


def strip_comments(text):
    """-> (code, blocks). code: the text with every comment replaced by spaces, line breaks kept, so that a
    position in it is a position in the file. blocks: the (start, end) of every block comment, docstrings and
    module docs among them. A `--` or `/-` inside a string literal would be read as a comment; the proof has none
    that changes a count (the code lines counted here are checked against CONTENTS.md, file by file)."""
    out, blocks, pos, n = [], [], 0, len(text)
    while True:
        m = _T0.search(text, pos)
        if not m:
            out.append(text[pos:])
            break
        out.append(text[pos:m.start()])
        if m.group() == "--":
            e = text.find("\n", m.start())
            e = n if e < 0 else e
            out.append(" " * (e - m.start()))
            pos = e
            continue
        depth, p = 1, m.end()
        while depth:
            k = _TN.search(text, p)
            if not k:
                raise ValueError("a block comment is not closed")
            depth += 1 if k.group() == "/-" else -1
            p = k.end()
        blocks.append((m.start(), p))
        out.append(re.sub(r"[^\n]", " ", text[m.start():p]))
        pos = p
    return "".join(out), blocks


def _signature(lines, i):
    """The lines of the declaration that starts at code line i, up to the first `:=`, `where` or `|` outside
    brackets: what it states, without its proof or body. -> (lines, the index of the line it ends on)."""
    depth, out = 0, []
    for j in range(i, min(i + 60, len(lines))):
        ln = lines[j]
        if j > i and (not ln.strip() or not ln.startswith((" ", "\t"))):
            return out, j - 1
        k, cut = 0, None
        while k < len(ln):
            ch = ln[k]
            if ch in "([{⟨⦃":
                depth += 1
            elif ch in ")]}⟩⦄":
                depth -= 1
            elif depth <= 0:
                if ln.startswith(":=", k) or (ch == "|" and not ln[:k].strip()):
                    cut = k
                    break
                if ln.startswith("where", k) and (k == 0 or ln[k - 1] in " \t") and not ln[k + 5:].strip():
                    cut = k
                    break
            k += 1
        if cut is not None:
            if ln[:cut].strip():
                out.append(ln[:cut].rstrip())
            return out, j
        out.append(ln.rstrip())
    return out, min(i + 59, len(lines) - 1)


class Decl:
    """One declaration, as the text gives it."""

    def __init__(self, name, kind, file, line, written):
        self.name, self.kind, self.file, self.line, self.written = name, kind, file, line, written
        self.doc = None          # its docstring, Markdown
        self.sig = []            # the lines of its signature
        self.end = line          # the last line of its text: the line before the next declaration's
        self.last = name.rsplit(".", 1)[-1]

    def __repr__(self):
        return f"<{self.kind} {self.name} {self.file}:{self.line}>"


class File:
    """One Lean file of the edition. path: `New/Reduction/MainInequality`; module: the same with dots."""

    def __init__(self, path, text, modules):
        self.path, self.module = path, path.replace("/", ".")
        self.text = text
        self.n_lines = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
        code, blocks = strip_comments(text)
        self.code = code.split("\n")
        self.code_lines = sum(1 for ln in self.code if ln.strip())
        raw = text.split("\n")
        self.raw = raw
        self.module_docs = sum(1 for a, b in blocks if text.startswith("/-!", a))    # its `/-! … -/` comments
        imports = [m.group(1) for ln in self.code for m in [re.match(r"import\s+(\S+)", ln)] if m]
        self.imports = [m.replace(".", "/") for m in imports if m in modules]
        self.outside = [m for m in imports if m not in modules]
        # the module doc at the head of the file: its title, its text, its sections
        self.title, self.head = None, ""
        offs, pos = [], 0
        for ln in raw:
            offs.append(pos)
            pos += len(ln) + 1
        line_of = lambda p: _bisect(offs, p)
        docs = {}                # the line a docstring ends on -> its text
        for a, b in blocks:
            blk = text[a:b]
            if blk.startswith("/-!") and self.title is None:
                body = blk[3:-2].strip("\n")
                m = re.match(r"\s*# (.+)", body)
                if m:
                    self.title = " ".join(m.group(1).split())
                    self.head = body[m.end():].strip("\n")
            elif blk.startswith("/--"):
                docs[line_of(b - 1)] = blk[3:-2].strip()
        # the declarations, with the namespaces around them
        self.decls = []
        stack = []
        pending = None           # the docstring waiting for its declaration
        for i, ln in enumerate(self.code):
            if i in docs:
                pending = docs[i]
            if not ln or ln[0] in " \t":
                continue
            m = _SCOPE.match(ln)
            if m:
                stack.append((m.group(1), m.group(2) if m.group(1) == "namespace" else None))
                continue
            m = _END.match(ln)
            if m:
                if stack:
                    stack.pop()
                continue
            m = _DECL.match(ln)
            if not m:
                if not ln.startswith(("@[", "open ", "set_option ", "variable ", "include ", "omit ", "attribute ",
                                      "seal ", "unseal ", "universe ", "local ", "scoped ")):
                    pending = None
                continue
            kind, written = m.group(1), m.group(2)
            written = re.sub(r"\.\{[^}]*\}$", "", written)
            if not written:
                pending = None
                continue             # an instance without a name
            if written.startswith("_root_."):
                name = written[7:]
            else:
                name = ".".join([n for k, n in stack if k == "namespace" and n] + [written])
            d = Decl(name, kind, path, i + 1, written)
            d.doc, pending = pending, None
            d.sig, _ = _signature(self.code, i)
            self.decls.append(d)
        for d, nxt in zip(self.decls, self.decls[1:] + [None]):
            d.end = (nxt.line - 1) if nxt else len(self.code)
        # the fields of the structures and classes: the lines indented by two spaces after `where`, up to the
        # first line that is not indented, each `names : type` or `name (binders) : type`
        self.fields = []
        for d in self.decls:
            if d.kind not in ("structure", "class"):
                continue
            _, last = _signature(self.code, d.line - 1)
            if not self.code[last].rstrip().endswith("where"):
                continue
            for j in range(last + 1, d.end):
                ln = self.code[j]
                if ln.strip() and not ln.startswith(" "):
                    break
                m = _FIELD.match(ln)
                if m:
                    for name in m.group(1).split():
                        fd = Decl(d.name + "." + name, "field", path, j + 1, name)
                        fd.end = j + 1
                        self.fields.append(fd)

    def paragraphs(self):
        """The paragraphs of the head before its first section (`## …`)."""
        body = re.split(r"^## ", self.head, flags=re.M)[0]
        return paragraphs(body)

    def section(self, title):
        """The text of the head's section `## title`, or None."""
        m = re.search(r"^## " + re.escape(title) + r"\s*\n(.*?)(?=^## |\Z)", self.head, re.M | re.S)
        return m.group(1).strip() if m else None


def _bisect(offs, p):
    lo, hi = 0, len(offs) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if offs[mid] <= p:
            lo = mid
        else:
            hi = mid - 1
    return lo


# ------------------------------------------------------------------------------------------------ Markdown
def split_row(line):
    """The cells of a Markdown table row; a `|` inside a code span does not end a cell, nor does an escaped one
    (`\\|`), which is read as `|`."""
    cells, cur, code = [], [], False
    for ch in line.strip().replace("\\|", "\x00"):
        if ch == "`":
            code = not code
        if ch == "\x00":
            cur.append("|")
        elif ch == "|" and not code:
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    cells.append("".join(cur).strip())
    if cells[0] or cells[-1]:
        raise ValueError(f"not a table row: {line[:80]!r}")
    return cells[1:-1]


def table_after(text, heading, cols, what):
    """The rows of the first table after `heading` in `text`, each a list of `cols` cells, the header checked."""
    at = text.find(heading)
    if at < 0:
        raise ValueError(f"{what}: no {heading!r}")
    lines = text[at:].split("\n")
    i = next((j for j, ln in enumerate(lines) if ln.startswith("|")), None)
    if i is None:
        raise ValueError(f"{what}: no table after {heading!r}")
    head = split_row(lines[i])
    if head != list(cols):
        raise ValueError(f"{what}: the table after {heading!r} has the columns {head}, the diagrams expect {list(cols)}")
    rows = []
    for ln in lines[i + 2:]:
        if not ln.startswith("|"):
            break
        r = split_row(ln)
        if len(r) != len(cols):
            raise ValueError(f"{what}: a row of {len(r)} cells in a table of {len(cols)}: {ln[:80]!r}")
        rows.append(r)
    return rows


def codes(cell):
    """The code spans of a Markdown cell, in order."""
    return re.findall(r"`([^`]+)`", cell)


def rich(md):
    """Markdown of the documents, a file's head or a docstring (one paragraph) to rich text: code and bold are
    kept, a link keeps its text, emphasis is dropped, line breaks become spaces."""
    s = " ".join(md.split())
    s = re.sub(r"\[([^\]]+)\]\((?:[^)]+)\)", r"\1", s)
    s = re.sub(r"<(https?://[^>]+)>", r"\1", s)
    s = re.sub(r"(?<![*\w`])\*(?!\*)([^*`]+?)\*(?![*\w])", r"\1", s)
    return s


def paragraphs(md):
    """Paragraphs of a Markdown body; a bulleted or numbered item is a paragraph of its own, a table or a
    displayed formula (indented four spaces) is left out."""
    out = []
    for block in re.split(r"\n\s*\n", md.strip("\n")):
        if block.lstrip().startswith("|") or block.startswith("    "):
            continue
        for item in re.split(r"\n(?=\s*(?:\d+\.|[-*])\s)", block):
            item = re.sub(r"^\s*(?:\d+\.|[-*])\s+", "", item.strip())
            if item:
                out.append(item)
    return out


def abridge(s, limit):
    """Cut rich text at a sentence end under `limit` characters, never inside a code run."""
    if len(s) <= limit:
        return s
    cut = max(s.rfind(". ", 0, limit), s.rfind("; ", 0, limit))
    cut = cut + 1 if cut > limit // 3 else s.rfind(" ", 0, limit)
    head = s[:cut]
    if head.count("`") % 2:
        head = head[:head.rfind("`")].rstrip()
    if head.count("**") % 2:
        head = head[:head.rfind("**")].rstrip()
    return head.rstrip(" ,;:") + " …"


def code(s, limit=34):
    """A code run that the wrapper can break: a path or dotted name longer than `limit` is split at its separators
    into runs of about `limit` characters, so a long Lean name or file path folds instead of overflowing its card."""
    if len(s) <= limit:
        return f"`{s}`"
    parts = re.split(r"(?<=[/._])", s)
    runs, cur = [], ""
    for p in parts:
        if cur and len(cur) + len(p) > limit:
            runs.append(cur)
            cur = p
        else:
            cur += p
    if cur:
        runs.append(cur)
    return " ".join(f"`{r}`" for r in runs)


def names(xs, limit=10):
    """Names as code runs, each whole so that it can be a link, the first `limit` of them; the rest become a
    count."""
    xs = list(xs)
    head = ", ".join(f"`{x}`" for x in xs[:limit])
    return head + (f" … and {len(xs) - limit} more" if len(xs) > limit else "")


def slug(s):
    """A word as an anchor: lower case, runs of other characters as one hyphen."""
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


# ------------------------------------------------------------------------------------------------ the proof
class Proof:
    def __init__(self):
        if not (CHECKOUT / EDITION / "src").is_dir():
            raise ValueError(f"no proof at {CHECKOUT}; set GRH_LEAN to a checkout of {REPO}")
        self.commit = git_at(CHECKOUT, GRH_COMMIT, "the proof")
        self.full = git_rev(CHECKOUT, GRH_COMMIT, "the proof")
        self.dir = CHECKOUT / EDITION
        self.blob = f"{REPO_URL}/blob/{self.full}/{EDITION}"
        self.tree = f"{REPO_URL}/tree/{self.full}/{EDITION}"
        src = self.dir / "src"
        paths = sorted(p.relative_to(src).with_suffix("").as_posix() for p in src.rglob("*.lean"))
        modules = {p.replace("/", ".") for p in paths}
        self.files = {p: File(p, (src / (p + ".lean")).read_text(encoding="utf-8"), modules) for p in paths}
        self.by_name = collections.defaultdict(list)
        self.by_last = collections.defaultdict(list)
        for f in self.files.values():
            for d in f.decls + f.fields:
                self.by_name[d.name].append(d)
                self.by_last[d.last].append(d)
        self.importers = collections.defaultdict(list)       # path -> the files that import it
        for p in paths:
            for q in self.files[p].imports:
                self.importers[q].append(p)
        self._read_contents()
        self._read_guide()
        self._read_index()
        self._read_references()
        self._read_papers()
        self._read_main()
        self._read_attribution()
        self._depth = {}
        lib.PINNED[:] = [f"{REPO_URL}/blob/{self.full}/", f"{REPO_URL}/tree/{self.full}/"]
        lib.EXTERNAL.clear()
        lib.EXTERNAL.update({f.module: self.file_url(p) for p, f in self.files.items()})
        folders = {"/".join(q.split("/")[:n]) for q in self.files for n in range(1, q.count("/") + 1)}
        lib.EXTERNAL.update({q.replace("/", "."): f"{self.tree}/src/{q}" for q in sorted(folders - set(self.files))})

    # -- links out, at the pin
    def file_url(self, path, line=None):
        return f"{self.blob}/src/{path}.lean" + (f"#L{line}" if line else "")

    def doc_url(self, name):
        return f"{self.blob}/{name}"

    def decl_url(self, d):
        return self.file_url(d.file, d.line)

    def doc(self, name):
        return (self.dir / name).read_text(encoding="utf-8")

    # -- CONTENTS.md
    def _read_contents(self):
        """Every file with its title and its count of code lines, under its topic (`### …`) and section (`**…**`).
        Checked against the tree: the files listed are the files there but Main and Statements, each title is the
        title in the file's head, and each count is the count of code lines read here."""
        text = self.doc("CONTENTS.md")
        self.contents, self.topic_order = {}, []
        top = topic = section = None
        for ln in text.split("\n"):
            if ln.startswith("## "):
                top, topic, section = ln[3:].strip(), None, None
            elif ln.startswith("### "):
                topic, section = ln[4:].strip(), None
                self.topic_order.append((top, topic))
            elif ln.startswith("**"):
                m = re.match(r"\*\*(.+?)\*\*(?::\s*(.*))?$", ln)
                if not m:
                    raise ValueError(f"CONTENTS.md: cannot parse the section line {ln[:80]!r}")
                section = (m.group(1), m.group(2))
            elif ln.startswith("- "):
                m = re.match(r"- `([^`]+)` \((\d+)\): (.*)$", ln)
                if not m:
                    raise ValueError(f"CONTENTS.md: cannot parse {ln[:80]!r}")
                if top not in TOP_FOLDERS:
                    raise ValueError(f"CONTENTS.md: {m.group(1)} is listed under {top!r}, not under New or Lib")
                self.contents[m.group(1)] = {"code": int(m.group(2)), "title": m.group(3), "top": top,
                                             "topic": topic, "section": section}
        listed, there = set(self.contents), set(self.files) - {"Main", "Statements"}
        if listed != there:
            raise ValueError(f"CONTENTS.md lists files the tree does not have, or the reverse: "
                             f"{sorted(listed ^ there)[:6]}")
        for p, e in self.contents.items():
            f = self.files[p]
            if f.code_lines != e["code"]:
                raise ValueError(f"CONTENTS.md gives {p} {e['code']} code lines, the file has {f.code_lines}")
            title = re.sub(r" Its head has an overview of the theory\.$", "", e["title"])
            if f.title is None or " ".join(rich(f.title).split()).rstrip(".") != title.rstrip("."):
                raise ValueError(f"CONTENTS.md titles {p} {e['title']!r}, the file's head {f.title!r}")

    def code_lines(self, paths):
        return sum(self.files[p].code_lines for p in paths)

    def under(self, folder):
        """The files under a folder (`New/Reduction`), or the one file of that path, in CONTENTS.md's order."""
        order = list(self.contents) + ["Statements", "Main"]
        return [p for p in order if p == folder or p.startswith(folder + "/")]

    # -- GUIDE.md
    def _read_guide(self):
        text = self.doc("GUIDE.md")
        self.guide = text
        self.topics = []
        for topic, folder, parts in table_after(text, "| Topic | Folder |", ("Topic", "Folder", "Subfolders and files, in order"),
                                                "GUIDE.md"):
            f = codes(folder)
            if len(f) != 1 or not self.under(f[0]):
                raise ValueError(f"GUIDE.md: the topic {topic!r} names the folder {folder!r}, which has no files")
            found = list(re.finditer(r"\s*(.+?)\s*\(((?:`[^`]+`(?:,\s*)?)+)\)(?:;|$)", parts))
            if not found or "".join(m.group() for m in found) != parts:
                raise ValueError(f"GUIDE.md: cannot parse {parts!r} in the topic {topic!r}")
            subs = [{"title": m.group(1), "names": codes(m.group(2))} for m in found]
            self.topics.append({"title": topic, "folder": f[0], "subs": subs})
        self.glossary = [{"word": w, "lean": codes(l), "lean_cell": l, "meaning": m} for w, l, m in
                         table_after(text, "| Word | Lean |", ("Word", "Lean", "Meaning, standard counterpart"), "GUIDE.md")]
        self.letters = table_after(text, "| Letter | Lean |", ("Letter", "Lean"), "GUIDE.md")
        self.sizes = table_after(text, "| Letter | Role |", ("Letter", "Role", "Size"), "GUIDE.md")
        self.settings = table_after(text, "| Setting |", ("Setting", "Effect on what you read"), "GUIDE.md")

    def guide_section(self, number):
        """The text of GUIDE.md's section `## number. …`, without its heading."""
        m = re.search(rf"^## {number}\. [^\n]*\n(.*?)(?=^## |\Z)", self.guide, re.M | re.S)
        if not m:
            raise ValueError(f"GUIDE.md has no section {number}")
        return m.group(1).strip()

    # -- INDEX.md
    def _read_index(self):
        text = self.doc("INDEX.md")
        self.index = text
        self.last_step = [{"names": codes(t), "file": codes(f)[0], "content": c} for t, f, c in
                          table_after(text, "## The last step", ("theorem", "file", "content"), "INDEX.md")]
        self.steps = [{"result": r, "file": codes(f)[0], "further": codes(more), "related": rel} for r, f, more, rel in
                      table_after(text, "## Steps of the argument", ("result", "file", "further files", "related work"),
                                  "INDEX.md")]
        self.known = [{"result": r, "file": codes(f)[0], "further": codes(more), "sources": src} for r, f, more, src in
                      table_after(text, "## Known results", ("result", "file", "further files", "sources"), "INDEX.md")]
        # "General lemmas": a folder and the files of it the document lists, by their last component
        self.general = []
        for folder, names in table_after(text, "## General lemmas", ("folder", "files"), "INDEX.md"):
            fo = codes(folder)
            if len(fo) != 1 or not codes(names):
                raise ValueError(f"INDEX.md, General lemmas: cannot read the row {folder!r}")
            for n in codes(names):
                if f"{fo[0]}/{n}" not in self.files:
                    raise ValueError(f"INDEX.md names the file {fo[0]}/{n}, which the tree does not have")
                self.general.append(f"{fo[0]}/{n}")
        for row in self.last_step + self.steps + self.known:
            for p in [row["file"]] + row.get("further", []):
                if p not in self.files:
                    raise ValueError(f"INDEX.md names the file {p}, which the tree does not have")
        m = re.search(r"`Lib` has ([\d,]+) files and ([\d,]+) lines of code\. `New`, `Main` and `Statements` have "
                      r"([\d,]+) files and ([\d,]+) lines\.", text)
        if not m:
            raise ValueError("INDEX.md: cannot find its sentence with the counts of files and lines")
        self.index_counts = tuple(int(x.replace(",", "")) for x in m.groups())

    # -- REFERENCES.md
    def _read_references(self):
        text = self.doc("REFERENCES.md")
        self.references = []
        for cit, state, files in table_after(text, "| citation | state | files |", ("citation", "state", "files"),
                                             "REFERENCES.md"):
            fs = codes(files)
            for p in fs:
                if p not in self.files:
                    raise ValueError(f"REFERENCES.md names the file {p}, which the tree does not have")
            self.references.append({"citation": cit, "state": state, "files": fs})
        m = re.search(r"The table lists the (\d+) citations", text)
        said = {s: int(n) for s, n in re.findall(r"^- ([a-z][^:\n]+): (\d+)$", text, re.M)}
        if not m or not said:
            raise ValueError("REFERENCES.md: cannot find its counts of citations by state")
        self.references_said = {"total": int(m.group(1)), "states": said}
        tail = text.split("## Files whose citations were not part of the check", 1)
        if len(tail) != 2:
            raise ValueError("REFERENCES.md: no list of the files whose citations were not part of the check")
        self.unchecked = [(p, bool(star)) for p, star in re.findall(r"^- `([^`]+)`(\*?)$", tail[1], re.M)]
        for p, _ in self.unchecked:
            if p not in self.files:
                raise ValueError(f"REFERENCES.md names the file {p}, which the tree does not have")
        m = re.search(r"The citations of (\d+) other files were not part of this check.*?; (\d+) of these files give "
                      r"places", text, re.S)
        if not m:
            raise ValueError("REFERENCES.md: cannot find its count of the files that were not part of the check")
        self.unchecked_said = (int(m.group(1)), int(m.group(2)))

    # -- papers.toml
    def _read_papers(self):
        """src/papers.toml, this repository's own data: for each citation of REFERENCES.md's table, by its text,
        the one address a reader is sent to, or why there is none. Checked both ways: every citation has an entry
        and every entry is a citation. An entry has `url` and `via` (PAPER_VIA), or `none`, and never both; an
        entry settled by hand or without a link says why in `note` or `none`; a url is under one of PAPER_HOSTS."""
        papers = tomllib.loads((pathlib.Path(__file__).parent / "papers.toml").read_text(encoding="utf-8"))
        cited = {r["citation"] for r in self.references}
        if set(papers) != cited:
            raise ValueError("src/papers.toml and REFERENCES.md's table differ: no entry for "
                             f"{sorted(cited - set(papers))[:4]}, no citation for {sorted(set(papers) - cited)[:4]}")
        for k, e in papers.items():
            linked_ = set(e) in ({"url", "via"}, {"url", "via", "note"})
            if not linked_ and set(e) != {"none"}:
                raise ValueError(f"src/papers.toml, {k!r}: an entry is `url` and `via`, with a `note` or not, or "
                                 f"`none` alone; this one has {sorted(e)}")
            if linked_ and (e["via"] not in PAPER_VIA or (e["via"] in ("hand", "zbmath-one") and not e.get("note"))
                            or not any(e["url"].startswith(h) for h in PAPER_HOSTS)):
                raise ValueError(f"src/papers.toml, {k!r}: via {e['via']!r} is not one of {PAPER_VIA}, or it needs "
                                 f"a note, or {e['url']} is under none of PAPER_HOSTS")
            if not linked_ and not e["none"].strip():
                raise ValueError(f"src/papers.toml, {k!r}: `none` must say why there is no link")
        self.papers = papers
        lib.PAPERS.clear()
        lib.PAPERS.update({k: e["url"] for k, e in papers.items() if "url" in e})

    # -- ATTRIBUTION.md
    def _read_attribution(self):
        """The declarations ATTRIBUTION.md says adapt Mathlib's, and the copyright and author lines of the Mathlib
        files it names. Every file of the proof it names must be in the tree; a declaration is looked for in its
        file by name (`decl` is None when the file declares no such name, or two)."""
        text = self.doc("ATTRIBUTION.md")
        self.attribution_said = text.split("\n\n")[1].strip()
        m = re.search(r"those of commit (\w{40}) \(the names also occur, in the same files, at (\w{40})\)",
                      self.attribution_said)
        if not m:
            raise ValueError("ATTRIBUTION.md: cannot find the Mathlib commits in its opening paragraph")
        self.attribution_commits = m.groups()
        self.adapted = []
        for file, decl, mdecl, mfile in table_after(text, "| file | declaration |", (
                "file", "declaration", "Mathlib declaration", "Mathlib file"), "ATTRIBUTION.md"):
            fs, ds, mds, mfs = codes(file), codes(decl), codes(mdecl), codes(mfile)
            if len(fs) != 1 or len(ds) != 1 or not mds or not mfs or not re.fullmatch(r"src/.+\.lean", fs[0]):
                raise ValueError(f"ATTRIBUTION.md: cannot read the row {file!r}, {decl!r}")
            q = fs[0][len("src/"):-len(".lean")]
            if q not in self.files:
                raise ValueError(f"ATTRIBUTION.md names the file {q}, which the tree does not have")
            found = [d for d in self.files[q].decls if d.name == ds[0] or d.name.endswith("." + ds[0])]
            self.adapted.append({"file": q, "name": ds[0], "decl": found[0] if len(found) == 1 else None,
                                 "mathlib": mds, "mathlib_files": mfs})
        self.mathlib_lines = {}
        for mfile, copy, authors in table_after(text, "## Copyright and author lines of these Mathlib files", (
                "Mathlib file", "copyright", "authors"), "ATTRIBUTION.md"):
            fs = codes(mfile)
            if len(fs) != 1 or fs[0] in self.mathlib_lines:
                raise ValueError(f"ATTRIBUTION.md: cannot read the row {mfile!r} of its second table")
            self.mathlib_lines[fs[0]] = (copy, authors)

    # -- Main.lean, Statements.lean, comparator.json
    def _read_main(self):
        """The theorems of Main.lean and the Prop definitions of Statements.lean, checked against comparator.json
        and Challenge.lean; the toolchain and the Mathlib commit; README.md, checked against README_SHA256."""
        readme = (self.dir / "README.md").read_bytes()
        digest = hashlib.sha256(readme).hexdigest()
        if digest != README_SHA256:
            raise ValueError(f"{EDITION}/README.md hashes to {digest}, not {README_SHA256[:12]}…: re-read R1's "
                             "subtitle and the cards of its band 5 against it and update README_SHA256")
        main, stm = self.files["Main"], self.files["Statements"]
        theorems = []
        for d in main.decls:
            if d.kind != "theorem":
                raise ValueError(f"Main.lean:{d.line}: {d.name} is a {d.kind}, not a theorem")
            src = "\n".join(main.code[d.line - 1:d.end]).rstrip()
            m = re.match(r"theorem (\w+) : ([\w.]+) :=\s*(.*)$", src, re.S)
            if not m:
                raise ValueError(f"Main.lean:{d.line}: cannot parse {src[:60]!r}")
            theorems.append({"name": m.group(1), "prop": m.group(2), "proof": " ".join(m.group(3).split()),
                             "line": d.line, "lines": src.split("\n"), "doc": d.doc, "decl": d})
        extra = [ln for ln in main.code if ln.strip() and not ln.startswith(("import ", "theorem ", " "))]
        if extra or main.imports != ["New/Main"]:
            raise ValueError(f"Main.lean has lines that are neither its import nor its theorems: {extra[:3]}")
        props = {}
        for d in stm.decls:
            src = [ln for ln in stm.code[d.line - 1:d.end] if ln.strip()]
            if d.kind != "def" or not re.match(r"def \w+ : Prop :=$", src[0]):
                raise ValueError(f"Statements.lean:{d.line}: not a definition of a Prop")
            props[d.name] = {"lines": src, "line": d.line, "decl": d}
        if stm.imports or stm.outside != ["Mathlib"]:
            raise ValueError(f"Statements.lean imports {stm.imports + stm.outside}, not Mathlib alone")
        cfg = json.loads(self.doc("comparator.json"))
        if cfg["theorem_names"] != [t["name"] for t in theorems]:
            raise ValueError("comparator.json does not name the theorems of Main.lean, in its order")
        for t in theorems:
            if t["prop"] not in props and t["prop"] != "RiemannHypothesis":
                raise ValueError(f"Main.lean: {t['name']} is stated with {t['prop']}, which Statements.lean does not define")
        challenge = re.findall(r"^theorem (\w+) : ([\w.]+) := by\n  sorry$", self.doc("Challenge.lean"), re.M)
        if challenge != [(t["name"], t["prop"]) for t in theorems]:
            raise ValueError("Challenge.lean does not state the theorems of Main.lean as Main.lean does")
        toolchain = self.doc("lean-toolchain").strip()
        m = re.fullmatch(r"leanprover/lean4:(v[\w.-]+)", toolchain)
        if not m:
            raise ValueError(f"lean-toolchain: cannot parse {toolchain!r}")
        lake = re.search(r'name = "mathlib"\ngit = "[^"]*"\nrev = "(\w{40})"', self.doc("lakefile.toml"))
        if not lake:
            raise ValueError("lakefile.toml: cannot find the Mathlib commit")
        self.main = {"theorems": theorems, "props": props, "axioms": cfg["permitted_axioms"], "lean": m.group(1),
                     "mathlib": lake.group(1), "readme": readme.decode("utf-8"), "readme_sha256": digest}

    def readme_section(self, title):
        m = re.search(r"^## " + re.escape(title) + r"\s*\n(.*?)(?=^## |\Z)", self.main["readme"], re.M | re.S)
        if not m:
            raise ValueError(f"{EDITION}/README.md has no section {title!r}")
        return m.group(1).strip()

    # -- names
    def resolve(self, written):
        """The declarations and structure fields a name may mean, as the documents write it: `D.x` is
        `New.Data.x`, `P.x` is `New.Parameters.x`, the prefix `New.` is left out, and a name written with its
        arguments (`l₀ s`) is its first word. An exact full name first; else every declaration whose full name
        ends with the name written. A reading of names, not Lean's resolution."""
        w = written.split()[0]
        for short, full in (("D.", "Data."), ("P.", "Parameters.")):
            if w.startswith(short):
                w = full + w[len(short):]
        for cand in (w, "New." + w):
            if cand in self.by_name:
                return self.by_name[cand]
        last = w.rsplit(".", 1)[-1]
        return [d for d in self.by_last.get(last, []) if ("." + d.name).endswith("." + w)]

    def decl(self, written, file=None):
        """The one declaration a name means, in `file` when given; raises when there is none or more than one."""
        ds = self.resolve(written)
        if file:
            ds = [d for d in ds if d.file == file]
        if len(ds) != 1:
            raise ValueError(f"{written}{' in ' + file if file else ''}: {len(ds)} declarations, not one: {ds[:4]}")
        return ds[0]

    def text_of(self, d):
        """The source of a declaration, comments left out: from its first line to the line before the next one's."""
        return "\n".join(self.files[d.file].code[d.line - 1:d.end])

    def names(self, a, b):
        """Whether the source text of declaration b names declaration a: an identifier in b's text, after its own
        name, whose last component is a's and whose components before it are the end of a's namespace, or `D`,
        `P` or another variable (one lower-case component). Lean resolves a name through `open` and the
        namespaces around it; this reads the text."""
        if a is b:
            return False
        text = self.text_of(b)
        text = text[text.find(b.written) + len(b.written):]
        ns = a.name.split(".")[:-1]
        for m in _IDENT.finditer(text):
            parts = m.group().rstrip(".").split(".")
            if parts[-1] != a.last:
                continue
            pre = parts[:-1]
            if not pre or pre == ns[-len(pre):]:
                return True
            if len(pre) == 1 and (pre[0][0].islower() or len(pre[0]) == 1):
                return True                      # D.enough_forms, h.trans: a variable before the dot
        return False

    def count_code(self, pattern):
        """How many lines of code, comments left out, match `pattern` anywhere in the edition's Lean files."""
        rx = re.compile(pattern)
        return sum(1 for f in self.files.values() for ln in f.code if rx.search(ln))

    # -- the import graph
    def depth(self, path):
        """The length of the longest chain of imports from a file down to one that imports no file of the proof."""
        todo = [path]
        while todo:
            p = todo[-1]
            if p in self._depth:
                todo.pop()
                continue
            wait = [q for q in self.files[p].imports if q not in self._depth]
            if wait:
                todo.extend(wait)
            else:
                self._depth[p] = 1 + max((self._depth[q] for q in self.files[p].imports), default=-1)
                todo.pop()
        return self._depth[path]

    def folder(self, path, levels=2):
        """`New/Reduction` for `New/Reduction/Data/Sizes`; a file at the top (`New/Main`, `Main`) is its own."""
        return "/".join(path.split("/")[:levels])


# ------------------------------------------------------------------------------------------------ the compact edition
_LAYOUT = re.compile(r"About ([\d,]+) lines of code; ([\d,]+) non-blank lines with comments; ([\d,]+) lines in all\.")
_THREE = re.compile(r"The three main theorems are A, short forms \((.+?)\), B, enough forms \((.+?)\), and C, "
                    r"integral forms are long \((.+?)\)\. The main inequality `([^`]+)`")


def layout_said(readme, what):
    """What an edition's README.md says of its size, in its section "Layout": the lines of code, the non-blank
    lines and the lines in all, each as the document rounds it, and the files of `src/Lib` and of `src/New`."""
    m = _LAYOUT.search(readme)
    files = dict(re.findall(r"`src/(Lib|New)` \((\d+) files\)", readme))
    if not m or set(files) != {"Lib", "New"}:
        raise ValueError(f"{what}: cannot find its counts of lines and of files, in the section “Layout”")
    code, nonblank, lines = (int(x.replace(",", "")) for x in m.groups())
    return {"code": code, "nonblank": nonblank, "lines": lines, "Lib": int(files["Lib"]), "New": int(files["New"])}


def three_said(guide, what):
    """The Lean names a guide gives for Theorems A, B and C and for the main inequality, from its sentence "The
    three main theorems are …": -> {"A": [...], "B": [...], "C": [...], "main": [...]}."""
    m = _THREE.search(" ".join(guide.split()))
    if not m:
        raise ValueError(f"{what}: cannot find its sentence “The three main theorems are …”")
    return {"A": codes(m.group(1)), "B": codes(m.group(2)), "C": codes(m.group(3)), "main": [m.group(4)]}


def main_theorems(file, what):
    """The theorems of an edition's Main.lean: (name, proposition, proof term), the term with its line breaks as
    spaces."""
    out = []
    for d in file.decls:
        src = "\n".join(file.code[d.line - 1:d.end]).rstrip()
        m = re.match(r"theorem (\w+) : ([\w.]+) :=\s*(.*)$", src, re.S)
        if d.kind != "theorem" or not m:
            raise ValueError(f"{what}:{d.line}: cannot parse {src[:60]!r} as a theorem")
        out.append((m.group(1), m.group(2), " ".join(m.group(3).split())))
    return out


class Compact:
    """The compact edition (`grh-compact/`) at the commit the readable one is read at: its Lean files, read as
    text by the same rules, and what its README.md and GUIDE.md say. It has no CONTENTS.md and no INDEX.md, so
    nothing here checks a count of its code lines against a document file by file; the totals are compared with
    the README's rounded ones by the poster that draws them."""

    def __init__(self, proof):
        self.dir = CHECKOUT / COMPACT
        if not (self.dir / "src").is_dir():
            raise ValueError(f"no {COMPACT}/ at {CHECKOUT}: the checkout must hold the compact edition as well "
                             "(a sparse checkout needs both folders)")
        self.blob = f"{REPO_URL}/blob/{proof.full}/{COMPACT}"
        self.tree = f"{REPO_URL}/tree/{proof.full}/{COMPACT}"
        src = self.dir / "src"
        paths = sorted(p.relative_to(src).with_suffix("").as_posix() for p in src.rglob("*.lean"))
        modules = {p.replace("/", ".") for p in paths}
        self.files = {p: File(p, (src / (p + ".lean")).read_text(encoding="utf-8"), modules) for p in paths}
        self.by_name = collections.defaultdict(list)
        for f in self.files.values():
            for d in f.decls:
                self.by_name[d.name].append(d)
        self.readme = self.doc("README.md")
        self.guide = self.doc("GUIDE.md")
        self.layout = layout_said(self.readme, f"{COMPACT}/README.md")
        self.three = three_said(self.guide, f"{COMPACT}/GUIDE.md")
        # GUIDE.md, section 2: the order to read `src/New` in, and the theorem each other folder mainly serves
        g = " ".join(self.guide.split())
        m = re.search(r"Read `src/New` in this order: (\w+); (\w+); then the definitions in (\w+), ", g)
        s = re.search(r"The other folders serve mainly A \(([\w, ]+)\), B \(([\w, ]+)\) and C \(([\w, ]+); for the "
                      r"twists, ([\w, ]+?) and (\w+)\)\.", g)
        if not m or not s:
            raise ValueError(f"{COMPACT}/GUIDE.md: cannot find its reading order or its sentence “The other folders "
                             "serve mainly …”")
        split = lambda x: [w.strip() for w in x.split(",")]
        self.first = list(m.groups())
        self.serves = {"A": split(s.group(1)), "B": split(s.group(2)), "C": split(s.group(3)),
                       "C, for the twists": split(s.group(4)) + [s.group(5)]}
        # README.md: the names of the main inequality, the one-sided bound and the theorem in half-plane form
        m = re.search(r"It proves the main inequality `([^`]+)`, the one-sided bound `([^`]+)` and `([^`]+)`\.",
                      " ".join(self.readme.split()))
        if not m:
            raise ValueError(f"{COMPACT}/README.md: cannot find its sentence “It proves the main inequality …”")
        self.proves = {"main": m.group(1), "one-sided": m.group(2), "grh": m.group(3)}
        self.theorems = main_theorems(self.files["Main"], f"{COMPACT}/src/Main.lean")
        # the files beside `src` in each edition, as the commit lists them: a build's own files are not among them
        out = subprocess.run(["git", "-C", str(CHECKOUT), "ls-tree", "-r", "--name-only", proof.full, "--",
                              EDITION, COMPACT], capture_output=True, text=True)
        if out.returncode:
            raise ValueError(f"git cannot list the files of {EDITION}/ and {COMPACT}/ at {proof.full[:10]}")
        self.beside = {e: sorted(ln[len(e) + 1:] for ln in out.stdout.split("\n")
                                 if ln.startswith(e + "/") and not ln.startswith(e + "/src/"))
                       for e in (EDITION, COMPACT)}

    def doc(self, name):
        return (self.dir / name).read_text(encoding="utf-8")

    def file_url(self, path, line=None):
        return f"{self.blob}/src/{path}.lean" + (f"#L{line}" if line else "")

    def folder_url(self, folder):
        return f"{self.tree}/src/{folder}"

    def doc_url(self, name):
        return f"{self.blob}/{name}"

    def decl(self, name):
        """The one declaration of that full name; raises when there is none or more than one."""
        ds = self.by_name.get(name, [])
        if len(ds) != 1:
            raise ValueError(f"{COMPACT}: {name}: {len(ds)} declarations, not one")
        return ds[0]


@functools.lru_cache(maxsize=None)
def load():
    return Proof()


def lean_files(edition):
    """Every `.lean` file of an edition in the checkout, in path order."""
    top = CHECKOUT / edition
    return sorted(f for f in top.glob("**/*.lean") if f.is_file() and ".lake" not in f.relative_to(top).parts)


def files_sha256(edition, files):
    """The hash the derived files record of the files they were read from: one `<sha256>  <path>` line a file."""
    h = hashlib.sha256()
    for f in files:
        rel = f.relative_to(CHECKOUT / edition).as_posix()
        h.update(f"{hashlib.sha256(f.read_bytes()).hexdigest()}  {edition}/{rel}\n".encode())
    return h.hexdigest()


@functools.lru_cache(maxsize=None)
def read_tactics():
    """lean-tactics.json, checked. Its hash is LEAN_TACTICS_SHA256. Its commit is the pin's. For each edition, the
    hash it records of the files it was counted from is the hash of the `.lean` files the checkout holds now,
    computed here the same way, so the counts are of the bytes the other posters read. And for the readable
    edition its folders, with the files of each, are the folders the reader finds under `src`. tools/tactics.py
    writes the file and says what it holds."""
    p = load()
    raw = (pathlib.Path(__file__).parent / "lean-tactics.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != LEAN_TACTICS_SHA256:
        raise ValueError(f"src/lean-tactics.json hashes to {digest[:12]}…, not {LEAN_TACTICS_SHA256[:12]}…: read "
                         "what changed, bring F5 and F6 up to date, and update LEAN_TACTICS_SHA256")
    t = json.loads(raw)
    if t["commit"] != p.full:
        raise ValueError(f"src/lean-tactics.json was counted at {t['commit'][:10]}, the posters are drawn from "
                         f"{p.commit}: change tools/meta-tactics.json and run tools/tactics.py")
    if set(t["editions"]) != {EDITION, COMPACT}:
        raise ValueError(f"src/lean-tactics.json holds the editions {sorted(t['editions'])}")
    for e, v in t["editions"].items():
        top = CHECKOUT / e
        if not top.is_dir():
            raise ValueError(f"no {e}/ at {CHECKOUT}: the checkout must hold both editions")
        files = lean_files(e)
        if files_sha256(e, files) != v["files_sha256"] or len(files) != v["totals"]["files"]:
            raise ValueError(f"src/lean-tactics.json was counted from other `.lean` files than {e}/ holds now "
                             f"({v['totals']['files']} files then, {len(files)} now): run tools/tactics.py")
    here = collections.Counter(p.folder(q) for q in p.files)
    there = {k: a["files"] for k, a in t["editions"][EDITION]["areas"].items() if k in here or "/" in k and
             k.split("/")[0] in TOP_FOLDERS}
    if there != dict(here):
        raise ValueError("src/lean-tactics.json and the reader give the folders of `src` different files: "
                         f"{sorted(set(there.items()) ^ set(here.items()))[:6]}")
    return t


@functools.lru_cache(maxsize=None)
def read_refs():
    """lean-refs.json, checked. Its hash is LEAN_REFS_SHA256. Its commit is the pin's. The hash it records of the
    readable edition's `.lean` files is the hash of the files the checkout holds now, so what was built is what the
    other posters read. Its files are the reader's files, with no more declarations joined than the reader finds
    in each; the declarations it counts are the reader's count; every declaration it names (not joined, not used,
    on the chain, in the graph) is one the reader finds at that file, and for the first three at that line and
    with that kind; a checker it names checked as many declarations as the export declares, with no error; and
    its theorems are those of Main.lean. tools/lean-refs.py writes the file and says what it holds. What the build cannot check is what only the compiled modules say: which declaration refers to which."""
    p = load()
    raw = (pathlib.Path(__file__).parent / "lean-refs.json").read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != LEAN_REFS_SHA256:
        raise ValueError(f"src/lean-refs.json hashes to {digest[:12]}…, not {LEAN_REFS_SHA256[:12]}…: read what "
                         "changed, bring R1, T2, F9 and F10 up to date, and update LEAN_REFS_SHA256")
    t = json.loads(raw)
    if t["commit"] != p.full:
        raise ValueError(f"src/lean-refs.json was read from a build at {t['commit'][:10]}, the posters are drawn "
                         f"from {p.commit}: change tools/meta-lean-refs.json and run tools/lean-refs.py")
    files = lean_files(EDITION)
    if files_sha256(EDITION, files) != t["files_sha256"] or len(files) != t["files"]:
        raise ValueError(f"src/lean-refs.json was read from a build of other `.lean` files than {EDITION}/ holds "
                         f"now ({t['files']} files then, {len(files)} now): run tools/lean-refs.py")
    if (t["toolchain"], t["mathlib"]) != ("leanprover/lean4:" + p.main["lean"], p.main["mathlib"]):
        raise ValueError("src/lean-refs.json was read with another toolchain or Mathlib than the proof pins: "
                         f"{t['toolchain']}, {t['mathlib'][:10]}")
    d = t["declarations"]
    by_file = t["by_file"]
    if set(by_file) != set(p.files) or any(by_file[q][2] > len(f.decls) or by_file[q][3] > by_file[q][2] or
                                           by_file[q][1] > by_file[q][0] for q, f in p.files.items()):
        raise ValueError("src/lean-refs.json and the reader give `src` different files, or a file more "
                         "declarations than it has")
    read = sum(len(f.decls) for f in p.files.values())
    sums = [sum(v[i] for v in by_file.values()) for i in range(4)]
    if (d["read"], d["joined"] + len(d["unjoined"]), d["used"] + d["unused"], len(t["unused"])) != (
            read, read, d["joined"], d["unused"]) or sums != [t["constants"]["all"], t["constants"]["used"],
                                                             d["joined"], d["used"]]:
        raise ValueError(f"src/lean-refs.json counts {d['read']} declarations and the reader {read}, or its counts "
                         "do not add up")
    where = {(x.name, x.file, x.line, x.kind) for f in p.files.values() for x in f.decls}
    for what in ("unused", "chain"):
        for e in t[what] + (d["unjoined"] if what == "unused" else []):
            if (e["declaration"], e["file"], e["line"], e["kind"]) not in where:
                raise ValueError(f"src/lean-refs.json names {e['declaration']} at {e['file']}:{e['line']}, which the "
                                 "reader does not find there")
    apart = {(e["declaration"], e["file"]) for e in d["unjoined"]}
    drawn = collections.Counter(x.name for q, f in p.files.items() for x in f.decls
                                if any(q == g or q.startswith(g + "/") for g in t["graph_files"])
                                and (x.name, q) not in apart)
    if set(drawn) != set(t["graph"]) or any(n > 1 for n in drawn.values()) or any(
            a not in drawn for v in t["graph"].values() for a in v):
        raise ValueError("src/lean-refs.json's graph is not of the declarations the reader finds under "
                         f"{t['graph_files']}")
    for ch in t["checked"]:
        if ch["declarations"] != t["export"]["declarations"] or ch["typechecker_errors"] != 0:
            raise ValueError(f"src/lean-refs.json: {ch['checker']} checked {ch['declarations']} declarations with "
                             f"{ch['typechecker_errors']} errors; the export declares {t['export']['declarations']}")
    if [x["theorem"] for x in t["theorems"]] != [x["name"] for x in p.main["theorems"]]:
        raise ValueError("src/lean-refs.json's theorems are not those of Main.lean")
    return t


@functools.lru_cache(maxsize=None)
def load_compact():
    return Compact(load())
