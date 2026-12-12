#!/usr/bin/env python3
"""Create a single, timestamp-matched ORIG-left/MUSE-right comparison sheet."""
import argparse
import json
import math
import os
import subprocess
import sys

try:
    import cv2
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:
    raise SystemExit(f"Missing dependency: {exc}. Install/use Python with opencv-python and Pillow.")


def duration(path):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", path],
        check=True, capture_output=True, text=True,
    )
    return float(json.loads(result.stdout)["format"]["duration"])


def font_for(size):
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/Library/Fonts/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def frame_at(cap, seconds):
    cap.set(cv2.CAP_PROP_POS_MSEC, seconds * 1000.0)
    ok, bgr = cap.read()
    if not ok:
        return None
    return Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))


def fit_frame(image, width, height):
    # Preserve each video's aspect ratio and letterbox when source/output ratios differ.
    scale = min(width / image.width, height / image.height)
    resized = image.resize((max(1, round(image.width * scale)), max(1, round(image.height * scale))), Image.Resampling.LANCZOS)
    tile = Image.new("RGB", (width, height), (0, 0, 0))
    tile.paste(resized, ((width - resized.width) // 2, (height - resized.height) // 2))
    return tile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original")
    parser.add_argument("muse")
    parser.add_argument("--output", "-o", required=True)
    parser.add_argument("--interval", type=float, default=0.5, help="Sample interval in seconds (default: 0.5)")
    parser.add_argument("--per-row", type=int, default=5, help="Timestamp pairs per row (default: 5)")
    parser.add_argument("--width", type=int, default=220, help="Width of each portrait frame (default: 220)")
    args = parser.parse_args()
    if args.interval <= 0 or args.per_row <= 0 or args.width <= 0:
        parser.error("interval, per-row, and width must be positive")
    if not os.path.isfile(args.original) or not os.path.isfile(args.muse):
        parser.error("both input videos must exist")

    common_duration = min(duration(args.original), duration(args.muse))
    times = [round(i * args.interval, 6) for i in range(math.ceil(common_duration / args.interval)) if i * args.interval < common_duration]
    if not times:
        parser.error("no common timestamps to compare")
    caps = [cv2.VideoCapture(args.original), cv2.VideoCapture(args.muse)]
    if not all(cap.isOpened() for cap in caps):
        parser.error("could not open both videos with OpenCV")

    orig_w = int(caps[0].get(cv2.CAP_PROP_FRAME_WIDTH))
    orig_h = int(caps[0].get(cv2.CAP_PROP_FRAME_HEIGHT))
    tile_h = max(1, round(args.width * orig_h / orig_w))
    header_h, row_gap, outer, gutter, pair_gap = 30, 12, 12, 3, 10
    rows = math.ceil(len(times) / args.per_row)
    canvas_w = outer * 2 + args.per_row * (args.width * 2 + gutter) + (args.per_row - 1) * pair_gap
    canvas_h = outer * 2 + rows * (header_h + tile_h + row_gap)
    canvas = Image.new("RGB", (canvas_w, canvas_h), (12, 12, 12))
    draw = ImageDraw.Draw(canvas)
    font = font_for(16)

    for idx, timestamp in enumerate(times):
        row, pair = divmod(idx, args.per_row)
        x = outer + pair * (2 * args.width + gutter + pair_gap)
        y = outer + row * (header_h + tile_h + row_gap)
        for side, cap, label, color in (
            (0, caps[0], f"ORIG t={timestamp:.1f}s", (255, 238, 40)),
            (1, caps[1], f"MUSE t={timestamp:.1f}s", (55, 235, 245)),
        ):
            image = frame_at(cap, timestamp)
            if image is None:
                continue
            image = fit_frame(image, args.width, tile_h)
            xx = x + side * (args.width + gutter)
            canvas.paste(image, (xx, y + header_h))
            bbox = draw.textbbox((0, 0), label, font=font)
            text_w = bbox[2] - bbox[0]
            draw.text((xx + (args.width - text_w) // 2, y + 4), label, font=font, fill=color)
        draw.rectangle((x + args.width, y + header_h, x + args.width + gutter - 1, y + header_h + tile_h), fill=(235, 40, 40))

    for cap in caps:
        cap.release()
    out_dir = os.path.dirname(os.path.abspath(args.output))
    os.makedirs(out_dir, exist_ok=True)
    canvas.save(args.output, quality=94, subsampling=0)
    print(f"Saved {args.output} ({canvas_w}x{canvas_h}; {len(times)} timestamp pairs; {args.per_row} pairs/row)")


if __name__ == "__main__":
    main()
