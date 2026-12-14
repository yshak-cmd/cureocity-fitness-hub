"""Renders the near-you 3D map animation (index.html, served on :8781) frame by frame and encodes it: 10 s, 60 fps, drawn at
3840x2160 and scaled to 1920x1080."""
import subprocess, sys, time
from playwright.sync_api import sync_playwright
OUT = sys.argv[1]; FPS = 60; DUR = 10.0; N = int(FPS * DUR)
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "png", "-i", "-",
                       "-vf", "scale=1920:1080:flags=lanczos", "-c:v", "libx264", "-preset", "slow", "-crf", "15", "-pix_fmt", "yuv420p",
                       "-profile:v", "high", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--use-angle=metal", "--enable-gpu", "--ignore-gpu-blocklist"])
    pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=2)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto("http://127.0.0.1:8781/index.html"); pg.wait_for_function("window.ready === true", timeout=120000)
    t0 = time.time()
    for i in range(N):
        pg.evaluate(f"renderAt({i / FPS})")
        png = pg.screenshot(type="png")
        ff.stdin.write(png)
        if i in (0, 150, 300, 599): pg.screenshot(path=f"fr_{i}.png")
    print("frames", N, "in", round(time.time() - t0), "s", "errors", errs[:3])
    b.close()
ff.stdin.close(); ff.wait(); print("ffmpeg exit", ff.returncode)
