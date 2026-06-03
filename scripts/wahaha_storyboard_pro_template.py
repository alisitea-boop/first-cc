# -*- coding: utf-8 -*-
"""娃哈哈AD钙奶 · 专业分镜模板（参考图风格）· 合成 PDF"""
from __future__ import annotations

import math
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

import sys
sys.path.insert(0, str(Path(__file__).parent))
from wahaha_storyboard_premium import SHOTS, Shot

OUT = Path(r"C:\Users\huoyuchen\Desktop\娃哈哈AD钙奶-专业分镜头")
FRAMES = OUT / "素描画面"
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"

PAGE_W, PAGE_H = 2480, 3508
FRAME_H = 2100
TABLE_TOP = FRAME_H + 20
INK = (30, 30, 35)
BORDER = (180, 180, 185)
HEADER_BG = (245, 245, 248)


def ft(size: int, bold: bool = False):
    try:
        return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)
    except OSError:
        return ImageFont.load_default()


def wrap(text: str, width: int, f) -> list[str]:
    c = max(8, width // (max(getattr(f, "size", 16), 10) // 2 + 2))
    lines: list[str] = []
    for p in text.replace("\n", " ").split("。"):
        p = p.strip()
        if not p:
            continue
        lines.extend(textwrap.wrap(p + "。", width=c) or [""])
    return lines[:6]


def simplify_content(shot: Shot) -> str:
    return (
        f"{shot.location}，{shot.visual.replace('【', '').replace('】', '')[:120]}"
    )


def simplify_dialogue(shot: Shot) -> str:
    if "画外音" in shot.audio or shot.no == 7:
        for line in shot.audio.split("\n"):
            if "「" in line:
                return line.strip()
        return "（画外音，后期配音）"
    for line in shot.audio.split("\n"):
        if "：" in line and "「" in line:
            return line.strip()
    if "无" in shot.actor_action[:5] and shot.no in (2, 8, 11):
        return "（无）"
    return "（无对白）" if "无台词" in shot.audio or shot.no in (1, 2, 6, 8, 10, 11) else shot.audio.split("\n")[0][:60]


def simplify_action(shot: Shot) -> str:
    m = shot.movement.replace(" Lock-off", "").replace(" Dolly In*", "")
    if "——" in m:
        return "后期制作"
    act = shot.actor_action.split("\n")[0][:40]
    return f"{m}；{act}"


def simplify_note(shot: Shot) -> str:
    return f"{shot.lighting.split(chr(10))[0][:50]}。{shot.note.split(chr(10))[0][:50]}。"


def draw_camera_diagram(d: ImageDraw.ImageDraw, box: tuple[int, int, int, int], shot: Shot) -> None:
    x0, y0, x1, y1 = box
    d.rectangle(box, outline=BORDER, width=2)
    d.text((x0 + 10, y0 + 8), "镜头示意", fill=INK, font=ft(20, True))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + 20
    iw, ih = x1 - x0 - 40, y1 - y0 - 60

    def desk(x, y, w, h):
        d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
        d.line([(x + w // 2 - 10, y + h), (x + w // 2 - 10, y + h + 20)], fill=INK, width=2)
        d.line([(x + w // 2 + 10, y + h), (x + w // 2 + 10, y + h + 20)], fill=INK, width=2)

    def person(x, y, label: str):
        d.ellipse([x - 8, y - 25, x + 8, y - 9], outline=INK, width=2)
        d.line([(x, y - 9), (x, y + 15)], fill=INK, width=2)
        d.line([(x, y), (x - 12, y + 12)], fill=INK, width=2)
        d.line([(x, y), (x + 12, y + 12)], fill=INK, width=2)
        d.text((x - 12, y + 18), label, fill=INK, font=ft(14))

    def cam(x, y):
        d.rectangle([x - 10, y - 7, x + 10, y + 7], outline=(200, 60, 50), width=2)
        d.text((x - 8, y + 12), "相机", fill=(200, 60, 50), font=ft(12))

    def arrow(a, b):
        d.line([a, b], fill=(200, 60, 50), width=2)
        ang = math.atan2(b[1] - a[1], b[0] - a[0])
        d.polygon([b, (int(b[0] - 8 * math.cos(ang + 2.5)), int(b[1] - 8 * math.sin(ang + 2.5)))], fill=(200, 60, 50))

    n = shot.no
    bx, by = x0 + 20, y0 + 50
    if n in (1, 6):
        desk(bx + 40, cy - 10, 100, 30)
        person(bx + 90, cy - 5, "小夏")
        d.ellipse([bx + 20, cy - 30, bx + 35, cy - 15], fill=(255, 220, 150))
        d.text((bx + 5, cy - 45), "台灯", fill=INK, font=ft(12))
        cam(bx + 10, cy + 40)
        arrow((bx + 18, cy + 35), (bx + 75, cy - 5))
    elif n == 2:
        d.rectangle([bx + 30, cy - 30, bx + 130, cy + 20], outline=INK, width=2)
        d.text((bx + 50, cy - 10), "屏幕", fill=INK, font=ft(14))
        cam(bx + 80, cy - 70)
        arrow((bx + 80, cy - 60), (bx + 80, cy - 35))
    elif n == 3:
        d.rectangle([bx + 10, cy - 40, bx + 25, cy + 30], fill=(200, 200, 200), outline=INK)
        person(bx + 50, cy, "小宇")
        person(bx + 130, cy + 10, "小夏")
        cam(bx + 70, cy + 50)
        arrow((bx + 75, cy + 45), (bx + 90, cy + 5))
    elif n == 4:
        d.ellipse([cx - 20, cy - 10, cx + 20, cy + 20], outline=INK, width=2)
        d.text((cx - 15, cy), "瓶", fill=INK, font=ft(14))
        cam(cx + 60, cy)
        arrow((cx + 52, cy), (cx + 22, cy + 5))
    elif n == 5:
        desk(bx + 30, cy - 20, 120, 25)
        d.rectangle([bx + 50, cy, bx + 110, cy + 35], outline=INK, width=2)
        d.text((bx + 60, cy + 10), "抽屉", fill=INK, font=ft(12))
        cam(cx, y0 + 55)
        arrow((cx, y0 + 65), (cx, cy - 5))
    elif n in (9, 10):
        desk(bx + 20, cy, 80, 25)
        desk(bx + 120, cy, 80, 25)
        person(bx + 60, cy - 5, "小夏")
        person(bx + 160, cy - 5, "小宇")
        if n == 10:
            d.rectangle([bx + 5, cy - 50, bx + 20, cy + 40], outline=INK, width=2)
            cam(bx + 12, cy + 55)
        else:
            cam(cx, cy + 55)
            arrow((cx, cy + 48), (cx, cy + 10))
    elif n == 11:
        desk(bx + 30, cy - 10, 140, 30)
        for i in range(4):
            d.rectangle([bx + 45 + i * 25, cy - 5, bx + 58 + i * 25, cy + 15], fill=(180, 230, 190), outline=INK)
        cam(bx + 60, cy - 55)
    elif n in (7, 12):
        d.text((bx + 20, cy), "后期制作\n无需实拍机位", fill=INK, font=ft(16))
    elif n == 8:
        d.line([(bx + 20, cy + 30), (bx + 180, cy + 30)], fill=INK, width=2)
        for i in range(3):
            d.line([(bx + 40 + i * 40, cy - 30), (bx + 20 + i * 40, cy + 25)], fill=INK, width=2)
        cam(cx, cy + 50)


def load_frame(shot_no: int, target_w: int, target_h: int) -> Image.Image:
    for ext in (".png", ".jpg", ".webp"):
        p = FRAMES / f"镜{shot_no:02d}{ext}"
        if p.exists():
            img = Image.open(p).convert("RGB")
            return ImageOps.fit(img, (target_w, target_h), method=Image.Resampling.LANCZOS)
    # placeholder pencil tone
    ph = Image.new("RGB", (target_w, target_h), (252, 250, 245))
    d = ImageDraw.Draw(ph)
    d.rectangle([20, 20, target_w - 20, target_h - 20], outline=(200, 195, 185), width=3)
    d.text((target_w // 2 - 200, target_h // 2 - 20), f"镜{shot_no:02d} 画面待生成", fill=(150, 145, 140), font=ft(36))
    return ph


def render_page(shot: Shot) -> Image.Image:
    page = Image.new("RGB", (PAGE_W, PAGE_H), (255, 255, 255))
    d = ImageDraw.Draw(page)

    margin = 60
    fw, fh = PAGE_W - margin * 2, FRAME_H - 80
    fx, fy = margin, 70

    frame_img = load_frame(shot.no, fw, fh)
    page.paste(frame_img, (fx, fy))
    d.rectangle([fx - 2, fy - 2, fx + fw + 2, fy + fh + 2], outline=(120, 120, 125), width=3)

    d.text((fx + 15, fy + 15), f"镜{shot.no}", fill=INK, font=ft(42, True))

    # table
    ty = TABLE_TOP
    th = PAGE_H - ty - 40
    d.rectangle([margin, ty, PAGE_W - margin, ty + th], outline=BORDER, width=2)

    rows = [
        ("景别", shot.shot_size.split()[0] if " " in shot.shot_size else shot.shot_size),
        ("摄法", shot.angle),
        ("内容", simplify_content(shot)),
        ("对白", simplify_dialogue(shot)),
        ("动作 / 镜头运动", simplify_action(shot)),
        ("备注", simplify_note(shot)),
    ]
    label_w = 220
    diagram_w = 520
    content_w = PAGE_W - margin * 2 - label_w - diagram_w - 4
    row_h = th // len(rows)

    for i, (label, value) in enumerate(rows):
        ry = ty + i * row_h
        d.line([margin, ry, PAGE_W - margin - diagram_w, ry], fill=BORDER, width=1)
        d.line([margin + label_w, ty, margin + label_w, ty + th - row_h + row_h * len(rows)], fill=BORDER, width=1)
        d.rectangle([margin, ry, margin + label_w, ry + row_h], fill=HEADER_BG)
        d.text((margin + 15, ry + row_h // 2 - 14), label, fill=INK, font=ft(22, True))
        lines = wrap(value, content_w - 30, ft(20))
        for j, ln in enumerate(lines[:3]):
            d.text((margin + label_w + 15, ry + 12 + j * 26), ln, fill=INK, font=ft(20))

    # diagram spans bottom rows
    dg_x = PAGE_W - margin - diagram_w
    dg_y = ty + row_h * 2
    dg_h = th - row_h * 2
    d.line([dg_x, ty + row_h * 2, dg_x, ty + th], fill=BORDER, width=1)
    draw_camera_diagram(d, (dg_x + 10, dg_y + 5, PAGE_W - margin - 10, ty + th - 10), shot)

    return page


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    FRAMES.mkdir(exist_ok=True)
    pages = []
    for shot in SHOTS:
        pg = render_page(shot)
        pg.save(OUT / f"镜{shot.no:02d}.png", dpi=(300, 300))
        pages.append(pg)
        print(f"composed 镜{shot.no:02d}")

    pdf = OUT / "娃哈哈AD钙奶-专业分镜头.pdf"
    pages[0].save(pdf, "PDF", resolution=300.0, save_all=True, append_images=pages[1:])
    print("saved", pdf)


if __name__ == "__main__":
    main()
