# -*- coding: utf-8 -*-
"""娃哈哈AD钙奶 · 宿舍版广告 · 素描风专业分镜头绘制 → PDF + PNG"""
from __future__ import annotations

import math
import random
import textwrap
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DESKTOP = Path(r"C:\Users\huoyuchen\Desktop\娃哈哈AD钙奶-分镜头图册")
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"

# 素描风配色
PAPER = (248, 244, 236)
PAPER_DARK = (235, 228, 215)
PENCIL = (45, 42, 38)
PENCIL_LIGHT = (120, 115, 105)
PENCIL_FAINT = (180, 175, 165)
BRAND_GREEN = (46, 139, 87)
BRAND_GREEN_LIGHT = (144, 238, 144)
INK = (35, 40, 48)
INK_MUTED = (90, 98, 110)
FRAME_BORDER = (60, 55, 50)
WARM_LAMP = (255, 210, 140)


@dataclass
class Shot:
    no: int
    scene: str
    shot_size: str
    angle: str
    movement: str
    duration: str
    location: str
    visual: str
    audio: str
    note: str
    camera_diagram: str
    props: str
    actor_action: str


SHOTS: list[Shot] = [
    Shot(
        1, "宿舍·书桌区", "中景", "侧面45°", "固定", "4s", "宿舍",
        "期末周夜晚，宿舍只亮一盏台灯。小夏（浅色卫衣）坐书桌前盯电脑，揉眼睛、打哈欠，"
        "肩背微塌，表情疲惫。背景：上铺床帘、书架、另一张空书桌。",
        "环境音：键盘轻敲、远处走廊脚步；小夏一声轻叹；无对白。",
        "机位与桌面同高约1.2m；台灯从画面左侧45°打脸，勿开顶灯。手机横屏16:9固定三脚架。",
        "俯视图：📷在书桌左前方45° ——→ 小夏侧脸 —— 电脑屏幕",
        "台灯、笔记本电脑、书本、水杯",
        "小夏：看屏3s→揉眼1s→打哈欠1s，动作自然勿夸张",
    ),
    Shot(
        2, "宿舍·电脑屏幕", "特写", "俯拍90°", "固定", "2s", "宿舍",
        "电脑屏幕占满画面：论文标题「课程论文-待提交」、红色待办「截止：今晚23:59」、"
        "光标在空白段落闪烁。可后期叠加期末字样。",
        "键盘敲击声略加重；提示音（可选）。",
        "屏亮度调50%防过曝；拍摄时关屏保。可用手机拍屏或截图导入后期。",
        "机位垂直于屏幕正上方。",
        "电脑（论文界面提前打开）",
        "无演员；仅屏幕内容",
    ),
    Shot(
        3, "宿舍·门口", "中景", "正面略侧", "固定", "3s", "宿舍",
        "宿舍门从画左推开，小宇（深色卫衣）进门，举一排娃哈哈AD钙奶递向小夏，"
        "微笑；小夏在画右回头。产品举至胸口高度，绿色标签清晰。",
        "门轴轻响；小宇：「给你补补钙，别熬傻了。」（自然口语，可补录）",
        "门后留纵深；先对焦产品再拍一条。拍2条选最好。",
        "侧视：🚪门 — 小宇(举产品) —→ 小夏",
        "AD钙奶1排（4瓶）、宿舍门",
        "小宇：推门→进门→举奶递出；小夏：回头→伸手接",
    ),
    Shot(
        4, "宿舍·小夏手部", "特写", "侧面平视", "固定", "3s", "宿舍",
        "小夏双手：撕开吸管包装→插入AD钙奶瓶→喝一口。眉头由紧到松，"
        "喉结微动。浅景深，背景宿舍虚化，手与瓶身清晰。",
        "吸管插入声、吸饮声；一口长呼气。",
        "侧光拍产品；拍前擦净瓶身指纹；标签朝镜头。",
        "机位在小夏正侧面，距手约0.5m。",
        "AD钙奶1瓶+吸管",
        "小夏：插吸管→喝一口→表情放松",
    ),
    Shot(
        5, "宿舍·抽屉", "特写", "俯拍", "缓推（后期2%放大模拟）", "4s", "宿舍",
        "抽屉被拉开：塑封童年照片（小孩背书包）、旧跳绳、贴满卡通贴纸的笔筒、"
        "橡皮与旧文具。抽屉角落可摆1小瓶AD钙奶。",
        "抽屉滑轨声；童年环境音（可选，极轻）。",
        "Slow push：固定机位拍4s，后期剪映关键帧放大2%。先摆好道具再拍。",
        "俯拍：机位在抽屉正上方约40cm。",
        "童年照片（6寸打印）、跳绳、贴纸笔筒、文具",
        "小夏手入画拉抽屉；无需露脸",
    ),
    Shot(
        6, "宿舍·小夏面部", "近景", "正面", "固定", "2s", "宿舍",
        "小夏低头看抽屉方向（或看手中照片），嘴角轻扬，眼神柔软。台灯在眼中形成小光点。",
        "环境音减弱；呼吸声。",
        "控制台灯反光在眼部；表情自然，勿笑太开。",
        "机位在小夏正前方，距脸约1m，与眼平。",
        "童年照片（可手持）",
        "小夏：看照片/抽屉→轻笑，配合镜7画外音",
    ),
    Shot(
        7, "字幕/画外音", "——", "——", "——", "3s", "后期",
        "黑底白字或宿舍画面高斯模糊作底，居中字幕：「原来想家的时候，还是这个味道。」"
        "可叠小夏侧脸虚化轮廓。",
        "画外音（小夏本人）：「以前妈妈总往我书包里塞这个。原来想家的时候，还是这个味道。」",
        "安静环境用手机+耳机补录；剪映加字幕。",
        "无实拍机位，后期制作。",
        "无",
        "配音：小夏本人录制，语速慢、情感真",
    ),
    Shot(
        8, "校园·楼下", "空镜", "平视", "固定", "2s", "宿舍楼下",
        "傍晚校园：窗外树影婆娑，或楼下长椅远景；无人。用作呼吸镜头，衔接回忆与现实。",
        "风声、远处球声；无对白。",
        "傍晚拍10分钟；选柔和光线；与宿舍戏分天拍亦可。",
        "机位在长椅对面或仰拍树影。",
        "无",
        "无人物",
    ),
    Shot(
        9, "宿舍·双书桌", "中景", "正面", "固定", "4s", "宿舍",
        "两床书桌间，小夏推一小瓶AD钙奶给小宇，两人轻轻碰瓶身，相视微点头，"
        "各自转回电脑。产品标签均朝前。",
        "瓶身轻碰声；环境音恢复。",
        "两人同框；注意间距；碰瓶动作要轻、自然。",
        "正面：📷 — 小夏 ←→ 小宇 — 两桌之间",
        "AD钙奶2小瓶",
        "小夏推瓶→小宇接→碰瓶→各忙各的",
    ),
    Shot(
        10, "宿舍·门口向内", "远景", "门口向内", "固定", "3s", "宿舍",
        "从宿舍门口向内看：两盏台灯亮着，小夏与小宇各自坐桌前学习，背影/侧影，"
        "安静温馨。勿挡过道。",
        "键盘声、翻书声；BGM可入（轻柔）。",
        "机位放门口，用广角；曝光以台灯为准。",
        "门口向内全景：🚪📷 ——— 小夏 · 小宇",
        "两盏台灯",
        "两人静坐学习，偶尔敲键盘",
    ),
    Shot(
        11, "宿舍·桌面静物", "特写", "俯拍45°", "固定", "4s", "宿舍",
        "桌面静物：一排娃哈哈AD钙奶（4瓶标签统一方向）+ 书本 + 台灯 + 笔筒。"
        "构图稳定，产品为视觉中心。",
        "音乐渐强；无对白。",
        "拍前调整所有标签朝同一方向；用台灯作轮廓光。",
        "俯拍45°：机位在桌面斜上方。",
        "AD钙奶1排、书本、台灯、笔筒",
        "无人物",
    ),
    Shot(
        12, "片尾定帧", "定帧", "正面", "固定", "3s", "后期/桌面",
        "绿色背景（或品牌绿渐变）+ 娃哈哈AD钙奶产品正面 + 字幕："
        "「娃哈哈AD钙奶，还是熟悉的味儿。给努力的你，补一口童年。」",
        "口播（可选）：同上字幕内容；品牌音效。",
        "可桌面拍产品后抠图；或剪映模板加字。",
        "产品正面静物，居中构图。",
        "AD钙奶1瓶（全新）",
        "无",
    ),
]


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    path = FONT_BOLD if bold else FONT_REG
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def sketch_line(
    draw: ImageDraw.ImageDraw,
    pts: list[tuple[int, int]],
    width: int = 2,
    color: tuple[int, int, int] = PENCIL,
) -> None:
    for i in range(len(pts) - 1):
        draw.line([pts[i], pts[i + 1]], fill=color, width=width)


def hatch_rect(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    spacing: int = 6,
    color: tuple[int, int, int] = PENCIL_FAINT,
) -> None:
    x0, y0, x1, y1 = box
    for i in range(x0 - y1, x1 + y1, spacing):
        draw.line([(i, y0), (i + (y1 - y0), y1)], fill=color, width=1)


def draw_sketch_person(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    scale: float = 1.0,
    facing: str = "right",
    sitting: bool = False,
    light_hoodie: bool = True,
) -> None:
    s = scale
    body_color = PENCIL if light_hoodie else (30, 30, 35)
    # 头
    draw.ellipse([cx - 10 * s, cy - 38 * s, cx + 10 * s, cy - 18 * s], outline=PENCIL, width=2)
    hatch_rect(draw, (int(cx - 8 * s), int(cy - 36 * s), int(cx + 8 * s), int(cy - 20 * s)), 8)
    # 身体
    if sitting:
        draw.rectangle([cx - 14 * s, cy - 16 * s, cx + 14 * s, cy + 8 * s], outline=body_color, width=2)
        draw.line([(cx - 10 * s, cy + 8 * s), (cx - 12 * s, cy + 28 * s)], fill=PENCIL, width=3)
        draw.line([(cx + 10 * s, cy + 8 * s), (cx + 14 * s, cy + 28 * s)], fill=PENCIL, width=3)
    else:
        draw.rectangle([cx - 12 * s, cy - 16 * s, cx + 12 * s, cy + 18 * s], outline=body_color, width=2)
        draw.line([(cx - 8 * s, cy + 18 * s), (cx - 10 * s, cy + 42 * s)], fill=PENCIL, width=3)
        draw.line([(cx + 8 * s, cy + 18 * s), (cx + 12 * s, cy + 42 * s)], fill=PENCIL, width=3)
    # 手臂
    arm = 1 if facing == "right" else -1
    draw.line([(cx + 12 * s * arm, cy - 8 * s), (cx + 28 * s * arm, cy + 5 * s)], fill=PENCIL, width=2)


def draw_sketch_lamp(draw: ImageDraw.ImageDraw, x: int, y: int, h: int = 80) -> None:
    draw.line([(x, y), (x, y + h)], fill=PENCIL, width=3)
    draw.polygon([(x - 25, y + h), (x + 25, y + h), (x + 18, y + h + 20), (x - 18, y + h + 20)], outline=PENCIL)
    draw.ellipse([x - 30, y + h - 5, x + 30, y + h + 35], fill=(*WARM_LAMP, 80), outline=PENCIL)


def draw_sketch_desk(draw: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y1: int) -> None:
    draw.rectangle([x0, y0, x1, y1], outline=PENCIL, width=2)
    hatch_rect(draw, (x0 + 5, y0 + 5, x1 - 5, y1 - 5), 10, PENCIL_FAINT)
    for lx in (x0 + 15, x1 - 15):
        draw.line([(lx, y1), (lx, y1 + 40)], fill=PENCIL, width=2)


def draw_sketch_bottle(draw: ImageDraw.ImageDraw, cx: int, cy: int, h: int = 50, label: bool = True) -> None:
    w = int(h * 0.32)
    body = [(cx - w, cy - h // 2 + 6), (cx + w, cy - h // 2 + 6), (cx + w - 3, cy + h // 2), (cx - w + 3, cy + h // 2)]
    draw.polygon(body, outline=PENCIL, fill=PAPER)
    draw.rectangle([cx - w // 3, cy - h // 2 - 2, cx + w // 3, cy - h // 2 + 8], outline=BRAND_GREEN, width=2)
    if label:
        draw.rectangle([cx - w + 2, cy - 4, cx + w - 2, cy + 14], outline=BRAND_GREEN, width=1)
        f = load_font(max(7, h // 9))
        draw.text((cx - w + 4, cy - 2), "AD", fill=BRAND_GREEN, font=f)


def draw_sketch_monitor(draw: ImageDraw.ImageDraw, x: int, y: int, w: int, h: int, text: str = "") -> None:
    draw.rectangle([x, y, x + w, y + h], outline=PENCIL, width=2, fill=PAPER)
    draw.rectangle([x + 5, y + 5, x + w - 5, y + h - 5], outline=PENCIL_LIGHT, width=1)
    if text:
        f = load_font(12)
        draw.text((x + 10, y + 15), text, fill=INK, font=f)


def draw_sketch_bed(draw: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y1: int) -> None:
    draw.rectangle([x0, y0, x1, y1], outline=PENCIL, width=2)
    draw.line([(x0, y0 + 15), (x1, y0 + 15)], fill=PENCIL_LIGHT, width=1)
    hatch_rect(draw, (x0 + 3, y0 + 18, x1 - 3, y1 - 3), 12)


def render_sketch_frame(img: Image.Image, shot: Shot, frame_box: tuple[int, int, int, int]) -> None:
    draw = ImageDraw.Draw(img)
    x0, y0, x1, y1 = frame_box
    inner = (x0 + 8, y0 + 8, x1 - 8, y1 - 8)
    ix0, iy0, ix1, iy1 = inner
    iw, ih = ix1 - ix0, iy1 - iy0
    draw.rectangle(inner, fill=PAPER, outline=FRAME_BORDER, width=2)
    # 纸纹
    random.seed(shot.no * 13)
    for _ in range(80):
        px, py = random.randint(ix0, ix1), random.randint(iy0, iy1)
        draw.point((px, py), fill=PAPER_DARK)

    n = shot.no
    if n == 1:
        draw_sketch_bed(draw, ix1 - iw // 3, iy0 + 20, ix1 - 10, iy0 + ih // 2)
        draw_sketch_desk(draw, ix0 + 20, iy0 + ih // 2, ix0 + iw * 2 // 3, iy1 - 30)
        draw_sketch_lamp(draw, ix0 + 40, iy0 + ih // 2 - 80)
        draw_sketch_person(draw, ix0 + iw // 3, iy0 + ih // 2 + 10, 1.3, "right", True, True)
        draw_sketch_monitor(draw, ix0 + iw // 4, iy0 + ih // 2 + 5, 80, 55, "")
        draw.text((ix0 + 12, iy0 + 10), "台灯侧光 · 小夏疲惫", fill=INK_MUTED, font=load_font(13))
    elif n == 2:
        draw_sketch_monitor(draw, ix0 + 20, iy0 + 20, iw - 40, ih - 40, "课程论文-待提交")
        f = load_font(14, True)
        draw.text((ix0 + 35, iy0 + 55), "截止：今晚 23:59", fill=(180, 50, 50), font=f)
        draw.rectangle([ix0 + 35, iy0 + 90, ix0 + iw - 60, iy0 + 105], outline=PENCIL_LIGHT)
    elif n == 3:
        draw.rectangle([ix0, iy0 + 30, ix0 + 25, iy1 - 20], outline=PENCIL, width=2)
        draw_sketch_person(draw, ix0 + iw // 4, iy0 + ih // 2, 1.2, "right", False, False)
        for i in range(4):
            draw_sketch_bottle(draw, ix0 + iw // 4 + 30 + i * 18, iy0 + ih // 2 - 40, 35)
        draw_sketch_person(draw, ix1 - iw // 3, iy0 + ih // 2 + 20, 1.1, "left", True, True)
        draw.text((ix0 + 30, iy0 + 10), "小宇递产品", fill=INK_MUTED, font=load_font(13))
    elif n == 4:
        draw.ellipse([ix0 + iw // 2 - 70, iy0 + ih // 2 - 20, ix0 + iw // 2 + 70, iy0 + ih // 2 + 50], outline=PENCIL_FAINT, width=1)
        draw_sketch_bottle(draw, ix0 + iw // 2, iy0 + ih // 2, 90, True)
        draw.line([(ix0 + iw // 2 - 40, iy0 + ih // 2 - 60), (ix0 + iw // 2 - 10, iy0 + ih // 2 - 45)], fill=PENCIL, width=2)
        draw.text((ix0 + iw // 2 + 20, iy0 + ih // 2 - 55), "吸管", fill=PENCIL, font=load_font(12))
    elif n == 5:
        draw.rectangle([ix0 + 30, iy0 + ih // 3, ix1 - 30, iy1 - 20], outline=PENCIL, width=2)
        hatch_rect(draw, (ix0 + 35, iy0 + ih // 3 + 5, ix1 - 35, iy1 - 25), 8)
        draw.rectangle([ix0 + 50, iy0 + ih // 3 + 20, ix0 + 130, iy0 + ih // 3 + 90], outline=PENCIL, width=1)
        draw.text((ix0 + 55, iy0 + ih // 3 + 45), "童年照", fill=INK_MUTED, font=load_font(11))
        draw.ellipse([ix0 + 160, iy0 + ih // 3 + 60, ix0 + 220, iy0 + ih // 3 + 75], outline=PENCIL, width=2)
        draw.text((ix0 + 165, iy0 + ih // 3 + 80), "笔筒", fill=INK_MUTED, font=load_font(11))
        draw_sketch_bottle(draw, ix1 - 100, iy0 + ih // 3 + 50, 40)
        draw.text((ix0 + 12, iy0 + 10), "缓推 · 回忆道具", fill=INK_MUTED, font=load_font(13))
    elif n == 6:
        draw_sketch_person(draw, ix0 + iw // 2, iy0 + ih // 2 + 30, 1.8, "right", True, True)
        draw.ellipse([ix0 + iw // 2 - 5, iy0 + ih // 2 - 15, ix0 + iw // 2 + 5, iy0 + ih // 2 - 5], fill=WARM_LAMP)
        draw.text((ix0 + 12, iy0 + 10), "轻笑 · 配合画外音", fill=INK_MUTED, font=load_font(13))
    elif n == 7:
        draw.rectangle(inner, fill=(25, 25, 30))
        f = load_font(20, True)
        draw.text((ix0 + 40, iy0 + ih // 2 - 20), "原来想家的时候，", fill=(255, 255, 255), font=f)
        draw.text((ix0 + 40, iy0 + ih // 2 + 15), "还是这个味道。", fill=(255, 255, 255), font=f)
    elif n == 8:
        for i in range(5):
            draw.line([(ix0 + 40 + i * 35, iy0 + 30), (ix0 + 20 + i * 35, iy1 - 40)], fill=PENCIL, width=2)
        draw.line([(ix0, iy1 - 50), (ix1, iy1 - 50)], fill=PENCIL, width=2)
        draw.rectangle([ix0 + iw // 3, iy1 - 48, ix1 - iw // 3, iy1 - 30], outline=PENCIL, width=1)
        draw.text((ix0 + 12, iy0 + 10), "空镜 · 呼吸", fill=INK_MUTED, font=load_font(13))
    elif n == 9:
        draw_sketch_desk(draw, ix0 + 20, iy0 + ih // 2, ix0 + iw // 2 - 20, iy1 - 30)
        draw_sketch_desk(draw, ix0 + iw // 2 + 20, iy0 + ih // 2, ix1 - 20, iy1 - 30)
        draw_sketch_person(draw, ix0 + iw // 3, iy0 + ih // 2 + 5, 1.0, "right", True, True)
        draw_sketch_person(draw, ix1 - iw // 3, iy0 + ih // 2 + 5, 1.0, "left", True, False)
        draw_sketch_bottle(draw, ix0 + iw // 2 - 15, iy0 + ih // 2 + 20, 40)
        draw_sketch_bottle(draw, ix0 + iw // 2 + 15, iy0 + ih // 2 + 20, 40)
        draw.text((ix0 + 12, iy0 + 10), "碰瓶 · 默契", fill=INK_MUTED, font=load_font(13))
    elif n == 10:
        draw.rectangle([ix0, iy0 + 20, ix0 + 30, iy1 - 10], outline=PENCIL, width=2)
        draw.text((ix0 + 5, iy0 + ih // 2), "门", fill=INK_MUTED, font=load_font(11))
        draw_sketch_lamp(draw, ix0 + iw // 3, iy0 + ih // 2 - 60, 50)
        draw_sketch_lamp(draw, ix1 - iw // 3, iy0 + ih // 2 - 60, 50)
        draw_sketch_person(draw, ix0 + iw // 3, iy1 - 80, 0.7, "right", True, True)
        draw_sketch_person(draw, ix1 - iw // 3, iy1 - 80, 0.7, "left", True, False)
        draw.text((ix0 + 12, iy0 + 10), "远景 · 温馨收束", fill=INK_MUTED, font=load_font(13))
    elif n == 11:
        draw_sketch_desk(draw, ix0 + 20, iy0 + ih // 3, ix1 - 20, iy1 - 20)
        draw_sketch_lamp(draw, ix1 - 80, iy0 + ih // 3 - 50, 45)
        for i in range(4):
            draw_sketch_bottle(draw, ix0 + 80 + i * 55, iy0 + ih // 2, 55)
        draw.text((ix0 + 12, iy0 + 10), "产品定帧", fill=INK_MUTED, font=load_font(13))
    elif n == 12:
        for i in range(ih):
            t = i / ih
            g = int(BRAND_GREEN[1] * (1 - t) + 255 * t)
        draw.rectangle(inner, fill=BRAND_GREEN_LIGHT)
        draw_sketch_bottle(draw, ix0 + iw // 2, iy0 + ih // 2 - 20, 120, True)
        f = load_font(16, True)
        draw.text((ix0 + 30, iy1 - 55), "还是熟悉的味儿 · 给努力的你，补一口童年", fill=BRAND_GREEN, font=f)

    # 三分线
    for i in (1, 2):
        draw.line([(ix0 + iw * i // 3, iy0), (ix0 + iw * i // 3, iy1)], fill=PENCIL_FAINT, width=1)
        draw.line([(ix0, iy0 + ih * i // 3), (ix1, iy0 + ih * i // 3)], fill=PENCIL_FAINT, width=1)


def wrap_text(text: str, width: int, font: ImageFont.FreeTypeFont) -> list[str]:
    chars = max(10, width // (max(font.size, 12) // 2 + 2))
    lines: list[str] = []
    for para in text.split("\n"):
        lines.extend(textwrap.wrap(para, width=chars) or [""])
    return lines


def render_storyboard_page(shot: Shot) -> Image.Image:
    W, H = 2480, 3508  # A4 portrait @300dpi
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    title_f = load_font(40, True)
    meta_f = load_font(22)
    body_f = load_font(19)
    small_f = load_font(17)

    draw.text((60, 50), f"镜 {shot.no:02d}  ·  素描分镜", fill=INK, font=title_f)
    meta = f"{shot.scene}  |  {shot.shot_size}  |  {shot.angle}  |  {shot.movement}  |  {shot.duration}  |  {shot.location}"
    draw.text((60, 110), meta, fill=INK_MUTED, font=meta_f)

    fw, fh = 1080, 608
    fx, fy = 60, 170
    draw.rectangle((fx, fy, fx + fw, fy + fh), outline=FRAME_BORDER, width=3)
    render_sketch_frame(img, shot, (fx + 4, fy + 4, fx + fw - 4, fy + fh - 4))

    if "缓推" in shot.movement or "推" in shot.movement:
        draw.text((fx + 10, fy + fh + 12), "→ 缓推方向（后期放大模拟）", fill=(180, 80, 60), font=small_f)

    y = fy + fh + 50
    sections = [
        ("画面内容", shot.visual),
        ("演员动作", shot.actor_action),
        ("声音 / 对白", shot.audio),
        ("道具清单", shot.props),
        ("拍摄要点（小白必读）", shot.note),
        ("机位示意", shot.camera_diagram),
    ]
    for label, content in sections:
        draw.text((60, y), label, fill=BRAND_GREEN, font=load_font(22, True))
        y += 34
        for line in wrap_text(content, W - 120, body_f):
            draw.text((60, y), line, fill=INK, font=body_f)
            y += 26
        y += 10

    draw.rectangle([0, H - 55, W, H], fill=BRAND_GREEN)
    draw.text((60, H - 48), "娃哈哈 AD钙奶 · 还是那口熟悉的味儿 · 宿舍版分镜头", fill=(255, 255, 255), font=load_font(20, True))
    draw.text((W - 280, H - 48), f"第 {shot.no} / {len(SHOTS)} 镜", fill=(255, 255, 255), font=meta_f)
    return img


def render_cover() -> Image.Image:
    W, H = 2480, 1754
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    hatch_rect(draw, (0, 0, W, H // 2), 15, PENCIL_FAINT)
    draw.text((W // 2 - 480, 100), "娃哈哈 AD钙奶", fill=BRAND_GREEN, font=load_font(56, True))
    draw.text((W // 2 - 420, 180), "还是那口熟悉的味儿", fill=INK, font=load_font(40))
    draw.text((W // 2 - 380, 260), "广告分镜头脚本 · 素描风专业绘制", fill=INK_MUTED, font=load_font(28))
    draw_sketch_bottle(draw, W // 2, H // 2, 160, True)
    for line, yy in [
        ("期末宿舍 · 室友温情 · 共12镜 · 时长约45秒", H // 2 + 120),
        ("依据：《娃哈哈AD钙奶》广告策划（修订版）", H // 2 + 175),
        ("含：分镜PDF图册 + 单页PNG + 拍摄检查表", H // 2 + 230),
    ]:
        draw.text((W // 2 - 360, yy), line, fill=INK, font=load_font(24))
    draw.rectangle([0, H - 50, W, H], fill=BRAND_GREEN)
    draw.text((60, H - 42), "广播电视编导 · 期末广告拍摄作业 · 小白可执行", fill=(255, 255, 255), font=load_font(20))
    return img


def render_index(thumbs: list[Image.Image]) -> Image.Image:
    W, H = 2480, 3508
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw.text((60, 40), "分镜头总览 · 12镜一览", fill=INK, font=load_font(38, True))
    cols, tw, th, gap = 3, 720, 405, 35
    for i, shot in enumerate(SHOTS):
        r, c = divmod(i, cols)
        x = 60 + c * (tw + gap)
        y = 120 + r * (th + 55)
        thumb = thumbs[i].resize((tw, th))
        img.paste(thumb, (x, y))
        draw.rectangle([x, y, x + tw, y + th], outline=FRAME_BORDER, width=2)
        draw.text((x, y + th + 8), f"镜{shot.no:02d} {shot.shot_size} {shot.duration} {shot.scene}", fill=INK_MUTED, font=load_font(16))
    draw.text((60, H - 120), "实拍顺序：A组特写(2,4,5,11)→ B组双人(3,9,10)→ C组单人(1,6)→ D组补录(7,8,12)", fill=INK, font=load_font(20))
    return img


def build_checklist(path: Path) -> None:
    lines = ["《还是那口熟悉的味儿》拍摄日检查表", "=" * 44, ""]
    groups = [
        ("A组·宿舍桌面特写", [2, 4, 5, 11]),
        ("B组·宿舍双人", [3, 9, 10]),
        ("C组·宿舍单人", [1, 6]),
        ("D组·补录/后期", [7, 8, 12]),
    ]
    shot_map = {s.no: s for s in SHOTS}
    for gname, nums in groups:
        lines.append(f"\n【{gname}】")
        for n in nums:
            s = shot_map[n]
            lines.append(f"□ 镜{s.no:02d} [{s.duration}] {s.scene} — {s.shot_size}")
            lines.append(f"   画面: {s.visual[:70]}...")
            lines.append(f"   道具: {s.props}")
            lines.append(f"   注意: {s.note[:60]}...")
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    DESKTOP.mkdir(parents=True, exist_ok=True)
    png_dir = DESKTOP / "分镜头图_PNG"
    png_dir.mkdir(exist_ok=True)

    pages: list[Image.Image] = []
    for shot in SHOTS:
        page = render_storyboard_page(shot)
        pages.append(page)
        out = png_dir / f"镜{shot.no:02d}_{shot.shot_size}.png"
        page.save(out, "PNG", dpi=(300, 300))
        print("saved", out)

    thumbs = [p.crop((64, 174, 64 + 1072, 174 + 600)) for p in pages]
    cover = render_cover()
    index = render_index(thumbs)
    cover.save(DESKTOP / "00_封面.png", "PNG", dpi=(300, 300))
    index.save(DESKTOP / "00_分镜总览.png", "PNG", dpi=(300, 300))

    pdf_path = DESKTOP / "娃哈哈AD钙奶-分镜头脚本-素描风图册.pdf"
    all_pages = [cover.convert("RGB"), index.convert("RGB")] + [p.convert("RGB") for p in pages]
    all_pages[0].save(pdf_path, "PDF", resolution=300.0, save_all=True, append_images=all_pages[1:])
    print("saved", pdf_path)

    build_checklist(DESKTOP / "拍摄日检查表.txt")
    print("DONE →", DESKTOP)


if __name__ == "__main__":
    main()
