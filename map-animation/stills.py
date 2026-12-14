import sys, time
from playwright.sync_api import sync_playwright
from PIL import Image
ts = [float(x) for x in sys.argv[1].split(",")]
scale = float(sys.argv[2]) if len(sys.argv) > 2 else 1
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--use-angle=metal", "--enable-gpu", "--ignore-gpu-blocklist"])
    pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.goto("http://127.0.0.1:8781/index.html")
    pg.wait_for_function("window.ready === true", timeout=120000)
    print(pg.evaluate("info()"), errs[:3])
    ims = []
    for t in ts:
        t0 = time.time(); pg.evaluate(f"renderAt({t})"); pg.screenshot(path=f"st_{t}.png"); print(t, round(time.time() - t0, 2), "s")
        ims.append(Image.open(f"st_{t}.png").convert("RGB"))
    w = int(1920 * scale / 2); h = int(1080 * scale / 2)
    cols = 2; rows = (len(ims) + 1) // 2
    o = Image.new("RGB", (cols * w + 10, rows * h + 10 * (rows - 1)), (200, 200, 200))
    for i, im in enumerate(ims):
        o.paste(im.resize((w, h)), ((i % cols) * (w + 10), (i // cols) * (h + 10)))
    o.save("sheet.jpg", quality=85)
    b.close()
