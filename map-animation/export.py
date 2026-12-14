"""Exports the near-you map's town (tools/nearby.py) as JSON for the 3D animation: same seed, same plan, every lot (not only the
ones the site's fixed camera shows)."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "site" / "tools"))
import nearby as N
rec = []
orig = N._box
def box(x0, y0, x1, y1, z0, z1, cls=None, d=0.0, bands=True, top="#FFFFFF", west="#F7F7F5", south="#E6E6E3"):
    rec.append(dict(b=[x0, y0, x1, y1], z=[z0, z1], cls=cls, bands=bands, top=top))
    return orig(x0, y0, x1, y1, z0, z1, cls, d, bands, top, west, south)
N._box = box
N._on_stage = lambda pts, pad=60: True
m = N.nearby_map()
bld, lm, flat = [], [], []
for r in rec:
    x0, y0, x1, y1 = r["b"]; z0, z1 = r["z"]
    if r["cls"] == "nb-b": bld.append(dict(b=r["b"], h=z1 - z0))
    elif r["cls"] == "nb-b nb-lm": lm.append(dict(b=r["b"], h=z1 - z0))
    elif z1 <= N.PLINTH + 1 and r["cls"] is None: flat.append(dict(b=r["b"], z=r["z"], top=r["top"]))
places = [dict(k=p["k"], name=p["name"], sub=p["sub"], box=p["box"], h=p["h"], at=p.get("at"), side=p.get("side", "c")) for p in N.PLACES]
out = dict(roads=N.ROADS, labels=N.LABELS, park=N.PARK, hub=N.HUB, hubH=N.HUB_H, plinth=N.PLINTH, floor=N.FLOOR, ave=N.AVE,
           blocks=N._blocks(), buildings=bld, landmarks=lm, flats=flat, places=places, sun=N.SUN)
json.dump(out, open("town.json", "w"))
print(len(bld), "buildings", len(lm), "landmarks", len(flat), "flats", len(out["blocks"]), "blocks")
