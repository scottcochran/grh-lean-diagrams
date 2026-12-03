"""F3 — Depth as geometry: every file of the proof on one wheel, rings by distance from Main.lean, sectors by
folder.

`Main` sits at the centre. A file's ring is its distance from `Main` along the `import` lines, counted
breadth-first: the fewest imports that lead from `Main` to it. Its sector is its folder, and within the sector its
place is its place in CONTENTS.md's order. Each file is a dot in its folder's colour with its name set along the
radius. Two chains are traced through the rings: the longest chain of imports, which T1 draws, and a shortest
chain from `Main` to the one file in the last ring. No other import is drawn: 1,733 of them would be a hairball,
and R2 counts them by folder. The build fails if the depth histogram, the unreached files or either chain differ
from what is recorded here."""
import collections
import math

import grh
import lib
from cards import band
from d_t1_deepest import PATH as CHAIN_T1
from lib import Canvas, escape, fill, fs, sonly

ID, SLUG = "F3", "depth"

W = 4200                          # wider than the other posters: 803 names do not fit rings of their width
G = 64
S = 13.5
R0, DR = 400, 69                  # the radius of ring 1 less DR, and the spacing of the rings
PITCH = 13                        # the smallest arc between two dots whose labels would meet, in pixels
LABEL = 10                        # the size of the names along the radius
GAP = 8                           # from a dot's centre to the start of its name
RIM = 230                         # from the last ring to the rim: room for a name and a sector's label

# How many files are at each distance from Main, and the files Main does not reach. The build fails if the import
# lines give others.
DEPTHS = {0: 1, 1: 1, 2: 1, 3: 5, 4: 9, 5: 12, 6: 36, 7: 72, 8: 113, 9: 151, 10: 130, 11: 90, 12: 56, 13: 24,
          14: 14, 15: 19, 16: 19, 17: 19, 18: 12, 19: 12, 20: 6, 21: 1}
UNREACHED = []
# A shortest chain of imports from Main to the file farthest from it: at each step, of the files that import the
# next one and are one ring nearer, the first in CONTENTS.md's order.
FARTHEST = [
    "Main", "New/Main", "New/Reduction/OneSidedBound", "New/Reduction/MainInequality",
    "New/Determinant/Twist/LongForms", "New/Congruences/FitTwistsExist",
    "New/Congruences/FirstOrder/DenominatorBound", "New/Congruences/GaloisRepresentations/BaseLevelOfLabel",
    "Lib/GaloisRep/TaylorWiles", "Lib/GaloisRep/Main/AllRanks", "Lib/ClassField/Avatar/LocalGlobalCompatibility",
    "Lib/GaloisRep/Main/OddRank", "Lib/GaloisRep/Main/SplitCase", "Lib/GaloisRep/Main/SeedRepresentation",
    "Lib/Shimura/Eigenspace", "Lib/Cohomology/WoodsHole", "Lib/Cohomology/PointClass/LinearIndependence",
    "Lib/Cohomology/PointClass/ProjectiveNonvanishing", "Lib/Cohomology/ProjectiveLine/TiltedLineFormula",
    "Lib/Cohomology/ProperBaseChange/Theorem", "Lib/Cohomology/ProperBaseChange/SubringSplitting",
    "Lib/Cohomology/ProperBaseChange/LineCharts",
]
# The sectors, clockwise from the top: the three files at the top, the folders of the argument in the guide's
# order, the two files at the top of Lib, and the subjects of Lib in CONTENTS.md's order. The build checks that
# these are the folders of the tree.
SECTOR_TOP = ("the top", ["Main", "New/Main", "Statements"])
SECTOR_LIB = ("Lib, top", ["Lib/Speed", "Lib/Base"])


def build():
    p = grh.load()
    order = {q: i for i, q in enumerate(list(p.contents) + ["Statements", "Main"])}
    dist = {"Main": 0}
    todo = ["Main"]
    while todo:
        nxt = []
        for q in todo:
            for i in sorted(p.files[q].imports, key=order.__getitem__):
                if i not in dist:
                    dist[i] = dist[q] + 1
                    nxt.append(i)
        todo = nxt
    hist = collections.Counter(dist.values())
    if dict(sorted(hist.items())) != DEPTHS:
        raise ValueError(f"F3: the depth histogram is {dict(sorted(hist.items()))}, written for {DEPTHS}")
    unreached = sorted(q for q in p.files if q not in dist)
    if unreached != UNREACHED:
        raise ValueError(f"F3: the files Main does not reach are {unreached}, written for {UNREACHED}")
    D = max(hist)
    last = [q for q in dist if dist[q] == D]
    if len(last) != 1:
        raise ValueError(f"F3: the last ring has {len(last)} files, and FARTHEST is a chain to the one file there")
    chain = [last[0]]
    while chain[-1] != "Main":
        q = chain[-1]
        chain.append(min((u for u in p.importers[q] if dist[u] == dist[q] - 1), key=order.__getitem__))
    chain.reverse()
    if chain != FARTHEST:
        raise ValueError(f"F3: the shortest chain from Main to the farthest file is {chain}, written for FARTHEST")
    for a, b in zip(CHAIN_T1, CHAIN_T1[1:]):
        if a not in p.files[b].imports:
            raise ValueError(f"F3: the step {a} – {b} of T1's chain is not an import")

    # ---------------------------------------------------------------------------------- sectors
    subjects = ["Lib/" + t.split(": ", 1)[0] for top, t in p.topic_order if top == "Lib"]
    sectors = [SECTOR_TOP] + [(t["folder"], p.under(t["folder"])) for t in p.topics] + [SECTOR_LIB] \
        + [(f, p.under(f)) for f in subjects]
    sector_of = {q: name for name, qs in sectors for q in qs}
    if sorted(sector_of) != sorted(p.files) or sum(len(qs) for _, qs in sectors) != len(p.files):
        raise ValueError("F3: the sectors do not hold every file of the tree once")
    names = [name for name, _ in sectors]

    def base(q):                                        # the name drawn: the last part of the path, or all of
        return q if q.count("/") < 2 else q.rsplit("/", 1)[-1]     # it for a file at the top (New/Main, Lib/Base)

    def radius(d):
        return R0 + d * DR if d else 0

    def reach(q):                                       # how far out the name of q ends
        return radius(dist[q]) + GAP + len(base(q)) * lib.MONO_EM * LABEL

    at = collections.defaultdict(list)                  # (sector, ring) -> files, in CONTENTS.md's order
    for q in sorted(dist, key=order.__getitem__):
        at[(sector_of[q], dist[q])].append(q)

    # A name is longer than the ring spacing, so it runs out through the rings beyond its own. A dot therefore
    # keeps PITCH pixels of arc from the dots of its own ring and from every dot nearer the centre whose name
    # reaches its ring. The dots of each ring are placed in the gaps those leave.
    def place(name, a0, width):
        """The angle of every file of a sector [a0, a0 + width), or None if a ring does not fit."""
        out = {}
        for d in range(1, D + 1):
            ks = at[(name, d)]
            if not ks:
                continue
            sp = PITCH / radius(d)
            inner = sorted(out[q] for q in out if reach(q) >= radius(d) - 6)
            walls = [a0 - sp / 2] + inner + [a0 + width + sp / 2]       # a sector's edge counts as half a gap
            gaps = [(walls[i], walls[i + 1]) for i in range(len(walls) - 1)]
            cap = [max(0, int((b - a) / sp + 1e-9) - 1) for a, b in gaps]
            if sum(cap) < len(ks):
                return None
            take = [len(ks) * c // sum(cap) for c in cap]
            rest = len(ks) - sum(take)
            for i in sorted(range(len(gaps)), key=lambda i: (-(len(ks) * cap[i] / sum(cap) - take[i]), i)):
                if rest == 0:
                    break
                if take[i] < cap[i]:
                    take[i] += 1
                    rest -= 1
            angles = []
            for (a, b), m in zip(gaps, take):
                angles += [a + (b - a) * (i + 1) / (m + 1) for i in range(m)]
            out.update(zip(ks, sorted(angles)))
        return out

    # The narrowest sector each folder fits in, found by bisection; then every sector is widened by the same
    # factor, so that together they fill the circle.
    fit = {}
    for name in names:
        lo, hi = 0.0, 2 * math.pi
        if place(name, 0.0, hi) is None:
            raise ValueError(f"F3: the sector {name} does not fit the whole circle; raise DR or lower PITCH")
        for _ in range(40):
            mid = (lo + hi) / 2
            if place(name, 0.0, mid) is None:
                lo = mid
            else:
                hi = mid
        fit[name] = hi
    total = sum(fit.values())
    if total > 2 * math.pi:
        raise ValueError(f"F3: the sectors need {total / (2 * math.pi):.2f} of the circle; raise DR or lower PITCH")
    start, width, angles = {}, {}, {}
    a = -math.pi / 2
    for name in names:
        start[name], width[name] = a, 2 * math.pi * fit[name] / total
        a += width[name]
        # The dots are spread over the whole sector where that fits; where the wider spread leaves a ring one gap
        # short, over the widest part of it, centred, that does.
        for k in range(20, -1, -1):
            w = fit[name] + (width[name] - fit[name]) * k / 20
            got = place(name, start[name] + (width[name] - w) / 2, w)
            if got is not None:
                break
        else:
            raise ValueError(f"F3: the sector {name} fits {fit[name]:.4f} radians alone and not in its place")
        angles.update(got)
    at_sector = {name: [q for q in qs if q != "Main"] for name, qs in sectors}
    pos = {"Main": (0.0, 0.0)}
    for q, th in angles.items():
        pos[q] = (radius(dist[q]) * math.cos(th), radius(dist[q]) * math.sin(th))
    angles["Main"] = -math.pi / 2

    n_imports = sum(len(f.imports) for f in p.files.values())
    c = Canvas(ID, "Depth as geometry: every file of the proof on one wheel, rings by distance from `Main.lean`, "
               "sectors by folder",
               f"`Main` sits at the centre. A file's ring is its distance from `Main` along the `import` lines, "
               "counted breadth-first: the fewest imports that lead from the five theorems to the file. Its sector "
               "is its folder, and within the sector its place is its place in the proof's own contents. Each of "
               f"the {len(dist)} files is a dot in its folder's colour, grey for `Lib`, with its name set along the "
               "radius; the name links to the file. Two chains are traced through the rings: the longest chain of "
               "imports, which diagram T1 draws, and a shortest chain to the file farthest from `Main`. No other "
               f"import is drawn, since the {n_imports:,} of them would be a hairball, and R2 counts them by "
               "folder. The wheel is the one frame where all the files fit one page: it shows how far each folder "
               "lies from the theorems, and where the proof is wide. A ring is a count of `import` lines, not of "
               "what a file uses. **No Lean was built** for this diagram.",
               W, f"`{grh.REPO}` at {p.commit}, the readable edition (`{grh.EDITION}/`): the `import` lines of every "
               "file under `src`, `CONTENTS.md` for the order, `GUIDE.md` for the folders of the argument. The "
               "depths, the sectors and the chains are computed; the sector widths are the diagram's own, sized so "
               "that no ring of a sector is crowded.",
               state=f"State drawn: {grh.REPO} at {p.commit}, edition {grh.EDITION}/")
    X0, X1 = c.x0, c.x1
    CW = (X1 - X0 - 4 * G) / 5

    def colx(i):
        return X0 + i * (CW + G)

    def span(n):
        return n * CW + (n - 1) * G

    def acc_of(name):
        return grh.FOLDER_ACCENT.get(name, "amber" if name == SECTOR_TOP[0] else "grey")

    # ---------------------------------------------------------------------------------- the wheel
    y = band(c, X0, c.y, "1 · The wheel")
    y += c.legend(X0, y, [("box", grh.FOLDER_ACCENT[t["folder"]], f"`{t['folder']}`") for t in p.topics]
                  + [("box", "amber", "the top"), ("box", "grey", "`Lib`"),
                     ("line", "red", "T1, the longest chain of imports"),
                     ("line", "violet", "a shortest chain to the farthest file")], title="Legend") + 20
    RMAX = radius(D) + RIM
    cx, cy = W / 2, y + RMAX
    if cx - RMAX < 8:
        raise ValueError(f"F3: the wheel is {2 * RMAX:.0f} pixels across, the canvas {W}")
    out = []
    for d in range(1, D + 1):                           # the rings and their numbers, up the vertical axis
        r = radius(d)
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" {sonly("line")} stroke-width="1"/>')
        out.append(f'<text x="{cx + 5:.1f}" y="{cy - r - 4:.1f}" font-family="{lib.SANS}" font-size="11" '
                   f'{fill("faint")}>{d}</text>')
    placed = []                                         # the boxes of the sector labels set so far
    for name in names:                                  # the sector lines and labels
        th = start[name]
        out.append(f'<line x1="{cx + radius(1) * 0.6 * math.cos(th):.1f}" y1="{cy + radius(1) * 0.6 * math.sin(th):.1f}" '
                   f'x2="{cx + (RMAX - 40) * math.cos(th):.1f}" y2="{cy + (RMAX - 40) * math.sin(th):.1f}" '
                   f'{sonly("line")} stroke-width="1" stroke-dasharray="4 4"/>')
        # The label is set level, centred on the sector's middle angle, just outside the names of the sector and
        # of any other dot within the label's width of that angle; it moves outward until it meets no label
        # already set.
        mid = start[name] + width[name] / 2
        n_sec = sum(len(at[(name, d)]) for d in range(D + 1))
        label = f"{name.split('/', 1)[-1] if '/' in name else name} · {n_sec}"
        lw, lh = lib.text_width(label, 14, True), 14
        inset = abs(math.cos(mid)) * lw / 2 + abs(math.sin(mid)) * lh / 2
        r = max(reach(q) for q in at_sector[name])
        for _ in range(3):
            half = (lw / 2 + 12) / r
            near = [reach(q) for q in angles if q != "Main"
                    and abs((angles[q] - mid + math.pi) % (2 * math.pi) - math.pi) < half]
            r = max([r] + near)
        r += 16 + inset
        while True:
            lx, ly = cx + r * math.cos(mid), cy + r * math.sin(mid)
            box = (lx - lw / 2 - 6, ly - lh / 2 - 4, lx + lw / 2 + 6, ly + lh / 2 + 4)
            if not any(box[0] < o[2] and o[0] < box[2] and box[1] < o[3] and o[1] < box[3] for o in placed):
                break
            r += 10
        if r + inset > RMAX - 8:
            raise ValueError(f"F3: the label of the sector {name} does not fit inside the rim; raise RIM")
        placed.append(box)
        out.append(f'<text x="{lx:.1f}" y="{ly + lh * 0.35:.1f}" font-family="{lib.SANS}" font-size="14" '
                   f'font-weight="bold" text-anchor="middle" {fill(acc_of(name))}>{escape(label)}</text>')
    for path, acc, sw, op in ((CHAIN_T1, "red", 1.6, 0.5), (FARTHEST, "violet", 2.6, 0.75)):
        pts = " L ".join(f"{cx + pos[q][0]:.1f} {cy + pos[q][1]:.1f}" for q in path)
        out.append(f'<path d="M {pts}" {sonly(acc)} stroke-width="{sw}" stroke-opacity="{op}" '
                   f'stroke-linejoin="round"/>')
    # The dots and the names. A name is the last part of the file's path; it is a link to the file's card on the
    # poster that draws it, else to the file in the proof's repository at the pin.
    for q in sorted(pos, key=order.__getitem__):
        px, py = pos[q]
        acc = grh.accent(q)
        x, yy = cx + px, cy + py
        out.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="3.8" {fs(acc, "bg")} stroke-width="1.1"/>')
        th = angles[q]
        flip = math.cos(th) < -1e-9
        tx, ty = x + GAP * math.cos(th), yy + GAP * math.sin(th)
        module = p.files[q].module
        if module in lib.REGISTRY:
            href = f"{lib.REGISTRY[module]}#{module}"
            c.links_out += 1
        else:
            href = lib.EXTERNAL[module]
            c.links_ext += 1
        out.append(f'<a href="{escape(href)}"><text x="{tx:.1f}" y="{ty + LABEL * 0.35:.1f}" '
                   f'transform="rotate({math.degrees(th) + (180 if flip else 0):.1f} {tx:.1f} {ty:.1f})" '
                   f'font-family="{lib.MONO}" font-size="{LABEL}" text-anchor="{"end" if flip else "start"}" '
                   f'{fill(acc)}>{escape(base(q))}</text></a>')
    c.add("\n".join(out), cy + RMAX)
    c.blocks.append((cx - RMAX, cy - RMAX, cx + RMAX, cy + RMAX, "wheel"))
    y = cy + RMAX + 50

    # ---------------------------------------------------------------------------------- reading it
    y = band(c, X0, y, "2 · Reading the wheel, and how far each folder lies from the theorems")
    t1_max = max(dist[q] for q in CHAIN_T1)
    beyond = [q for q in dist if dist[q] > t1_max]
    beyond_by = collections.Counter(p.folder(q) for q in beyond)
    new_max = max(dist[q] for q in dist if q.startswith("New/"))
    full = sorted(hist, key=lambda d: (-hist[d], d))[:2]
    n_lib_far = sum(1 for q in dist if dist[q] > new_max)
    key = [
        "**Ring** n holds the files n imports from `Main`: ring 1 is the file `Main` imports, ring 2 what that "
        "file imports, and so on outward, each file at the first ring that reaches it. An import can go inward, "
        "outward or along a ring; only the shortest chain sets the ring. The rings are numbered up the vertical "
        "axis.",
        "**Sector** is folder, clockwise from the top: the three files at the top, the eight folders of the "
        "argument in the guide's order, then `Lib`, subject by subject. A sector's width is set by its fullest "
        "rings, so that no two names meet; it is not the folder's size. The label at the rim counts the folder's "
        "files.",
        "**The names** read along the radius, in the folder's colour: the last part of the file's path. A "
        "dot's place within its sector and ring is the file's place in `CONTENTS.md`. A name links to the file's "
        "card on the diagram that draws it, where one does (R3 to R7 and T1 draw files), else to the file in the proof's repository.",
        f"**The chains.** In red, the {len(CHAIN_T1)} files of T1, the longest chain of imports: it is long "
        "because it doubles back, so it moves inward, outward and along the rings. In violet, a shortest chain "
        f"from `Main` to `{FARTHEST[-1]}`, the one file in ring {D}: {len(FARTHEST)} files, one step outward "
        "for each ring.",
    ]
    nums = [
        f"**All {len(p.files)} files are reached** from `Main`, so the import lines leave no file aside. The "
        f"last ring is {D}. By ring: " + ", ".join(f"{hist[d]} at {d}" for d in sorted(hist)) + ".",
        f"**The fullest rings** are {full[0]} and {full[1]}, with {hist[full[0]]} and {hist[full[1]]} files.",
        f"**The argument ends at ring {new_max}.** No file of `New` is farther from `Main`; the {n_lib_far} files "
        "beyond are all in `Lib`.",
        f"**The longest chain stays within ring {t1_max}.** {len(beyond)} files lie farther from `Main` than any "
        "file on T1's chain; the folders with the most of them are "
        + ", ".join(f"`{f}` ({n})" for f, n in sorted(beyond_by.items(), key=lambda t: (-t[1], t[0]))[:3])
        + f". The longest chain of imports below any of them has {max(p.depth(q) for q in beyond) + 1} files, "
        f"against T1's {len(CHAIN_T1)}: far from the theorems is not the same as high above the foundations.",
    ]
    rows = []
    for name, qs in sectors:
        ds = sorted(dist[q] for q in qs)
        rows.append({"cells": [f"`{name}`" if "/" in name else name, str(len(ds)), str(ds[0]),
                               str(ds[len(ds) // 2]), str(ds[-1]),
                               ", ".join(f"{d}: {len(at[(name, d)])}" for d in range(D + 1) if at[(name, d)])],
                     "accent": acc_of(name)})
    hk = max(c.card(0, 0, span(2), "How to read the wheel", key, draw=False, size=S),
             c.card(0, 0, span(1), "In numbers", nums, draw=False, size=S))
    c.card(colx(0), y, span(2), "How to read the wheel", key, "grey", h=hk, size=S, tint=False)
    c.card(colx(2), y, span(1), "In numbers", nums, "grey", h=hk, size=S, tint=False)
    tw = [250, 70, 90, 90, 90]
    c.table(colx(3), y, [("Folder", tw[0]), ("Files", tw[1]), ("Nearest", tw[2]), ("Median", tw[3]),
                         ("Farthest", tw[4]), ("By ring", span(2) - sum(tw))], rows, size=S)
    return c
