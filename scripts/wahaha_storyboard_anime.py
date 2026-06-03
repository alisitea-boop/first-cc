# -*- coding: utf-8 -*-
"""娃哈哈AD钙奶 · 动画风格分镜头 · 小白易懂版 → PDF + PNG"""
from __future__ import annotations

import math
import textwrap
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from wahaha_storyboard_premium import SHOTS, Shot

OUT = Path(r"C:\Users\huoyuchen\Desktop\娃哈哈AD钙奶-分镜头-动画风格")
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"

# 动画配色
BG_PAGE = (255, 252, 248)
WALL = (255, 240, 225)
FLOOR = (210, 185, 160)
DESK = (180, 130, 80)
DESK_TOP = (200, 150, 95)
SKIN = (255, 218, 185)
HAIR = (60, 45, 35)
HOODIE_XIA = (220, 225, 235)
HOODIE_YU = (50, 65, 110)
BRAND = (45, 160, 90)
BRAND_D = (30, 120, 70)
BRAND_L = (180, 235, 200)
LAMP = (255, 200, 100)
LAMP_GLOW = (255, 235, 180)
WIN_NIGHT = (80, 120, 180)
MONITOR = (40, 45, 55)
SCREEN = (100, 160, 220)
INK = (35, 40, 50)
INK_M = (100, 105, 115)
ACCENT = (255, 120, 80)
ACCENT2 = (80, 150, 255)
LABEL_BG = (255, 255, 255)


@dataclass
class EasyShot:
    no: int
    one_line: str
    how: list[str]
    action: list[str]
    say: str
    props: str
    camera_hint: str


EASY: dict[int, EasyShot] = {
    1: EasyShot(1, "拍小夏在宿舍熬夜写论文，揉眼睛、打哈欠",
                ["手机架在三脚架上，和小夏桌子一样高", "只开台灯，不要开宿舍顶灯", "让小夏自然坐好再按录制"],
                ["① 看电脑  ② 揉眼睛  ③ 打哈欠"], "无台词，轻轻叹口气", "台灯、电脑、书桌", "机位在小夏左前方，拍侧脸"),
    2: EasyShot(2, "拍电脑屏幕上的论文截止日期",
                ["手机从正上方俯拍屏幕", "提前打开论文页面", "屏幕亮度调中等"],
                ["屏幕显示「今晚23:59截止」"], "键盘敲击声", "电脑", "手机举在屏幕正上方"),
    3: EasyShot(3, "拍室友小宇进门，递一排AD钙奶",
                ["小宇从门进，举着奶", "小夏在桌前回头接", "产品标签朝镜头"],
                ["① 推门  ② 举奶  ③ 递给小夏"], "小宇：「给你补补钙，别熬傻了。」", "AD钙奶1排、门", "机位在两人中间"),
    4: EasyShot(4, "拍小夏插吸管、喝一口AD钙奶",
                ["特写手和瓶子", "侧面对着台灯", "拍前擦净瓶身"],
                ["① 插吸管  ② 喝一口  ③ 表情放松"], "吸饮声", "AD钙奶+吸管", "手机靠近手，拍侧面"),
    5: EasyShot(5, "拍拉开抽屉，里面有童年照片和旧物件",
                ["手机俯拍抽屉", "提前摆好照片、笔筒", "慢慢拉开抽屉"],
                ["① 手拉开抽屉  ② 露出童年照"], "抽屉滑动声", "童年照、笔筒、跳绳", "手机在抽屉正上方"),
    6: EasyShot(6, "拍小夏看着照片，轻轻笑了",
                ["拍小夏脸部近景", "台灯从侧面照亮脸", "表情自然，微微笑"],
                ["看着照片/抽屉，嘴角上扬"], "无台词", "童年照片", "手机正对小夏的脸"),
    7: EasyShot(7, "后期加字幕和画外音（不用实拍）",
                ["剪映加黑底白字", "自己录旁白", "BGM轻轻进入"],
                ["字幕显示"], "「原来想家的时候，还是这个味道。」", "无", "后期制作"),
    8: EasyShot(8, "拍楼下树影或长椅空镜（可选）",
                ["傍晚去楼下", "拍10秒风景", "不要拍到人"],
                ["无人物，静止画面"], "风声", "无", "手机固定三脚架"),
    9: EasyShot(9, "拍两人碰一下AD钙奶瓶",
                ["两人坐在各自书桌前", "小夏推一瓶给小宇", "轻轻碰瓶像碰杯"],
                ["① 推瓶  ② 碰瓶  ③ 继续学习"], "瓶碰瓶轻响", "AD钙奶2小瓶", "机位在两人正前方"),
    10: EasyShot(10, "从门口拍两人各自学习的背影",
                ["站在门口往里拍", "两盏台灯都亮着", "不要挡住过道"],
                ["两人安静敲键盘"], "键盘声+轻音乐", "两盏台灯", "手机架在门口"),
    11: EasyShot(11, "拍桌面上一排AD钙奶产品",
                ["俯拍桌面", "四瓶标签朝同一方向", "旁边放书和台灯"],
                ["静物，不要动"], "音乐渐强", "AD钙奶1排", "手机斜上方俯拍"),
    12: EasyShot(12, "片尾：绿底+产品+广告语（后期）",
                ["拍产品正面照", "剪映加绿色背景", "加广告语字幕"],
                ["产品居中"], "口播：「还是熟悉的味儿…」", "AD钙奶1瓶", "桌面拍产品"),
}


def ft(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)
    except OSError:
        return ImageFont.load_default()


def wrap(text: str, w: int, f: ImageFont.FreeTypeFont) -> list[str]:
    c = max(6, w // (max(f.size, 10) // 2 + 2))
    out: list[str] = []
    for p in text.split("\n"):
        out.extend(textwrap.wrap(p, width=c) or [""])
    return out


def grad_rect(d: ImageDraw.ImageDraw, box: tuple[int, int, int, int], top, bot) -> None:
    x0, y0, x1, y1 = box
    h = max(y1 - y0, 1)
    for i in range(h):
        t = i / h
        c = tuple(int(top[j] * (1 - t) + bot[j] * t) for j in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def label(d: ImageDraw.ImageDraw, x: int, y: int, text: str, col=(255, 255, 255), bg=BRAND) -> None:
    f = ft(16, True)
    tw = d.textlength(text, font=f)
    pad = 8
    d.rounded_rectangle([x, y, x + tw + pad * 2, y + 28], radius=12, fill=bg)
    d.text((x + pad, y + 4), text, fill=col, font=f)


def bubble(d: ImageDraw.ImageDraw, x: int, y: int, text: str, tail: str = "left") -> None:
    f = ft(18, True)
    lines = wrap(text, 200, f)
    lh = 24
    h = len(lines) * lh + 16
    w = max(d.textlength(ln, font=f) for ln in lines) + 24
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=(255, 255, 255), outline=INK, width=2)
    for i, ln in enumerate(lines):
        d.text((x + 12, y + 8 + i * lh), ln, fill=INK, font=f)
    if tail == "left":
        d.polygon([(x - 5, y + h - 20), (x + 10, y + h - 10), (x + 10, y + h - 30)], fill=(255, 255, 255), outline=INK)


def step_badge(d: ImageDraw.ImageDraw, x: int, y: int, n: int, text: str) -> None:
    d.ellipse([x, y, x + 36, y + 36], fill=ACCENT)
    d.text((x + 10, y + 6), str(n), fill=(255, 255, 255), font=ft(18, True))
    d.text((x + 44, y + 8), text, fill=INK, font=ft(18))


def draw_bottle(d: ImageDraw.ImageDraw, cx: int, cy: int, h: int = 60) -> None:
    w = int(h * 0.36)
    d.polygon([(cx - w, cy - h // 2 + 10), (cx + w, cy - h // 2 + 10),
               (cx + w - 5, cy + h // 2), (cx - w + 5, cy + h // 2)],
              fill=(240, 255, 245), outline=BRAND_D, width=2)
    d.rounded_rectangle([cx - w // 3, cy - h // 2 - 5, cx + w // 3, cy - h // 2 + 12], radius=3, fill=BRAND)
    d.rounded_rectangle([cx - w + 4, cy - 2, cx + w - 4, cy + 18], radius=2, fill=BRAND_L, outline=BRAND)
    d.text((cx - w + 8, cy + 2), "AD", fill=BRAND_D, font=ft(max(10, h // 7), True))
    d.line([(cx, cy - h // 2 - 5), (cx, cy - h // 2 - 22)], fill=BRAND_D, width=3)
    d.ellipse([cx - 7, cy - h // 2 - 30, cx + 7, cy - h // 2 - 16], fill=BRAND)


def draw_anime_char(
    d: ImageDraw.ImageDraw, cx: int, cy: int, sc: float, who: str = "xia",
    expr: str = "neutral", act: str = "sit",
) -> None:
    s = sc
    hoodie = HOODIE_XIA if who == "xia" else HOODIE_YU
    # body
    if act == "sit":
        d.rounded_rectangle([cx - 22 * s, cy - 5 * s, cx + 22 * s, cy + 35 * s], radius=8, fill=hoodie, outline=(hoodie[0] - 20, hoodie[1] - 20, hoodie[2] - 20))
        d.rounded_rectangle([cx - 28 * s, cy + 30 * s, cx - 8 * s, cy + 55 * s], radius=5, fill=(80, 70, 90))
        d.rounded_rectangle([cx + 8 * s, cy + 30 * s, cx + 28 * s, cy + 55 * s], radius=5, fill=(80, 70, 90))
    else:
        d.rounded_rectangle([cx - 20 * s, cy, cx + 20 * s, cy + 50 * s], radius=8, fill=hoodie)
        d.rounded_rectangle([cx - 14 * s, cy + 45 * s, cx - 4 * s, cy + 80 * s], radius=4, fill=(80, 70, 90))
        d.rounded_rectangle([cx + 4 * s, cy + 45 * s, cx + 14 * s, cy + 80 * s], radius=4, fill=(80, 70, 90))
    # head
    d.ellipse([cx - 22 * s, cy - 55 * s, cx + 22 * s, cy - 15 * s], fill=SKIN, outline=(200, 170, 140), width=2)
    d.pieslice([cx - 24 * s, cy - 58 * s, cx + 24 * s, cy - 20 * s], 180, 360, fill=HAIR)
    # eyes
    ey = cy - 38 * s
    if expr == "tired":
        d.arc([cx - 14 * s, ey - 4, cx - 4 * s, ey + 6], 0, 180, fill=INK, width=2)
        d.arc([cx + 4 * s, ey - 4, cx + 14 * s, ey + 6], 0, 180, fill=INK, width=2)
        d.line([(cx - 5 * s, cy - 28 * s), (cx + 5 * s, cy - 26 * s)], fill=(200, 120, 120), width=2)
    elif expr == "happy":
        d.arc([cx - 14 * s, ey - 2, cx - 4 * s, ey + 8], 180, 360, fill=INK, width=2)
        d.arc([cx + 4 * s, ey - 2, cx + 14 * s, ey + 8], 180, 360, fill=INK, width=2)
        d.arc([cx - 8 * s, cy - 22 * s, cx + 8 * s, cy - 12 * s], 0, 180, fill=(220, 100, 100), width=2)
    elif expr == "relaxed":
        d.ellipse([cx - 12 * s, ey - 2, cx - 5 * s, ey + 5], fill=(255, 255, 255), outline=INK)
        d.ellipse([cx - 10 * s, ey, cx - 7 * s, ey + 3], fill=INK)
        d.ellipse([cx + 5 * s, ey - 2, cx + 12 * s, ey + 5], fill=(255, 255, 255), outline=INK)
        d.ellipse([cx + 7 * s, ey, cx + 10 * s, ey + 3], fill=INK)
        d.arc([cx - 6 * s, cy - 24 * s, cx + 6 * s, cy - 18 * s], 0, 180, fill=(220, 100, 100), width=2)
    else:
        d.ellipse([cx - 12 * s, ey - 3, cx - 5 * s, ey + 6], fill=(255, 255, 255), outline=INK)
        d.ellipse([cx - 10 * s, ey + 1, cx - 7 * s, ey + 4], fill=INK)
        d.ellipse([cx + 5 * s, ey - 3, cx + 12 * s, ey + 6], fill=(255, 255, 255), outline=INK)
        d.ellipse([cx + 7 * s, ey + 1, cx + 10 * s, ey + 4], fill=INK)
    # arms
    if act == "rub":
        d.line([(cx + 18 * s, cy + 5 * s), (cx + 30 * s, cy - 20 * s)], fill=SKIN, width=int(6 * s))
        d.line([(cx - 18 * s, cy + 5 * s), (cx - 8 * s, cy - 18 * s)], fill=SKIN, width=int(8 * s))
    elif act == "drink":
        d.line([(cx + 15 * s, cy + 5 * s), (cx + 45 * s, cy - 15 * s)], fill=SKIN, width=int(6 * s))
    elif act == "pass":
        d.line([(cx + 18 * s, cy + 8 * s), (cx + 50 * s, cy - 5 * s)], fill=SKIN, width=int(6 * s))
        d.line([(cx - 18 * s, cy + 8 * s), (cx - 45 * s, cy - 5 * s)], fill=SKIN, width=int(6 * s))
    elif act == "yawn":
        d.line([(cx + 18 * s, cy - 5 * s), (cx + 28 * s, cy - 25 * s)], fill=SKIN, width=int(6 * s))
        d.ellipse([cx - 6 * s, cy - 22 * s, cx + 10 * s, cy - 10 * s], fill=(180, 80, 80))
    # name tag
    name = "小夏" if who == "xia" else "小宇"
    label(d, int(cx - 20 * s), int(cy + 38 * s), name, bg=ACCENT2 if who == "yu" else ACCENT)


def draw_lamp_anime(d: ImageDraw.ImageDraw, x: int, y: int, h: int = 70) -> None:
    d.ellipse([x - 55, y + h - 15, x + 55, y + h + 45], fill=LAMP_GLOW)
    d.ellipse([x - 55, y + h - 15, x + 55, y + h + 45], outline=LAMP, width=2)
    d.line([(x, y), (x, y + h)], fill=(120, 90, 60), width=4)
    d.polygon([(x - 30, y + h), (x + 30, y + h), (x + 22, y + h + 18), (x - 22, y + h + 18)], fill=LAMP, outline=(200, 150, 60))
    label(d, x - 20, y - 30, "台灯")


def draw_desk_anime(d: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y1: int) -> None:
    d.rounded_rectangle([x0, y0, x1, y1], radius=6, fill=DESK_TOP, outline=DESK, width=2)
    for lx in (x0 + 20, x1 - 20):
        d.rectangle([lx - 6, y1, lx + 6, y1 + 35], fill=DESK)


def draw_monitor_anime(d: ImageDraw.ImageDraw, x: int, y: int, w: int, h: int, lines: list[str] | None = None) -> None:
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=MONITOR, outline=(30, 30, 35), width=2)
    d.rounded_rectangle([x + 8, y + 8, x + w - 8, y + h - 8], radius=4, fill=SCREEN)
    if lines:
        for i, ln in enumerate(lines):
            col = (255, 80, 80) if "23:59" in ln else (255, 255, 255)
            d.text((x + 16, y + 16 + i * 22), ln, fill=col, font=ft(14, True if i == 0 else False))
    d.rectangle([x + w // 2 - 20, y + h, x + w // 2 + 20, y + h + 10], fill=(60, 60, 65))


def draw_bunk_anime(d: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y1: int) -> None:
    d.rounded_rectangle([x0, y0, x1, y1], radius=4, fill=(200, 200, 210), outline=(140, 140, 150), width=2)
    d.rounded_rectangle([x0 + 5, y0 + 25, x1 - 5, y1 - 5], radius=3, fill=(255, 180, 200))
    label(d, x0 + 5, y0 + 5, "上铺")


def draw_window_night(d: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y1: int) -> None:
    grad_rect(d, (x0, y0, x1, y1), (60, 90, 150), (30, 50, 100))
    d.rectangle([x0, y0, x1, y1], outline=(200, 200, 210), width=3)
    d.line([(x0 + (x1 - x0) // 2, y0), (x0 + (x1 - x0) // 2, y1)], fill=(200, 200, 210), width=2)
    d.ellipse([x1 - 35, y0 + 10, x1 - 10, y0 + 35], fill=(255, 250, 200))


def draw_phone_cam(d: ImageDraw.ImageDraw, x: int, y: int) -> None:
    d.rounded_rectangle([x - 18, y - 30, x + 18, y + 30], radius=4, fill=(50, 50, 55), outline=ACCENT2, width=2)
    d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(80, 80, 90))
    label(d, x - 28, y + 35, "📷手机机位", bg=ACCENT2)


def draw_dorm_bg(d: ImageDraw.ImageDraw, box: tuple[int, int, int, int]) -> None:
    x0, y0, x1, y1 = box
    grad_rect(d, (x0, y0, x1, y1), WALL, (245, 225, 210))
    d.rectangle([x0, y1 - 60, x1, y1], fill=FLOOR)


def render_anime_frame(shot: Shot, easy: EasyShot, box: tuple[int, int, int, int]) -> Image.Image:
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    frame = Image.new("RGB", (w, h), WALL)
    d = ImageDraw.Draw(frame)
    draw_dorm_bg(d, (0, 0, w, h))
    n = shot.no

    if n == 1:
        draw_window_night(d, w - 180, 20, w - 20, 120)
        draw_bunk_anime(d, w - 200, 100, w - 30, 220)
        draw_desk_anime(d, 60, h - 180, w - 120, h - 60)
        draw_lamp_anime(d, 100, h - 280)
        draw_monitor_anime(d, 140, h - 170, 110, 75)
        draw_anime_char(d, 280, h - 130, 1.6, "xia", "tired", "rub")
        draw_phone_cam(d, 50, h - 80)
        step_badge(d, 20, 20, 1, "看电脑")
        step_badge(d, 160, 20, 2, "揉眼")
        step_badge(d, 300, 20, 3, "打哈欠")
    elif n == 2:
        d.rectangle([0, 0, w, h], fill=(25, 28, 35))
        draw_monitor_anime(d, 40, 40, w - 80, h - 80, ["📝 课程论文 - 待提交", "⏰ 截止：今晚 23:59", "（空白段落...）"])
        d.rectangle([70, h - 100, 72, h - 96], fill=(255, 255, 255))
        label(d, 20, 20, "俯拍屏幕特写", bg=ACCENT)
    elif n == 3:
        d.rounded_rectangle([10, 60, 50, h - 40], fill=(160, 130, 100), outline=(100, 80, 60), width=3)
        label(d, 15, 30, "宿舍门")
        draw_anime_char(d, 180, h - 100, 1.4, "yu", "happy", "pass")
        for i in range(4):
            draw_bottle(d, 250 + i * 28, 180, 45)
        label(d, 230, 140, "AD钙奶", bg=BRAND)
        draw_desk_anime(d, w - 250, h - 160, w - 60, h - 60)
        draw_anime_char(d, w - 150, h - 110, 1.3, "xia", "neutral", "sit")
        bubble(d, 200, 80, "给你补补钙，别熬傻了！", "left")
        d.line([(280, 200), (w - 180, h - 140)], fill=ACCENT, width=3)
        label(d, 320, 250, "递给室友 →", bg=ACCENT)
    elif n == 4:
        grad_rect(d, (0, 0, w, h), (255, 245, 230), (255, 230, 210))
        draw_bottle(d, w // 2, h // 2 + 20, 110)
        d.line([(w // 2 - 60, h // 2 - 80), (w // 2 - 20, h // 2 - 50)], fill=SKIN, width=8)
        label(d, w // 2 + 30, h // 2 - 90, "插吸管")
        draw_lamp_anime(d, 60, 80, 50)
        label(d, 20, 20, "喝一口 → 表情放松", bg=BRAND)
        draw_anime_char(d, w - 100, h - 80, 0.8, "xia", "relaxed", "drink")
    elif n == 5:
        draw_desk_anime(d, 30, h // 3, w - 30, h - 30)
        dx0, dy0, dx1, dy1 = 80, h // 3 + 20, w - 80, h - 60
        d.rounded_rectangle([dx0, dy0, dx1, dy1], radius=4, fill=(220, 210, 195), outline=(160, 150, 130), width=2)
        d.rounded_rectangle([dx0 + 20, dy0 + 20, dx0 + 120, dy0 + 110], radius=4, fill=(255, 250, 240), outline=ACCENT2, width=2)
        d.text((dx0 + 30, dy0 + 50), "👶童年照", fill=INK, font=ft(16, True))
        d.ellipse([dx0 + 140, dy0 + 50, dx0 + 210, dy0 + 75], fill=(255, 200, 220), outline=ACCENT)
        d.text((dx0 + 150, dy0 + 80), "贴纸笔筒", fill=INK, font=ft(14))
        draw_bottle(d, dx1 - 60, dy0 + 40, 40)
        d.line([(w // 2, 30), (w // 2, dy0 + 5)], fill=ACCENT2, width=3)
        label(d, w // 2 - 60, 5, "↓ 俯拍拉开抽屉")
    elif n == 6:
        draw_lamp_anime(d, 50, 50, 60)
        draw_anime_char(d, w // 2, h // 2 + 60, 2.2, "xia", "happy", "sit")
        d.rounded_rectangle([w // 2 - 50, h // 2 + 30, w // 2 + 50, h // 2 + 90], radius=4, fill=(255, 250, 240), outline=ACCENT2, width=2)
        d.text((w // 2 - 35, h // 2 + 50), "童年照", fill=INK, font=ft(14))
        bubble(d, w // 2 - 80, h // 2 - 80, "想起妈妈了…")
    elif n == 7:
        grad_rect(d, (0, 0, w, h), (30, 32, 40), (15, 15, 20))
        f = ft(28, True)
        d.text((60, h // 2 - 50), "原来想家的时候，", fill=(255, 255, 255), font=f)
        d.text((60, h // 2 + 5), "还是这个味道。", fill=(255, 255, 255), font=f)
        label(d, 20, 20, "后期加字幕+配音", bg=(100, 100, 110))
    elif n == 8:
        grad_rect(d, (0, 0, w, h), (255, 200, 150), (100, 160, 200))
        for i in range(5):
            d.polygon([(80 + i * 40, 40), (60 + i * 40, h - 80), (100 + i * 40, h - 80)], fill=(50, 120, 60))
        d.rounded_rectangle([w // 3, h - 90, w * 2 // 3, h - 60], radius=4, fill=(160, 120, 80))
        label(d, 20, 20, "傍晚空镜 · 无人", bg=(80, 130, 180))
    elif n == 9:
        draw_desk_anime(d, 40, h // 2, w // 2 - 20, h - 50)
        draw_desk_anime(d, w // 2 + 20, h // 2, w - 40, h - 50)
        draw_lamp_anime(d, w // 4, h // 2 - 60, 40)
        draw_lamp_anime(d, w * 3 // 4, h // 2 - 60, 40)
        draw_anime_char(d, w // 3, h // 2 + 30, 1.1, "xia", "neutral", "pass")
        draw_anime_char(d, w * 2 // 3, h // 2 + 30, 1.1, "yu", "happy", "pass")
        draw_bottle(d, w // 2 - 20, h // 2 + 50, 42)
        draw_bottle(d, w // 2 + 20, h // 2 + 50, 42)
        label(d, w // 2 - 25, h // 2 + 10, "碰!", bg=ACCENT)
    elif n == 10:
        d.rounded_rectangle([10, 30, 55, h - 30], fill=(140, 110, 80), outline=(100, 80, 60), width=3)
        label(d, 5, 5, "门口往里拍")
        draw_lamp_anime(d, w // 3, h // 2 - 80, 35)
        draw_lamp_anime(d, w * 2 // 3, h // 2 - 80, 35)
        draw_anime_char(d, w // 3, h - 90, 0.85, "xia", "neutral", "sit")
        draw_anime_char(d, w * 2 // 3, h - 90, 0.85, "yu", "neutral", "sit")
        draw_phone_cam(d, 35, h - 60)
        label(d, w // 2 - 80, h - 30, "两人安静学习", bg=BRAND)
    elif n == 11:
        draw_desk_anime(d, 40, h // 3, w - 40, h - 40)
        draw_lamp_anime(d, w - 100, h // 3 - 40, 40)
        for i in range(4):
            draw_bottle(d, 100 + i * 65, h // 2 + 20, 60)
        label(d, 20, 20, "产品定帧 · 标签朝同一方向", bg=BRAND)
    elif n == 12:
        grad_rect(d, (0, 0, w, h), BRAND, BRAND_L)
        draw_bottle(d, w // 2, h // 2 - 40, 130)
        f = ft(22, True)
        d.text((50, h - 100), "娃哈哈AD钙奶，还是熟悉的味儿", fill=(255, 255, 255), font=f)
        d.text((50, h - 65), "给努力的你，补一口童年", fill=(255, 255, 255), font=ft(18))

    # 景别角标
    d.rounded_rectangle([w - 100, 10, w - 10, 45], radius=8, fill=ACCENT)
    d.text((w - 88, 16), shot.duration, fill=(255, 255, 255), font=ft(16, True))

    border = Image.new("RGB", (w, h), (255, 255, 255))
    bdraw = ImageDraw.Draw(border)
    bdraw.rounded_rectangle([2, 2, w - 3, h - 3], radius=12, outline=BRAND_D, width=4)
    border.paste(frame, (0, 0))
    return border


def render_page(shot: Shot) -> Image.Image:
    easy = EASY[shot.no]
    W, H = 2480, 3508
    img = Image.new("RGB", (W, H), BG_PAGE)
    d = ImageDraw.Draw(img)

    # 顶部标题条
    d.rounded_rectangle([40, 35, W - 40, 130], radius=16, fill=BRAND)
    d.text((70, 52), f"第 {shot.no} 镜 / 共12镜", fill=(255, 255, 255), font=ft(26, True))
    d.text((70, 88), f"🎬 这一镜拍什么？  {easy.one_line}", fill=(255, 255, 255), font=ft(22))

    # 大动画画面
    fw, fh = 2280, 1280
    fx, fy = 100, 160
    anime = render_anime_frame(shot, easy, (0, 0, fw, fh))
    anime = anime.resize((fw, fh), Image.Resampling.LANCZOS)
    img.paste(anime, (fx, fy))

    # 机位提示条
    d.rounded_rectangle([100, fy + fh + 20, W - 100, fy + fh + 80], radius=12, fill=(230, 240, 255), outline=ACCENT2, width=2)
    d.text((120, fy + fh + 32), f"📷 机位放这里：{easy.camera_hint}", fill=INK, font=ft(22, True))

    y = fy + fh + 110
    # 三栏简易说明
    cols = [
        ("🎬 怎么拍（3步）", easy.how, (255, 245, 235), ACCENT),
        ("🎭 演员做什么", easy.action, (235, 245, 255), ACCENT2),
        ("🔊 说什么 / 什么声", [easy.say], (235, 255, 240), BRAND),
    ]
    cw = (W - 200) // 3
    for i, (title, items, bg, accent) in enumerate(cols):
        cx = 100 + i * (cw + 20)
        d.rounded_rectangle([cx, y, cx + cw, y + 420], radius=14, fill=bg, outline=accent, width=2)
        d.text((cx + 16, y + 14), title, fill=accent, font=ft(22, True))
        ty = y + 55
        for item in items:
            for ln in wrap(item, cw - 40, ft(20)):
                d.text((cx + 16, ty), f"• {ln}" if ty == y + 55 or not ln.startswith("•") else ln, fill=INK, font=ft(20))
                ty += 30
            ty += 8

    # 道具
    y2 = y + 450
    d.rounded_rectangle([100, y2, W - 100, y2 + 70], radius=12, fill=(255, 255, 240), outline=(200, 180, 100), width=2)
    d.text((120, y2 + 18), f"📦 需要准备的道具：{easy.props}", fill=INK, font=ft(22))

    # 底部
    d.rectangle([0, H - 55, W, H], fill=BRAND)
    d.text((60, H - 48), "娃哈哈 AD钙奶 · 动画风格分镜头 · 小白易懂版", fill=(255, 255, 255), font=ft(20, True))
    d.text((W - 350, H - 48), f"{shot.shot_size}  {shot.angle}  {shot.duration}", fill=(255, 255, 255), font=ft(20))
    return img


def render_cover() -> Image.Image:
    W, H = 2480, 3508
    img = Image.new("RGB", (W, H), BG_PAGE)
    d = ImageDraw.Draw(img)
    grad_rect(d, (0, 0, W, H // 2), BRAND_L, BRAND)
    d.text((W // 2 - 480, 200), "娃哈哈 AD钙奶", fill=(255, 255, 255), font=ft(68, True))
    d.text((W // 2 - 400, 300), "还是那口熟悉的味儿", fill=(255, 255, 255), font=ft(42))
    d.text((W // 2 - 460, 380), "🎨 动画风格分镜头 · 小白一看就懂", fill=(255, 255, 255), font=ft(30))
    # 小场景预览
    preview = render_anime_frame(SHOTS[2], EASY[3], (0, 0, 800, 450))
    preview = preview.resize((900, 506))
    img.paste(preview, (W // 2 - 450, H // 2 - 280))
    tips = [
        "✅ 每镜一页，画面是卡通动画风格，人物道具一目了然",
        "✅ 用「这一镜拍什么」一句话告诉你目标",
        "✅ 「怎么拍」「做什么」「说什么」三栏，跟着做就行",
        "✅ 共 12 镜，宿舍拍摄，手机+三脚架即可",
    ]
    ty = H // 2 + 280
    for t in tips:
        d.text((120, ty), t, fill=INK, font=ft(24))
        ty += 48
    d.rectangle([0, H - 60, W, H], fill=BRAND)
    d.text((60, H - 50), "打开PDF，从第1镜开始，照着画面对位拍摄即可", fill=(255, 255, 255), font=ft(22))
    return img


def render_story_guide() -> Image.Image:
    W, H = 2480, 3508
    img = Image.new("RGB", (W, H), BG_PAGE)
    d = ImageDraw.Draw(img)
    d.text((60, 50), "📖 12镜故事线（像看动画片一样理解）", fill=INK, font=ft(40, True))
    story = [
        ("1-2镜", "😫 期末熬夜", "小夏在宿舍赶论文，又累又焦虑"),
        ("3-4镜", "🥛 室友送温暖", "小宇买来AD钙奶，小夏喝一口放松了"),
        ("5-6镜", "📷 想起童年", "拉开抽屉看到童年照片，想起妈妈"),
        ("7镜", "💬 旁白", "「原来想家的时候，还是这个味道」"),
        ("8镜", "🌳 空镜过渡", "楼下树影，喘口气"),
        ("9-10镜", "🤝 室友默契", "碰一下瓶，各自继续学习，不再压抑"),
        ("11-12镜", "✨ 产品落版", "一排AD钙奶 + 广告语"),
    ]
    y = 150
    for num, title, desc in story:
        d.rounded_rectangle([60, y, W - 60, y + 100], radius=14, fill=(255, 255, 255), outline=BRAND, width=2)
        d.text((90, y + 18), num, fill=ACCENT, font=ft(24, True))
        d.text((280, y + 18), title, fill=INK, font=ft(26, True))
        d.text((280, y + 55), desc, fill=INK_M, font=ft(22))
        y += 120
    d.text((60, y + 40), "🎬 实拍顺序建议：2→4→5→11 → 3→9→10 → 1→6 → 7·8·12(后期)", fill=BRAND, font=ft(26, True))
    return img


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    png_dir = OUT / "分镜头PNG"
    png_dir.mkdir(exist_ok=True)
    pages: list[Image.Image] = []
    cover = render_cover()
    guide = render_story_guide()
    cover.save(OUT / "00_封面.png", dpi=(300, 300))
    guide.save(OUT / "01_故事线导读.png", dpi=(300, 300))
    pages.extend([cover, guide])

    for shot in SHOTS:
        pg = render_page(shot)
        pg.save(png_dir / f"第{shot.no:02d}镜.png", dpi=(300, 300))
        pages.append(pg)
        print(f"saved 第{shot.no:02d}镜")

    pdf = OUT / "娃哈哈AD钙奶-分镜头-动画风格-小白版.pdf"
    rgb = [p.convert("RGB") for p in pages]
    rgb[0].save(pdf, "PDF", resolution=300.0, save_all=True, append_images=rgb[1:])
    print("saved", pdf)
    print("DONE →", OUT)


if __name__ == "__main__":
    main()
