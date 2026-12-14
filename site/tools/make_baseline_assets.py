"""Make the baseline section's assets from the user's references (7 Dec):
   source-images/baseline-figure-supplied.webp -> baseline-figure.webp (the silhouette photo) and baseline-xray.webp
   (a blue X-ray / wireframe layer cut to the same figure, transparent elsewhere);
   source-images/blueprint-head-supplied.webp -> blueprint-head.webp (the wireframe head, cropped inside its grey frame)."""
import cv2
import numpy as np

SRC = str(__import__("pathlib").Path(__file__).resolve().parents[2] / "source-images") + "/"
OUT = str(__import__("pathlib").Path(__file__).resolve().parents[1] / "assets" / "img") + "/"
PREV = "/tmp/"

im = cv2.imread(SRC + "baseline-figure-supplied.webp")
H, W = im.shape[:2]
lum = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)

# --- matte: the figure is near black on a light-to-blue sky
soft = np.clip((100 - lum) / 30, 0, 1)
hard = (soft > .5).astype(np.uint8)
hard = cv2.morphologyEx(hard, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(hard)
big = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
hard = (lab == big).astype(np.uint8)
alpha = np.clip(np.maximum(soft * cv2.GaussianBlur(hard.astype(np.float32), (0, 0), 3), cv2.GaussianBlur(hard.astype(np.float32), (0, 0), .8)), 0, 1)
inside = hard.astype(np.float32)

# --- per-row span of the body (smoothed down the figure) -> a cylinder coordinate
body = cv2.morphologyEx(hard, cv2.MORPH_OPEN, np.ones((25, 25), np.uint8))  # drop hair wisps for the span
Lr = np.full(H, np.nan, np.float32); Rr = np.full(H, np.nan, np.float32)
for y in range(H):
    xs = np.flatnonzero(body[y])
    if xs.size > 20: Lr[y], Rr[y] = xs[0], xs[-1]
ok = ~np.isnan(Lr)
idx = np.arange(H)
Lr = np.interp(idx, idx[ok], Lr[ok]); Rr = np.interp(idx, idx[ok], Rr[ok])
Lr = cv2.GaussianBlur(Lr.reshape(-1, 1), (0, 0), 18).ravel(); Rr = cv2.GaussianBlur(Rr.reshape(-1, 1), (0, 0), 18).ravel()
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
u = np.clip((xx - Lr[:, None]) / np.maximum(Rr - Lr, 1)[:, None], 0, 1)
theta = np.arcsin(np.clip(2 * u - 1, -1, 1))          # -pi/2 .. pi/2 across the body
depth = np.cos(theta)                                    # 1 at the middle, 0 at the sides


def lines(field, period, width):
    f = np.abs(((field / period) + .5) % 1 - .5) * period
    return np.clip(1 - f / width, 0, 1)


D = cv2.distanceTransform(hard, cv2.DIST_L2, 5)
lat = lines(yy + 34 * depth, 30, 1.3)                    # rings round the body
mer = lines(theta * 180 / np.pi, 180 / 16, .55 / np.maximum(depth, .25) * (180 / np.pi) / np.maximum(Rr - Lr, 1)[:, None] * 2.4)
mer = lines(theta, np.pi / 16, 1.0) * 0  # placeholder, replaced below
# meridians in pixel units: distance to the nearest theta line, converted to px via the local scale
step = np.pi / 16
dth = np.abs(((theta / step) + .5) % 1 - .5) * step
px = dth * (Rr - Lr)[:, None] / 2 * np.maximum(depth, .08)
mer = np.clip(1 - px / 1.15, 0, 1)
rim = np.clip(1 - D / 6, 0, 1) * inside
rim_glow = cv2.GaussianBlur(rim, (0, 0), 5) * 1.3 + cv2.GaussianBlur(rim, (0, 0), 18) * .8
edge = np.clip(1 - depth, 0, 1)

L = (lat * (.30 + .55 * edge) + mer * (.22 + .5 * edge)) * inside
base = np.array([0.16, 0.06, 0.02], np.float32)    # BGR deep navy
line_c = np.array([1.0, 0.78, 0.52], np.float32)   # BGR ~ #85C7FF
rim_c = np.array([1.0, 0.93, 0.84], np.float32)    # BGR ~ #D6EDFF
fill_c = np.array([0.98, 0.50, 0.14], np.float32)  # BGR ~ #2480FA
glow = np.clip(rim_glow, 0, 1.2)
rgb = (base[None, None, :] * inside[..., None]
       + fill_c[None, None, :] * ((.10 + .32 * edge ** 2) * inside)[..., None]
       + line_c[None, None, :] * L[..., None]
       + rim_c[None, None, :] * glow[..., None])
rgb = np.clip(rgb, 0, 1)
a = np.clip(alpha * .97 + np.clip(glow, 0, 1) * .5, 0, 1)
out = np.dstack([np.clip(rgb / np.maximum(a[..., None], 1e-3), 0, 1) * 255, a * 255]).astype(np.uint8)
cv2.imwrite(OUT + "baseline-xray.webp", out, [cv2.IMWRITE_WEBP_QUALITY, 84])
cv2.imwrite(OUT + "baseline-figure.webp", im, [cv2.IMWRITE_WEBP_QUALITY, 82])
comp = im.astype(np.float32) / 255 * (1 - a[..., None]) + (out[..., :3].astype(np.float32) / 255) * a[..., None]
cv2.imwrite(PREV + "xray-prev.jpg", cv2.resize((comp * 255).astype(np.uint8), (1000, 565)), [cv2.IMWRITE_JPEG_QUALITY, 85])
cv2.imwrite(PREV + "xray-zoom.jpg", (comp[150:750, 700:1300] * 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 85])

# --- the wireframe head, cropped inside its grey frame
hd = cv2.imread(SRC + "blueprint-head-supplied.webp", cv2.IMREAD_UNCHANGED)[:, :, :3]
hd = hd[16:-16, 16:-16]
cv2.imwrite(OUT + "blueprint-head.webp", cv2.resize(hd, (hd.shape[1] * 3 // 4, hd.shape[0] * 3 // 4), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 84])
print("ok", out.shape, hd.shape)
