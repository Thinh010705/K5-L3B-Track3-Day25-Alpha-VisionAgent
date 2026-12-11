"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = (float(v) for v in box)
    return [
        int(round(x1 * img_w / 1000.0)),
        int(round(y1 * img_h / 1000.0)),
        int(round(x2 * img_w / 1000.0)),
        int(round(y2 * img_h / 1000.0)),
    ]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as raw:
        im = ImageOps.exif_transpose(raw).convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    line_w = max(3, min(w, h) // 150)
    font = ImageFont.load_default()

    def _draw_labeled_box(box, color, label: str, y_offset: int = 0):
        if not box:
            return
        x1, y1, x2, y2 = norm1000_to_pixels(box, w, h)
        draw.rectangle([x1, y1, x2, y2], outline=color, width=line_w)
        tx = max(0, min(w - 50, x1))
        ty = max(0, y1 - 16 - y_offset) if y1 >= 18 + y_offset else min(h - 16, y1 + line_w + 2 + y_offset)
        tb = draw.textbbox((tx, ty), label, font=font)
        draw.rectangle([tb[0] - 2, tb[1] - 2, tb[2] + 2, tb[3] + 2], fill=color)
        draw.text((tx, ty), label, fill=(255, 255, 255), font=font)

    _draw_labeled_box(gold_box, GOLD_COLOR, "GOLD", y_offset=0)
    _draw_labeled_box(pred_box, PRED_COLOR, "PRED", y_offset=18)

    if caption:
        tb = draw.textbbox((6, 6), caption, font=font)
        draw.rectangle([tb[0] - 4, tb[1] - 4, tb[2] + 4, tb[3] + 4], fill=(0, 0, 0))
        draw.text((6, 6), caption, fill=(255, 255, 255), font=font)

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, format="PNG")
    return out
