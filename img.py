#!/usr/bin/env python3
"""Export self-hosted AVIF/WebP derivatives from orig photographs."""
from pathlib import Path
from PIL import Image

ORIG = Path("/workspace/oil-demo/orig")
OUT = Path("/workspace/oil-demo/repo/img")
OUT.mkdir(exist_ok=True)

# name, source, (left, top, right, bottom) as fractions, or None for full,
# plus list of (suffix, width, aspect_w, aspect_h)
JOBS = [
    # Home / products hero: ship channel tank farm
    ("channel", "channel-2279.jpg", (0.08, 0.18, 0.98, 0.92), [
        ("1920", 1920, 2, 1),
        ("1280", 1280, 2, 1),
        ("800", 800, 2, 1),
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
    # Products / manufacturing
    ("tanks", "houston-tanks.jpg", (0.18, 0.32, 0.98, 0.98), [
        ("1920", 1920, 2, 1),
        ("1280", 1280, 2, 1),
        ("800", 800, 2, 1),
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
    # Permian sunset pumpjack
    ("midland", "midland.jpg", (0.0, 0.08, 1.0, 0.92), [
        ("1920", 1920, 2, 1),
        ("1280", 1280, 2, 1),
        ("800", 800, 2, 1),
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
    # Cotton-field pumpjacks
    ("andrews", "andrews.jpg", (0.0, 0.18, 1.0, 0.95), [
        ("1920", 1920, 2, 1),
        ("1280", 1280, 2, 1),
        ("800", 800, 2, 1),
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
    # Cinematic offshore
    ("holly", "platform-holly.jpg", (0.08, 0.08, 0.92, 0.92), [
        ("1920", 1920, 2, 1),
        ("1280", 1280, 2, 1),
        ("800", 800, 2, 1),
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
    # Documentary offshore
    ("offshore", "offshore-bsee.jpg", (0.05, 0.12, 0.95, 0.88), [
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
    # Tanker at sunset, tighter on the ship
    ("tanker", "tanker-sunset.jpg", (0.28, 0.28, 1.0, 0.92), [
        ("1920", 1920, 2, 1),
        ("1280", 1280, 2, 1),
        ("800", 800, 2, 1),
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
    # Houston dusk skyline
    ("dusk", "houston-dusk.jpg", (0.0, 0.02, 1.0, 0.72), [
        ("1920", 1920, 2, 1),
        ("1280", 1280, 2, 1),
        ("800", 800, 2, 1),
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
    # Houston twilight skyline
    ("twilight", "houston-twilight.jpg", (0.0, 0.0, 1.0, 0.70), [
        ("1920", 1920, 2, 1),
        ("1280", 1280, 2, 1),
        ("800", 800, 2, 1),
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
    # Pronghorn, sustainability
    ("pronghorn", "pronghorn.jpg", (0.0, 0.18, 1.0, 1.0), [
        ("1920", 1920, 2, 1),
        ("1280", 1280, 2, 1),
        ("800", 800, 2, 1),
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
    # Clean pumpjack, no operator mark
    ("jack", "rural-portrait.jpg", (0.0, 0.05, 1.0, 0.85), [
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
    # Gray County jack (Lufkin is a manufacturer mark)
    ("gray", "gray-county.jpg", (0.0, 0.08, 1.0, 0.92), [
        ("960", 960, 3, 2),
        ("640", 640, 3, 2),
    ]),
]


def crop_box(im, frac, aw, ah):
    w, h = im.size
    if frac:
        l, t, r, b = frac
        box = (int(l * w), int(t * h), int(r * w), int(b * h))
        im = im.crop(box)
        w, h = im.size
    target = aw / ah
    cur = w / h
    if cur > target:
        nw = int(h * target)
        x = (w - nw) // 2
        im = im.crop((x, 0, x + nw, h))
    elif cur < target:
        nh = int(w / target)
        y = (h - nh) // 2
        im = im.crop((0, y, w, y + nh))
    return im


def main():
    # wipe previous site images so leftovers do not ship
    for p in OUT.glob("*"):
        if p.is_file() and p.suffix in {".avif", ".webp", ".png", ".jpg", ".jpeg"}:
            p.unlink()
    for name, src, frac, sizes in JOBS:
        path = ORIG / src
        im = Image.open(path).convert("RGB")
        for suffix, width, aw, ah in sizes:
            frame = crop_box(im, frac, aw, ah)
            if frame.width > width:
                nh = int(frame.height * (width / frame.width))
                frame = frame.resize((width, nh), Image.Resampling.LANCZOS)
            stem = f"{name}-{suffix}"
            av = OUT / f"{stem}.avif"
            wp = OUT / f"{stem}.webp"
            q_av, q_wp = (50, 74) if width >= 1280 else (48, 72)
            frame.save(av, "AVIF", quality=q_av)
            frame.save(wp, "WEBP", quality=q_wp, method=6)
            print(f"{stem:22} {frame.size[0]}x{frame.size[1]}  avif={av.stat().st_size:7d}  webp={wp.stat().st_size:7d}")
    print("done")


if __name__ == "__main__":
    main()
