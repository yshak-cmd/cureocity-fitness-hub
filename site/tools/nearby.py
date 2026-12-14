"""The near-you map on Home (the user, 7 Dec 2026: "We're near you", after a white clay isometric reference).

A white clay model of the hub's corner of Panampilly Nagar, drawn as SVG (elevation 20deg, azimuth 40deg, the camera of the user's
hub render). The render and the trees were taken out at the user's request, 7 Dec night; on their third pass the same night the hub
became a plain clay block a little larger than its neighbours (about the size of Happy Cup's building), with the Cureocity Fitness
Hub logo on its south face and a soft rose glow on the ground around it. Roads and landmarks follow Google Maps as of 7 Dec 2026,
simplified to a grid; the other buildings are generic and seeded, so every build draws the same town.

World units: x east, y south, z up. Roughly 1 unit = 0.3 m, with the hub drawn a little larger than life so it reads.
"""
import math
import random

PHI, BETA = 20.0, 40.0
SP, CP = math.sin(math.radians(PHI)), math.cos(math.radians(PHI))
CB, SB = math.cos(math.radians(BETA)), math.sin(math.radians(BETA))
PLINTH = 4.0
FLOOR = 14.0
SUN = (0.55, 0.15)          # shadow per unit of height: the render is lit from the west, so shadows fall east (to the right)


def P(x, y, z=0.0):
    return (x * CB + y * SB, -(x * SB - y * CB) * SP - z * CP)


def depth(x, y):
    return x * SB - y * CB


def f(v):
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


def poly(pts, fill, extra=""):
    return f'<path d="M{" ".join(f(x) + " " + f(y) for x, y in pts)}Z" fill="{fill}"{extra}/>'


# ------------------------------------------------------------------ the town plan
AVE = (204, 238, 262, 296)          # Panampilly Nagar Avenue: west carriageway, tree median, east carriageway
ROADS = [                            # (x0, y0, x1, y1)
    (AVE[0], -1400, AVE[1], 1400), (AVE[2], -1400, AVE[3], 1400),
    (-140, -272, -116, 344),        # St A, the hub's street
    (-384, -272, -360, 344),        # B St
    (-1400, -272, AVE[0], -248),    # 10th B Cross Rd
    (-1400, 320, AVE[0], 344),      # KC Abraham Master Rd
    (-1400, -564, AVE[0], -540),    # a lane to the north
    (-1400, 600, AVE[0], 624),      # a lane to the south
    (AVE[3], -620, 1400, -596),     # 11th Cross Rd
    (AVE[3], -300, 754, -280),      # lanes east of the avenue
    (AVE[3], 186, 754, 206),
    (730, -1400, 754, 1400),        # ABS Rd
]
LABELS = [                           # (text, along: "ns" or "ew", the road's centre line, where the text starts)
    ("PANAMPILLY NAGAR AVENUE", "ns", (AVE[0] + AVE[1]) / 2, 70),
    ("ST A", "ns", -128, 150),
    ("10TH B CROSS RD", "ew", -260, -350),
    ("KC ABRAHAM MASTER RD", "ew", 332, -330),
    ("11TH CROSS RD", "ew", -608, 380),
]
CLEAR = (-114, -90, 96, 170)        # no other buildings here, so the hub stands free
HUB = (-106, -52, -2, 34)           # the hub's footprint (its west face runs along St A), a little larger than Happy Cup's
HUB_H = 70                          # its height above the plinth: taller than any neighbour, with a clean band for the sign
FRONT = (-372, -70, -146, 196)      # open ground across St A, so nothing in front hides the hub

# the places people know. Gokul and Happy Cup sit across the avenue; Fabindia is next door.
PLACES = [
    # Fabindia stands behind the hub from this camera: its pin sits on the corner of its roof that shows past the hub
    dict(k="fab", name="Fabindia", sub="Next door", box=(-112, -238, -26, -130), h=46, stem=74, at=(-98, -222), side="l"),
    dict(k="cup", name="Happy Cup Cafe", sub="Across the avenue", box=(302, -186, 384, -112), h=40, stem=58, side="r"),
    dict(k="gok", name="Gokul Oottupura", sub="Down the avenue", box=(302, 420, 392, 500), h=52, stem=58, side="l"),
]
PARK = (476, -12, 704, 170, "NANDAVANAM PARK")

# what the stage shows: x, y, w, h. Eleventh pass (8 Dec): moved 126 left so the hub stands on the page's centre line, under the head
VB = (-726, -345, 1360, 500)


def _blocks():
    """Every rectangle between the roads, inset for the pavement."""
    xs = sorted({-1400, 1400} | {r[0] for r in ROADS} | {r[2] for r in ROADS})
    ys = sorted({-1400, 1400} | {r[1] for r in ROADS} | {r[3] for r in ROADS})
    cells = []
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            x0, x1, y0, y1 = xs[i], xs[i + 1], ys[j], ys[j + 1]
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            if any(r[0] <= cx <= r[2] and r[1] <= cy <= r[3] for r in ROADS):
                continue
            cells.append([x0, y0, x1, y1])
    # merge neighbours that no road divides, first along x, then along y
    def merge(cs, ax):
        cs = sorted(cs, key=lambda c: (c[1 - ax], c[3 - ax], c[ax]))
        out = []
        for c in cs:
            if out:
                p = out[-1]
                if p[1 - ax] == c[1 - ax] and p[3 - ax] == c[3 - ax] and p[2 + ax] == c[ax]:
                    p[2 + ax] = c[2 + ax]
                    continue
            out.append(list(c))
        return out
    cells = merge(merge(cells, 0), 1)
    e = 5
    return [(x0 + e, y0 + e, x1 - e, y1 - e) for x0, y0, x1, y1 in cells]


def _hit(a, b, pad=0):
    return not (a[2] + pad <= b[0] or b[2] + pad <= a[0] or a[3] + pad <= b[1] or b[3] + pad <= a[1])


def _on_stage(pts, pad=60):
    x, y, w, h = VB
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return max(xs) > x - pad and min(xs) < x + w + pad and max(ys) > y - pad and min(ys) < y + h + pad


# ------------------------------------------------------------------ drawing
def _box(x0, y0, x1, y1, z0, z1, cls=None, d=0.0, bands=True, top="#FFFFFF", west="#F7F7F5", south="#E6E6E3"):
    tp = [P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)]
    wf = [P(x0, y0, z0), P(x0, y1, z0), P(x0, y1, z1), P(x0, y0, z1)]
    sf = [P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)]
    s = poly(wf, west) + poly(sf, south) + poly(tp, top)
    if bands:
        n = int((z1 - z0) // FLOOR)
        e = 6
        for k in range(n):
            za, zb = z0 + k * FLOOR + 6, z0 + k * FLOOR + 11
            if y1 - y0 > 2 * e + 6:
                s += poly([P(x0, y0 + e, za), P(x0, y1 - e, za), P(x0, y1 - e, zb), P(x0, y0 + e, zb)], "#F0F0EE")
            if x1 - x0 > 2 * e + 6:
                s += poly([P(x0 + e, y1, za), P(x1 - e, y1, za), P(x1 - e, y1, zb), P(x0 + e, y1, zb)], "#DFDFDC")
        # a parapet line on the roof
        s += poly([P(x0 + 3, y0 + 3, z1), P(x1 - 3, y0 + 3, z1), P(x1 - 3, y1 - 3, z1), P(x0 + 3, y1 - 3, z1)], "none",
                  ' stroke="#EDEDEA" stroke-width=".8"')
    if cls:
        return f'<g class="{cls}" style="--d:{d:.2f}s">{s}</g>', wf + sf + tp
    return s, wf + sf + tp


def _hub(d):
    """The hub in white clay: a plain block a little larger than its neighbours, a glass shopfront at street level on its two
    visible faces, ribbon windows up the west face, and the Cureocity Fitness Hub logo (assets/img/logo-hub-ink.png, 509 x 132)
    laid on the south face, below the roof. Returns the svg, its screen points and the middle of its roof."""
    x0, y0, x1, y1 = HUB
    z0, zt = PLINTH, PLINTH + HUB_H
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    out, pts = [], []
    g, p = _box(x0, y0, x1, y1, z0, zt, bands=False, top="#FFFFFF", west="#F9F9F7", south="#ECECE9")
    out.append(g); pts.extend(p)
    # the shopfront: one storey of glass along both faces, with mullions
    sz0, sz1, e = z0 + 1.5, z0 + 12, 5
    out.append(poly([P(x0, y0 + e, sz0), P(x0, y1 - e, sz0), P(x0, y1 - e, sz1), P(x0, y0 + e, sz1)], "#DCDDDA"))
    out.append(poly([P(x0 + e, y1, sz0), P(x1 - e, y1, sz0), P(x1 - e, y1, sz1), P(x0 + e, y1, sz1)], "#D2D3D0"))
    mull = "".join(f"M{f(P(x0, y, sz0)[0])} {f(P(x0, y, sz0)[1])}L{f(P(x0, y, sz1)[0])} {f(P(x0, y, sz1)[1])}" for y in range(int(y0 + e) + 9, int(y1 - e), 9))
    mull += "".join(f"M{f(P(x, y1, sz0)[0])} {f(P(x, y1, sz0)[1])}L{f(P(x, y1, sz1)[0])} {f(P(x, y1, sz1)[1])}" for x in range(int(x0 + e) + 9, int(x1 - e), 9))
    out.append(f'<path d="{mull}" stroke="#F4F4F2" stroke-width=".9"/>')
    # ribbon windows up the west face, one per floor
    for k in range(4):
        za, zb = z0 + 18 + k * 12, z0 + 23 + k * 12
        out.append(poly([P(x0, y0 + e, za), P(x0, y1 - e, za), P(x0, y1 - e, zb), P(x0, y0 + e, zb)], "#EFEFEC"))
    # the parapet, and a small plant room on the roof
    out.append(poly([P(x0 + 3, y0 + 3, zt), P(x1 - 3, y0 + 3, zt), P(x1 - 3, y1 - 3, zt), P(x0 + 3, y1 - 3, zt)], "none", ' stroke="#EDEDEA" stroke-width=".8"'))
    g, p = _box(x1 - 34, y0 + 10, x1 - 12, y0 + 30, zt, zt + 7, bands=False)
    out.append(g); pts.extend(p)
    # the logo, laid on the south face: image pixels (u, v) go to the world point (lx + u*sc, y1, lz - v*sc)
    lw = (x1 - x0) * .84
    sc = lw / 509
    lx, lz = cx - lw / 2, zt - 9
    ox, oy = P(lx, y1 + .2, lz)
    m = (sc * CB, -sc * SB * SP, 0.0, sc * CP, ox, oy)
    out.append(f'<image href="/assets/img/logo-hub-ink.png" width="509" height="132" preserveAspectRatio="none" '
               f'transform="matrix({" ".join(f"{v:.4f}" for v in m)})"/>')
    return f'<g class="nb-b nb-hq" style="--d:{d:.2f}s">{"".join(out)}</g>', pts, (cx, cy, zt + 7)


def _shadow_box(x0, y0, x1, y1, h):
    dx, dy = SUN[0] * h, SUN[1] * h
    pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0 + dx, y0 + dy), (x1 + dx, y0 + dy), (x1 + dx, y1 + dy), (x0 + dx, y1 + dy)]
    sp = [P(x, y, PLINTH) for x, y in pts]
    return poly(_hull(sp), "#1E2028")


def _hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts
    def cr(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def _label(text, along, mid, start, size=10.5):
    # turned to run along the road, but not laid flat, so it stays easy to read
    if along == "ns":
        x, y, ang = mid, start, math.degrees(math.atan2(CB * SP, SB))
    else:
        x, y, ang = start, mid, math.degrees(math.atan2(-SB * SP, CB))
    e, g = P(x, y, 0.6)
    return f'<text transform="translate({f(e)} {f(g)}) rotate({ang:.1f})" font-size="{size}" dy=".36em" letter-spacing="1.5">{text}</text>'


def nearby_map():
    rnd = random.Random(682036)
    hx, hy = (HUB[0] + HUB[2]) / 2, (HUB[1] + HUB[3]) / 2
    hub_scr = P(hx, hy)

    def delay(px, py):
        # everything rises outward from the hub
        dist = math.hypot(px - hub_scr[0], (py - hub_scr[1]) * 1.6)
        return .12 + dist / 1700

    ground = []
    # the ground: a faint grid, like a model on a cutting mat
    gx = "".join(f'M{f(P(v, -1400)[0])} {f(P(v, -1400)[1])}L{f(P(v, 1400)[0])} {f(P(v, 1400)[1])}' for v in range(-1392, 1400, 48))
    gy = "".join(f'M{f(P(-1400, v)[0])} {f(P(-1400, v)[1])}L{f(P(1400, v)[0])} {f(P(1400, v)[1])}' for v in range(-1392, 1400, 48))
    ground.append(f'<path d="{gx}{gy}" stroke="rgba(20,20,22,.045)" stroke-width=".8" fill="none"/>')
    # the roads: the ground itself, with a faint centre line on the two-way streets
    for x0, y0, x1, y1 in ROADS:
        ground.append(poly([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], "#F0F0ED", ' stroke="rgba(20,20,22,.07)" stroke-width=".8"'))
    for x0, y0, x1, y1 in ROADS:
        if x1 - x0 < y1 - y0:
            cx = (x0 + x1) / 2
            a, b = P(cx, max(y0, -1400)), P(cx, min(y1, 1400))
        else:
            cy = (y0 + y1) / 2
            a, b = P(max(x0, -1400), cy), P(min(x1, 1400), cy)
        ground.append(f'<path d="M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}" stroke="#FFFFFF" stroke-width="1" stroke-dasharray="7 9"/>')

    blocks = _blocks()
    reserved = [CLEAR, FRONT, PARK[:4]] + [p["box"] for p in PLACES]
    # keep the ground in front of each road name open, so no building hides it
    for text, along, mid, start in LABELS:
        n = len(text) * 10.5 * .68 / (.69 if along == "ns" else .8)
        reserved.append((mid - 80, start - 10, mid, start + n + 10) if along == "ns" else (start - 10, mid, start + n + 10, mid + 80))
    items = []          # (depth, svg, screen points)
    plinths = []
    shadows = []

    for b in blocks:
        x0, y0, x1, y1 = b
        top, west, south = "#FBFBFA", "#F1F1EE", "#E2E2DF"
        if b[0] <= PARK[0] and b[2] >= PARK[2] and b[1] <= PARK[1] and b[3] >= PARK[3]:
            pass

        # lots: rows of houses and small blocks, a few left as gardens
        y = y0 + 4
        while y < y1 - 30:
            lh = rnd.choice([64, 72, 80, 92])
            if y + lh > y1 - 4:
                lh = y1 - 4 - y
            if lh < 34:
                break
            x = x0 + 4
            while x < x1 - 30:
                lw = rnd.choice([62, 70, 78, 90])
                if x + lw > x1 - 4:
                    lw = x1 - 4 - x
                if lw < 34:
                    break
                lot = (x, y, x + lw, y + lh)
                lsx, lsy = P(x + lw / 2, y + lh / 2)
                far = math.hypot(lsx - hub_scr[0], (lsy - hub_scr[1]) * 1.8)
                keep = rnd.random() < max(.18, .62 - far / 1500)
                if keep and not any(_hit(lot, r, 6) for r in reserved):
                    bx0, by0, bx1, by1 = x + 9, y + 9, x + lw - 9, y + lh - 9
                    cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
                    if rnd.random() < .3:
                        # a garden: a low lawn (no trees, the user, 7 Dec night); the draws stay so the town keeps its shape
                        for _ in range(rnd.choice([1, 2, 2, 3])):
                            rnd.uniform(bx0 + 10, bx1 - 10), rnd.uniform(by0 + 10, by1 - 10), rnd.uniform(9, 13)
                        g, pts = _box(bx0, by0, bx1, by1, PLINTH - 1, PLINTH + .6, bands=False, top="#F4F5F2", west="#ECEDE9", south="#E1E3DE")
                        if _on_stage(pts):
                            plinths.append(g)
                    else:
                        h = PLINTH + rnd.choice([2, 2, 2, 3, 3, 4]) * FLOOR
                        sx, sy = P(cx, cy)
                        g, pts = _box(bx0, by0, bx1, by1, PLINTH, h, cls="nb-b", d=delay(sx, sy))
                        if _on_stage(pts):
                            items.append((depth(cx, cy), g, pts))
                            shadows.append(_shadow_box(bx0, by0, bx1, by1, h - PLINTH))
                x += lw + 10
            y += lh + 10

    # the landmarks
    pins = []
    for p in PLACES:
        x0, y0, x1, y1 = p["box"]
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        h = PLINTH + p["h"]
        sx, sy = P(cx, cy)
        g, pts = _box(x0, y0, x1, y1, PLINTH, h, cls="nb-b nb-lm", d=delay(sx, sy))
        items.append((depth(cx, cy), g, pts))
        shadows.append(_shadow_box(x0, y0, x1, y1, h - PLINTH))
        ax, ay = P(*p.get("at", (cx, cy)), h)
        pins.append(dict(p, ax=ax, ay=ay, d=delay(sx, sy) + .5))

    # (side: "l" hangs the label to the left of its stem, "r" to the right, otherwise it is centred)
    # the park: a lawn with its name on the grass (no trees)
    x0, y0, x1, y1, name = PARK
    lawn, _ = _box(x0, y0, x1, y1, PLINTH - 1, PLINTH + .6, bands=False, top="#F2F4EF", west="#E9ECE5", south="#DEE2DA")
    plinths.append(lawn)

    # the avenue's median, a low kerb
    m0, m1 = AVE[1], AVE[2]
    s, _ = _box(m0, -1400, m1, 1400, 0, 3, bands=False, top="#F7F7F5", west="#EDEDEA", south="#E2E2DF")
    plinths.append(s)

    # the hub, in clay, rising first; a contact shadow under it and a softer one falling east
    hx0, hy0, hx1, hy1 = HUB
    g, hpts, htop = _hub(.12)
    items.append((depth(hx, hy), g, hpts))
    hub_sh = (poly(_hull([P(x, y) for x in (hx0 - 14, hx1 + 12) for y in (hy0 - 12, hy1 + 14)]), "#1E2028", ' opacity=".5"')
              + _shadow_box(hx0 - 4, hy0 - 2, hx1 + 2, hy1 + 4, HUB_H))
    # the highlight: a soft rose glow on the ground around the hub
    hub_glow = poly(_hull([P(x, y, PLINTH) for x in (hx0 - 30, hx1 + 30) for y in (hy0 - 30, hy1 + 30)]), "#E0505A")

    labels = [_label(*l) for l in LABELS]
    labels.append(_label(PARK[4], "ns", PARK[0] + 14, PARK[1] + 24, 9.5))

    items.sort(key=lambda t: -t[0])

    # the hub's pin stands on its roof
    tx, ty = P(*htop)
    pins.insert(0, dict(k="hub", name="Cureocity Fitness Hub", sub="Door 56, RCC Building", ax=tx, ay=ty, stem=34, d=.35))

    defs = ('<defs><filter id="nbBlur" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter>'
            '<filter id="nbBlur2" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="9"/></filter>'
            '<filter id="nbGlow" x="-40%" y="-80%" width="180%" height="260%"><feGaussianBlur stdDeviation="16"/></filter></defs>')
    back_svg = (defs + '<g class="nb-ground">' + "".join(ground) + "</g>"
                + '<g class="nb-plinths">' + "".join(plinths) + "</g>"
                + '<g class="nb-labels">' + "".join(labels) + "</g>"
                + '<g class="nb-sh"><g filter="url(#nbBlur)" opacity=".1">' + "".join(shadows) + "</g>"
                + '<g filter="url(#nbBlur2)" opacity=".2">' + hub_sh + "</g>"
                + '<g filter="url(#nbGlow)" opacity=".22">' + hub_glow + "</g></g>"
                + "".join(s for _, s, _ in items))
    return dict(vb=VB, back=back_svg, pins=pins)


if __name__ == "__main__":
    m = nearby_map()
    print(len(m["back"]), "bytes;", [(p["k"], round(p["ax"]), round(p["ay"])) for p in m["pins"]])
