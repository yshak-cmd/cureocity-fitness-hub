# Near-you map, 3D animation (10 s, landscape)

The Home page's near-you map (`site/tools/nearby.py`) as a real 3D scene in three.js, rendered frame by frame to video.
Made 8 Dec 2026 at the user's ask: a 10-second landscape animation where the buildings are placed and the camera turns.

- `export.py` writes `town.json` from `nearby.py` (same seed and plan, every lot).
- `index.html` is the scene. `renderAt(t)` draws the frame at t seconds:
  - the hub drops in first, the rose glow fills in and two rings run out;
  - the town drops in outward from the hub;
  - pins appear from 3.7 s;
  - the camera turns about 100° (from top-down to the site's angle, 17.5°) and keeps turning to the end.
- `render.py OUT.mp4` renders 600 frames at 3840×2160 and encodes 1920×1080, 60 fps, H.264.
- `stills.py 0.5,2,9.9` renders test stills into `sheet.jpg`.

To run: `npm install three@0.170.0` in this folder, then `python3 -m http.server 8781 --bind 127.0.0.1` here, then `python3 render.py out.mp4`. You need Playwright with Chrome and ffmpeg.

Output: `../exports/near-you-3d-map-10s-landscape.mp4`.
