# -*- coding: utf-8 -*-
"""娃哈哈AD钙奶广告策划 + 专业分镜头绘制 → 桌面交付包"""
from __future__ import annotations

import math
import random
import textwrap
from dataclasses import dataclass
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

DESKTOP = Path(r"C:\Users\huoyuchen\Desktop\娃哈哈AD钙奶-期末广告策划")
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_LIGHT = r"C:\Windows\Fonts\msyhl.ttc"

# 品牌色：AD钙奶经典绿 + 暖阳光
BRAND_GREEN = (46, 139, 87)
BRAND_GREEN_LIGHT = (144, 238, 144)
SUN_WARM = (255, 200, 120)
SKY_TOP = (135, 206, 250)
SKY_BOTTOM = (255, 248, 220)
PANEL_BG = (248, 248, 252)
INK = (35, 40, 48)
INK_MUTED = (90, 98, 110)
FRAME_BORDER = (60, 65, 75)


@dataclass
class Shot:
    no: int
    scene: str
    shot_size: str
    angle: str
    movement: str
    duration: str
    visual: str
    audio: str
    note: str
    camera_diagram: str


SHOTS: list[Shot] = [
    Shot(
        1,
        "校园宿舍楼外晾衣区",
        "远景",
        "俯拍约20°",
        "固定",
        "4s",
        "清晨校园，晾衣绳上白衬衫随风摆动；画右下前景虚化草丛；中景男生背影抱三脚架走过；其双肩包侧袋露出绿色AD钙奶瓶身（伏笔）。",
        "环境音：鸟鸣、远处铃声；轻风；无对白。",
        "黄金时刻侧逆光；侧袋瓶身贴绿色贴纸备用。手机+稳定器或三脚架高位俯拍。",
        "俯视图：机位在男生行进路线右前方楼顶/二楼窗台，箭头指向晾衣区。",
    ),
    Shot(
        2,
        "校道梧桐树下",
        "中景",
        "平视",
        "手持跟拍（缓慢）",
        "3s",
        "男生侧面入画，抱三脚架快步走；面部被手机冷蓝光照亮；背景行人虚化。",
        "脚步声、急促呼吸；手机震动提示音（短）。",
        "跟拍保持1.5m距离；快门1/50营造轻微动态模糊。",
        "侧向跟拍轨迹：摄影机——→ 人物——→",
    ),
    Shot(
        3,
        "校道地面",
        "特写",
        "俯拍90°",
        "固定",
        "2s",
        "梧桐树影方格光斑铺满水泥地；一双运动鞋跨入画面又离开；光斑被脚步短暂切割。",
        "只有脚步与风；节奏加快。",
        "手机倒持俯拍；可对地面喷水制造反光（可选）。",
        "机位垂直向下。",
    ),
    Shot(
        4,
        "校道同路段",
        "中景",
        "平视",
        "固定",
        "3s",
        "穿红衣的小孩从画左快速跑过，笑着举手晃小手；男生在画右停步半秒，仍低头看手机，然后继续走。",
        "小孩笑喊一声“喂！”（可后期配）；环境音持续。",
        "小孩可请亲戚/邻居；提前沟通安全。拍摄1-2条即可。",
        "固定机位，小孩运动轨迹用红色箭头标注。",
    ),
    Shot(
        5,
        "男生主观视角",
        "近景",
        "平视",
        "慢摇（左→右）",
        "3s",
        "抬眼视角：树叶间隙的圆形光斑跳跃；一只蝴蝶或光斑掠过画面。",
        "风穿树叶声；短暂静默。",
        "手持模拟主观；摇速要慢，避免晕眩。",
        "主观镜头示意：眼睛图标——摇——光斑。",
    ),
    Shot(
        6,
        "男生面部",
        "特写",
        "平视",
        "固定",
        "2s",
        "手机屏幕占画面2/3：“作业截止 今晚22:00”；拇指划掉通知；眉头微皱。",
        "提示音后安静；一声轻叹。",
        "屏幕内容提前截图导入；拍摄时调低亮度防过曝。",
        "过肩拍或正面特写。",
    ),
    Shot(
        7,
        "操场看台",
        "全景",
        "低角度仰拍约15°",
        "固定",
        "4s",
        "空荡看台成排，阳光像被“晒”在座椅上；长长的影子；远处有人在跑步（虚化）。",
        "操场远处哨声、风声；情绪留白。",
        "低机位用广角；强调“晒”的视觉隐喻。",
        "机位在跑道边，仰拍看台。",
    ),
    Shot(
        8,
        "看台最高层",
        "中景",
        "背面平视",
        "固定",
        "3s",
        "男生背影坐下，三脚架搁在身旁；他望向空旷操场；风吹动衣角。",
        "衣料摩擦声；远处球声。",
        "与镜1同一服装 continuity。",
        "机位在人物身后1.5m。",
    ),
    Shot(
        9,
        "书包侧袋",
        "大特写",
        "侧面平视",
        "慢推（可选）",
        "3s",
        "手指伸入侧袋，握住娃哈哈AD钙奶；标签清晰；指腹摩挲瓶身 condensation。",
        "塑料袋摩擦、瓶盖轻响。",
        "贴好品牌标签；瓶身擦水珠。",
        "微距或近摄；浅景深。",
    ),
    Shot(
        10,
        "手部与瓶",
        "特写",
        "逆光侧拍",
        "固定",
        "3s",
        "拧开瓶盖；乳白色液体在透明瓶身内轻晃；阳光穿透瓶身呈绿色光晕。",
        "瓶盖“咔”一声；液体晃动细声。",
        "核心产品镜头；逆光+反光板（白纸即可）。",
        "逆光机位与反光板位置示意图。",
    ),
    Shot(
        11,
        "回忆插入",
        "特写",
        "仰拍",
        "固定（叠化）",
        "2s",
        "儿童小手同样姿势晃半瓶AD钙奶；阳台栏杆与蓝天背景；与镜10动作匹配剪辑。",
        "童年环境音：远处叫卖或鸟叫；笑声（轻）。",
        "可找儿童手替或自己童年照片叠化；无儿童演员也可用手模+后期。",
        "与镜10同构图便于匹配剪辑。",
    ),
    Shot(
        12,
        "看台",
        "中近景",
        "3/4侧面",
        "固定",
        "3s",
        "男生举瓶喝一口；喉结动；阳光扫过脸颊；表情从紧到松。",
        "吞咽声；一口长呼气。",
        "真喝或假喝后吐掉；注意卫生。",
        "3/4侧机位在左前方。",
    ),
    Shot(
        13,
        "操场远景",
        "远景",
        "平视",
        "缓慢拉镜",
        "4s",
        "男生站起走向看台台阶；远景红衣小孩再次追逐嬉戏；两个尺度同框。",
        "欢笑声渐起；音乐可入。",
        "长焦压缩空间；与镜4呼应。",
        "拉镜：机位固定，人物走远。",
    ),
    Shot(
        14,
        "看台边缘",
        "大特写",
        "俯拍45°",
        "固定",
        "2s",
        "空瓶放水泥台沿；标签“娃哈哈AD钙奶”清晰；瓶内残液映出天空。",
        "风铃般轻音乐；环境音减弱。",
        "产品落版前最后一眼。",
        "俯拍产品。",
    ),
    Shot(
        15,
        "空镜转场",
        "特写",
        "平视",
        "固定",
        "3s",
        "干净背景上产品正面陈列+ slogan 字幕：“有些甜，别等晒干才记得喝。”",
        "广告音乐落点；品牌音效（可选）。",
        "棚拍可用桌面+窗外自然光；或草坪虚化背景。",
        "产品静物。",
    ),
]


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    path = FONT_BOLD if bold else FONT_REG
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def gradient_rect(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    top: tuple[int, int, int],
    bottom: tuple[int, int, int],
) -> None:
    x0, y0, x1, y1 = box
    h = max(y1 - y0, 1)
    for i in range(h):
        t = i / h
        r = int(top[0] * (1 - t) + bottom[0] * t)
        g = int(top[1] * (1 - t) + bottom[1] * t)
        b = int(top[2] * (1 - t) + bottom[2] * t)
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=(r, g, b))


def draw_thirds(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int]) -> None:
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    c = (200, 205, 215)
    for i in (1, 2):
        draw.line([(x0 + w * i // 3, y0), (x0 + w * i // 3, y1)], fill=c, width=1)
        draw.line([(x0, y0 + h * i // 3), (x1, y0 + h * i // 3)], fill=c, width=1)


def draw_arrow(
    draw: ImageDraw.ImageDraw,
    start: tuple[int, int],
    end: tuple[int, int],
    color: tuple[int, int, int],
    width: int = 3,
) -> None:
    draw.line([start, end], fill=color, width=width)
    ang = math.atan2(end[1] - start[1], end[0] - start[0])
    size = 10
    for da in (2.6, -2.6):
        ax = end[0] - size * math.cos(ang + da)
        ay = end[1] - size * math.sin(ang + da)
        draw.polygon([end, (int(ax), int(ay))], fill=color)


def draw_person_silhouette(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    scale: float = 1.0,
    facing: str = "right",
    with_tripod: bool = False,
) -> None:
    s = scale
    color = (50, 55, 65)
    # 头
    draw.ellipse(
        [cx - 8 * s, cy - 35 * s, cx + 8 * s, cy - 19 * s],
        fill=color,
    )
    # 身体
    draw.rectangle(
        [cx - 10 * s, cy - 18 * s, cx + 10 * s, cy + 15 * s],
        fill=color,
    )
    # 腿
    draw.line(
        [(cx - 6 * s, cy + 15 * s), (cx - 8 * s, cy + 40 * s)],
        fill=color,
        width=int(4 * s),
    )
    draw.line(
        [(cx + 6 * s, cy + 15 * s), (cx + 10 * s, cy + 40 * s)],
        fill=color,
        width=int(4 * s),
    )
    # 手臂
    arm_dir = 1 if facing == "right" else -1
    draw.line(
        [(cx + 10 * s * arm_dir, cy - 10 * s), (cx + 22 * s * arm_dir, cy)],
        fill=color,
        width=int(3 * s),
    )
    if with_tripod:
        tx = cx + 25 * s * arm_dir
        draw.line([(tx, cy - 5 * s), (tx, cy + 35 * s)], fill=(80, 85, 95), width=2)
        draw.line(
            [(tx, cy + 35 * s), (tx - 12 * s, cy + 45 * s)],
            fill=(80, 85, 95),
            width=2,
        )
        draw.line(
            [(tx, cy + 35 * s), (tx + 12 * s, cy + 45 * s)],
            fill=(80, 85, 95),
            width=2,
        )


def draw_ad_bottle(
    draw: ImageDraw.ImageDraw,
    cx: int,
    cy: int,
    height: int = 60,
    label: bool = True,
) -> None:
    w = int(height * 0.35)
    body = [
        (cx - w // 2, cy - height // 2 + 8),
        (cx + w // 2, cy - height // 2 + 8),
        (cx + w // 2 - 4, cy + height // 2),
        (cx - w // 2 + 4, cy + height // 2),
    ]
    draw.polygon(body, fill=(220, 245, 230), outline=BRAND_GREEN)
    draw.rectangle(
        [cx - w // 4, cy - height // 2, cx + w // 4, cy - height // 2 + 10],
        fill=BRAND_GREEN,
    )
    if label:
        draw.rectangle(
            [cx - w // 2 + 3, cy - 5, cx + w // 2 - 3, cy + 18],
            fill=BRAND_GREEN_LIGHT,
            outline=BRAND_GREEN,
        )
        f = load_font(max(8, height // 8))
        draw.text((cx - w // 2 + 5, cy - 2), "AD", fill=INK, font=f)


def draw_clothesline(draw: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y: int) -> None:
    draw.line([(x0, y), (x1, y)], fill=(120, 120, 130), width=2)
    for i, px in enumerate(range(x0 + 40, x1, 90)):
        draw.line([(px, y), (px, y + 55 + (i % 2) * 8)], fill=(200, 200, 210), width=2)
        draw.rectangle([px - 22, y + 20, px + 22, y + 70], fill=(250, 250, 252), outline=(210, 210, 220))


def draw_bleachers(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int]) -> None:
    x0, y0, x1, y1 = box
    rows = 6
    for r in range(rows):
        yy = y1 - (r + 1) * (y1 - y0) // rows
        draw.rectangle([x0, yy, x1, yy + 12], fill=(180, 185, 195))
        draw.line([(x0, yy), (x1, yy)], fill=(140, 145, 155), width=1)


def render_shot_frame(img: Image.Image, shot: Shot, frame_box: tuple[int, int, int, int]) -> None:
    draw = ImageDraw.Draw(img)
    x0, y0, x1, y1 = frame_box
    w, h = x1 - x0, y1 - y0
    draw.rectangle(frame_box, fill=(30, 32, 38))
    inner = (x0 + 4, y0 + 4, x1 - 4, y1 - 4)
    ix0, iy0, ix1, iy1 = inner
    iw, ih = ix1 - ix0, iy1 - iy0

    n = shot.no
    if n == 1:
        gradient_rect(draw, inner, SKY_TOP, SKY_BOTTOM)
        draw.rectangle([ix0, iy0 + ih // 2, ix1, iy1], fill=(120, 170, 90))
        draw_clothesline(draw, ix0 + 20, iy0 + ih // 3, ix1 - 20, iy0 + ih // 3)
        draw_person_silhouette(draw, ix1 - iw // 4, iy0 + ih * 2 // 3, 1.2, "left", True)
        draw_ad_bottle(draw, ix1 - iw // 4 - 18, iy0 + ih * 2 // 3 - 5, 28)
        draw.text((ix0 + 10, iy0 + 8), "晾衣区 · 侧袋伏笔", fill=INK_MUTED, font=load_font(14))
    elif n == 2:
        gradient_rect(draw, inner, (100, 140, 180), (200, 220, 200))
        for i in range(3):
            draw.rectangle(
                [ix0 + 30 + i * 50, iy0 + 40, ix0 + 60 + i * 50, iy1 - 30],
                fill=(70, 90, 70),
            )
        draw_person_silhouette(draw, ix0 + iw // 3, iy0 + ih // 2, 1.4, "right", True)
        draw.rectangle(
            [ix0 + iw // 3 + 25, iy0 + ih // 2 - 25, ix0 + iw // 3 + 55, iy0 + ih // 2 + 5],
            fill=(80, 160, 255),
        )
    elif n == 3:
        draw.rectangle(inner, fill=(90, 90, 95))
        for gx in range(ix0, ix1, 35):
            for gy in range(iy0, iy1, 35):
                draw.rectangle([gx, gy, gx + 30, gy + 30], outline=(60, 60, 65))
        draw.ellipse(
            [ix0 + iw // 2 - 40, iy0 + ih // 2, ix0 + iw // 2 + 40, iy0 + ih // 2 + 25],
            fill=(40, 40, 45),
        )
    elif n == 4:
        gradient_rect(draw, inner, SKY_TOP, (220, 230, 210))
        draw_person_silhouette(draw, ix0 + iw // 5, iy0 + ih // 2, 0.9, "right", False)
        draw.rectangle(
            [ix0 + iw // 5 - 12, iy0 + ih // 2 - 30, ix0 + iw // 5 + 12, iy0 + ih // 2 + 10],
            fill=(200, 50, 50),
        )
        draw_person_silhouette(draw, ix1 - iw // 3, iy0 + ih // 2, 1.3, "left", True)
        draw_arrow(draw, (ix0 + 50, iy0 + ih // 2), (ix0 + iw // 2, iy0 + ih // 2), (200, 50, 50))
    elif n == 5:
        gradient_rect(draw, inner, SKY_TOP, SKY_BOTTOM)
        draw.ellipse([ix0, iy1 - ih // 2, ix1, iy1], fill=(60, 120, 60))
        random.seed(shot.no * 7)
        for _ in range(8):
            cx = ix0 + random.randint(20, iw - 20)
            cy = iy0 + random.randint(20, ih // 2)
            draw.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 255, 200, 120))
        draw.text((ix0 + 10, iy1 - 30), "主观 · 光斑", fill=(255, 255, 255), font=load_font(14))
    elif n == 6:
        draw.rectangle(inner, fill=(25, 28, 35))
        draw.rectangle(
            [ix0 + iw // 6, iy0 + ih // 4, ix1 - iw // 6, iy1 - ih // 4],
            fill=(40, 44, 52),
            outline=(100, 110, 130),
        )
        f = load_font(16, True)
        draw.text((ix0 + iw // 6 + 15, iy0 + ih // 3), "作业截止 今晚22:00", fill=(255, 120, 100), font=f)
    elif n == 7:
        gradient_rect(draw, inner, SKY_TOP, (255, 230, 180))
        draw_bleachers(draw, (ix0, iy0 + ih // 4, ix1, iy1 - 20))
        for i in range(5):
            draw.line(
                [(ix0 + 30 + i * 80, iy1 - 80), (ix0 + 100 + i * 80, iy0 + ih // 3)],
                fill=(255, 220, 150),
                width=3,
            )
    elif n == 8:
        gradient_rect(draw, inner, SKY_TOP, (200, 210, 200))
        draw_bleachers(draw, (ix0, iy0 + ih // 3, ix1, iy1))
        draw_person_silhouette(draw, ix0 + iw // 2, iy1 - 60, 1.5, "right", False)
        draw.line(
            [(ix0 + iw // 2 + 30, iy1 - 90), (ix0 + iw // 2 + 30, iy1 - 40)],
            fill=(80, 85, 95),
            width=3,
        )
    elif n == 9:
        draw.rectangle(inner, fill=(240, 242, 245))
        draw.rectangle([ix0 + 20, iy0 + 30, ix1 - 20, iy1 - 30], fill=(60, 65, 75))
        draw_ad_bottle(draw, ix0 + iw // 2, iy0 + ih // 2, 100, True)
        draw.ellipse(
            [ix0 + iw // 2 - 50, iy0 + ih // 2 + 30, ix0 + iw // 2 + 30, iy0 + ih // 2 + 70],
            fill=(220, 200, 190),
        )
    elif n == 10:
        draw.rectangle(inner, fill=(20, 22, 28))
        draw_ad_bottle(draw, ix0 + iw // 2 - 20, iy0 + ih // 2, 110, False)
        draw.polygon(
            [
                (ix1 - 30, iy0),
                (ix1, iy0),
                (ix1, iy1),
                (ix0 + iw // 2, iy1),
            ],
            fill=(255, 230, 150),
        )
        draw.ellipse(
            [ix0 + iw // 2 - 60, iy0 + ih // 2 - 40, ix0 + iw // 2 + 20, iy0 + ih // 2 + 60],
            fill=BRAND_GREEN_LIGHT,
        )
    elif n == 11:
        gradient_rect(draw, inner, SKY_TOP, SKY_BOTTOM)
        draw.rectangle([ix0, iy1 - 40, ix1, iy1], fill=(200, 200, 210))
        draw_ad_bottle(draw, ix0 + iw // 2, iy0 + ih // 2 + 10, 70, True)
        draw.ellipse(
            [ix0 + iw // 2 - 35, iy0 + ih // 2 + 40, ix0 + iw // 2 + 5, iy0 + ih // 2 + 65],
            fill=(255, 220, 200),
        )
        draw.text((ix0 + 10, iy0 + 10), "回忆插入", fill=INK_MUTED, font=load_font(14))
    elif n == 12:
        gradient_rect(draw, inner, (255, 220, 180), (180, 200, 220))
        draw_person_silhouette(draw, ix0 + iw // 3, iy0 + ih // 2, 1.6, "right", False)
        draw_ad_bottle(draw, ix0 + iw // 3 + 35, iy0 + ih // 2 - 30, 55)
    elif n == 13:
        gradient_rect(draw, inner, SKY_TOP, (150, 190, 140))
        draw.rectangle([ix0, iy1 - ih // 4, ix1, iy1], fill=(160, 160, 150))
        draw_person_silhouette(draw, ix0 + iw // 2, iy1 - ih // 4 - 30, 0.8, "right", False)
        draw.rectangle(
            [ix1 - iw // 4, iy1 - ih // 3, ix1 - iw // 4 + 15, iy1 - ih // 3 + 25],
            fill=(200, 50, 50),
        )
        draw_arrow(draw, (ix0 + iw // 2, iy1 - 50), (ix0 + iw // 2, iy0 + ih // 2), (80, 120, 200))
    elif n == 14:
        draw.rectangle(inner, fill=(200, 205, 210))
        draw.rectangle([ix0, iy1 - 50, ix1, iy1], fill=(170, 175, 180))
        draw_ad_bottle(draw, ix0 + iw // 2, iy1 - 70, 75, True)
    elif n == 15:
        gradient_rect(draw, inner, BRAND_GREEN_LIGHT, (255, 255, 255))
        draw_ad_bottle(draw, ix0 + iw // 2, iy0 + ih // 2, 130, True)
        f = load_font(18, True)
        draw.text(
            (ix0 + 20, iy1 - 45),
            "有些甜，别等晒干才记得喝。",
            fill=BRAND_GREEN,
            font=f,
        )

    draw.rectangle(inner, outline=FRAME_BORDER, width=2)
    draw_thirds(draw, inner)


def wrap_text(text: str, width: int, font: ImageFont.FreeTypeFont) -> list[str]:
    # 近似：中文按字符数折行
    chars = max(12, width // (font.size // 2 + 2))
    lines: list[str] = []
    for para in text.split("\n"):
        lines.extend(textwrap.wrap(para, width=chars) or [""])
    return lines


def render_storyboard_page(shot: Shot) -> Image.Image:
    W, H = 2480, 1754  # A4 landscape @300dpi
    img = Image.new("RGB", (W, H), PANEL_BG)
    draw = ImageDraw.Draw(img)

    title_f = load_font(36, True)
    meta_f = load_font(22)
    body_f = load_font(20)
    small_f = load_font(18)

    draw.text((60, 40), f"镜 {shot.no:02d}", fill=INK, font=title_f)
    meta = f"{shot.scene}  |  {shot.shot_size}  |  {shot.angle}  |  {shot.movement}  |  {shot.duration}"
    draw.text((60, 95), meta, fill=INK_MUTED, font=meta_f)

    # 画面区 16:9
    fw, fh = 1100, 620
    fx, fy = 60, 150
    frame_box = (fx, fy, fx + fw, fy + fh)
    draw.rectangle(frame_box, fill=(25, 28, 32), outline=FRAME_BORDER, width=3)
    render_shot_frame(img, shot, (fx + 6, fy + 6, fx + fw - 6, fy + fh - 6))

    # 运动箭头标注
    if "跟" in shot.movement:
        draw_arrow(draw, (fx + 40, fy + fh + 15), (fx + fw - 40, fy + fh + 15), (200, 80, 80), 4)
        draw.text((fx, fy + fh + 25), "运动方向", fill=(200, 80, 80), font=small_f)
    if "拉" in shot.movement:
        draw_arrow(draw, (fx + fw - 40, fy + fh + 15), (fx + 40, fy + fh + 15), (80, 100, 200), 4)

    # 右侧信息栏
    rx = fx + fw + 50
    rw = W - rx - 60
    y = 150
    sections = [
        ("画面内容", shot.visual),
        ("声音 / 对白", shot.audio),
        ("拍摄备注", shot.note),
        ("机位示意", shot.camera_diagram),
    ]
    for label, content in sections:
        draw.text((rx, y), label, fill=BRAND_GREEN, font=load_font(22, True))
        y += 32
        for line in wrap_text(content, rw, body_f):
            draw.text((rx, y), line, fill=INK, font=body_f)
            y += 28
        y += 12

    # 底部品牌条
    draw.rectangle([0, H - 50, W, H], fill=BRAND_GREEN)
    draw.text(
        (60, H - 42),
        "娃哈哈 AD钙奶 · 广告分镜头脚本 · 《晒不干的一笔》",
        fill=(255, 255, 255),
        font=load_font(20, True),
    )
    draw.text((W - 320, H - 42), f"第 {shot.no} / {len(SHOTS)} 镜", fill=(255, 255, 255), font=meta_f)

    return img


def build_docx(path: Path) -> None:
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.shared import Pt, Cm

    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "微软雅黑"
    style.font.size = Pt(11)

    t = doc.add_heading("《晒不干的一笔》", 0)
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub = doc.add_paragraph("娃哈哈 AD钙奶 · 电视/新媒体广告策划书")
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_heading("一、广告赛事要求（网页截图）", level=1)
    doc.add_paragraph(
        "【说明】请将你所在课程/赛事的官方要求页面截图插入此处。"
        "本策划按常见高校《广播电视编导》期末广告拍摄作业标准撰写："
        "时长30-60秒、主题明确、结构完整、含分镜头脚本与实拍素材。"
    )

    doc.add_heading("二、成员分工", level=1)
    table = doc.add_table(rows=8, cols=2)
    table.style = "Table Grid"
    roles = [
        ("编剧", "（填写你的名字）— 故事创意、旁白文案"),
        ("分镜设计", "（你的名字）— 分镜绘制与镜头表"),
        ("导演", "（你的名字）— 现场调度、表演指导"),
        ("道具灯光", "同学A — 道具AD钙奶、白纸反光板、晾衣绳；自然光为主"),
        ("摄像", "同学B — 手机/单反拍摄、跟拍与固定机位"),
        ("演员", "男主：本人或同班同学；小孩：亲戚/邻居（镜4、13可选）"),
        ("剪辑特效", "（你的名字）— 剪映/PR剪辑、叠化、字幕"),
        ("制片统筹", "（可选）— 场地协调、天气备选日"),
    ]
    for i, (a, b) in enumerate(roles):
        table.rows[i].cells[0].text = a
        table.rows[i].cells[1].text = b

    doc.add_heading("三、故事剧本", level=1)
    script = """【片名】《晒不干的一笔》
【产品】娃哈哈 AD钙奶
【时长】约 45 秒
【调性】治愈 · 纪实 · 青春
【一句话梗概】
赶作业的大学生在校园里一路“晒干”情绪，直到操场看台上拧开那瓶侧袋里的 AD钙奶，才记起有些甜不必等成年。

【正文剧本】

（外景·晨）校园宿舍楼晾衣区。
风吹白衬衫，阳光很满。编导系男生林舟抱着三脚架匆匆经过，双肩包侧袋里，一瓶娃哈哈 AD钙奶随着步伐轻轻碰撞——他没有回头。

（外景·日）校道梧桐树影。
林舟边走边看手机，屏幕上弹出“作业截止今晚22:00”。光斑在地上被脚步切碎。一个穿红衣的小孩从身边跑过，喊了一声，林舟停了一瞬，又低头划掉通知。

（外景·日）操场看台。
空荡的座椅被日晒得发白。林舟终于坐下，风灌进领口。他伸手进侧袋，握住那瓶 AD钙奶，拧开，奶液在逆光里晃成一小片绿色的光。

（叠化·回忆）童年阳台，小手以同样的节奏晃着半瓶 AD钙奶，笑声很轻。

（回到现实）林舟喝一口，表情松下来。远处，红衣小孩再次追逐。他望向操场，像把某一笔潮湿的心事重新放回心里。

【旁白】（温柔男声，可自己录制）
“我们总忙着把情绪晒干收好……却忘了，有些甜，别等晒干才记得喝。”

【字幕定版】
有些甜，别等晒干才记得喝。
娃哈哈 AD钙奶

【创新点说明（给老师）】
① 以“晾晒/晒干”对应情绪压抑，用校园晾衣区、看台日光等户外实景完成隐喻，无需棚景。
② 产品不是结尾才出现——侧袋伏笔+拧瓶核心镜头，符合广告逻辑。
③ 与纳爱斯模板“光”的干扰不同，本片光是治愈线索，冲突来自“赶时间”的现代焦虑。
"""
    for para in script.split("\n"):
        doc.add_paragraph(para)

    doc.add_heading("四、分镜头脚本", level=1)
    st = doc.add_table(rows=1, cols=7)
    st.style = "Table Grid"
    hdr = ["镜号", "景别", "角度", "运镜", "画面内容", "时长", "备注"]
    for i, h in enumerate(hdr):
        st.rows[0].cells[i].text = h
    for s in SHOTS:
        row = st.add_row().cells
        row[0].text = str(s.no)
        row[1].text = s.shot_size
        row[2].text = s.angle
        row[3].text = s.movement
        row[4].text = s.visual
        row[5].text = s.duration
        row[6].text = s.note + " | " + s.audio

    doc.add_heading("五、拍摄执行手册（小白友好）", level=1)
    guide = """【户外场地】（均免费）
1. 宿舍区晾衣杆/阳台远景  2. 校道梧桐  3. 操场看台  4. 跑道远景

【最低道具清单】
娃哈哈AD钙奶 3瓶（1拍摄损耗、1备用、1静物）| 白衬衫1件 | 红衣T恤（小孩）| 手机 | 三脚架/稳定器（借）

【人员】男主1人 + 摄像1人 + 小孩（可选半天）共3-4人即可

【推荐时段】日出后1小时或日落前1小时（侧逆光）

【拍摄顺序】先空镜（镜1、7）→ 产品特写（9、10、14、15）→ 剧情（2-6、8、12）→ 小孩（4、13）→ 回忆（11可后期）

【安全】校道拍摄注意来往自行车；看台注意台阶。

【后期】剪映：叠化镜11；字幕镜15；BGM选轻柔吉他或钢琴，勿盖旁白。

【提交文件】
本文件夹含：Word策划书、分镜头PDF图册、单页PNG分镜、拍摄检查表.txt
"""
    for para in guide.split("\n"):
        doc.add_paragraph(para)

    doc.save(path)


def build_checklist(path: Path) -> None:
    lines = ["《晒不干的一笔》拍摄日检查表", "=" * 40, ""]
    for s in SHOTS:
        lines.append(f"□ 镜{s.no:02d} [{s.duration}] {s.scene} — {s.shot_size} / {s.movement}")
        lines.append(f"   画面: {s.visual[:60]}...")
        lines.append(f"   注意: {s.note[:50]}...")
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def render_cover_page() -> Image.Image:
    W, H = 2480, 1754
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    gradient_rect(draw, (0, 0, W, H // 2), BRAND_GREEN, BRAND_GREEN_LIGHT)
    gradient_rect(draw, (0, H // 2, W, H), SKY_BOTTOM, (255, 255, 255))
    draw_ad_bottle(draw, W // 2, H // 2 - 80, 200, True)
    draw.text(
        (W // 2 - 520, 120),
        "《晒不干的一笔》",
        fill=(255, 255, 255),
        font=load_font(72, True),
    )
    draw.text(
        (W // 2 - 380, 220),
        "娃哈哈 AD钙奶 · 广告策划与分镜头图册",
        fill=(255, 255, 255),
        font=load_font(36),
    )
    info = [
        "广播电视编导专业 · 期末广告拍摄作业",
        "外景为主 | 低预算可执行 | 共15镜 | 时长约45秒",
        "策划书：娃哈哈AD钙奶-广告策划书.docx",
        "分镜PDF：本分册 | 单页PNG：分镜头图_PNG 文件夹",
    ]
    y = H // 2 + 120
    for line in info:
        draw.text((W // 2 - 400, y), line, fill=INK, font=load_font(26))
        y += 42
    draw.rectangle([0, H - 50, W, H], fill=BRAND_GREEN)
    draw.text(
        (60, H - 42),
        "提交说明：将赛事要求网页截图插入 Word 第一节后一并上交",
        fill=(255, 255, 255),
        font=load_font(20),
    )
    return img


def render_index_page(thumbs: list[Image.Image]) -> Image.Image:
    W, H = 2480, 1754
    img = Image.new("RGB", (W, H), PANEL_BG)
    draw = ImageDraw.Draw(img)
    draw.text((60, 40), "分镜头总览 · 15镜一览", fill=INK, font=load_font(40, True))
    cols, rows = 5, 3
    tw, th = 420, 236
    margin_x, margin_y = 60, 120
    gap_x, gap_y = 30, 30
    for i, shot in enumerate(SHOTS):
        r, c = divmod(i, cols)
        x = margin_x + c * (tw + gap_x)
        y = margin_y + r * (th + gap_y + 36)
        thumb = thumbs[i].resize((tw, th))
        img.paste(thumb, (x, y))
        draw.rectangle([x, y, x + tw, y + th], outline=FRAME_BORDER, width=2)
        draw.text(
            (x, y + th + 6),
            f"镜{shot.no:02d} {shot.shot_size} {shot.duration}",
            fill=INK_MUTED,
            font=load_font(16),
        )
    draw.rectangle([0, H - 50, W, H], fill=BRAND_GREEN)
    draw.text(
        (60, H - 42),
        "拍摄顺序建议：1→7→9-10→14-15→2-6→8→12→4→13→11(后期)",
        fill=(255, 255, 255),
        font=load_font(20, True),
    )
    return img


def main() -> None:
    DESKTOP.mkdir(parents=True, exist_ok=True)
    sb_dir = DESKTOP / "分镜头图_PNG"
    sb_dir.mkdir(exist_ok=True)

    pages: list[Image.Image] = []
    for shot in SHOTS:
        page = render_storyboard_page(shot)
        pages.append(page)
        out_png = sb_dir / f"镜{shot.no:02d}_{shot.shot_size}.png"
        page.save(out_png, "PNG", dpi=(300, 300))
        print("saved", out_png)

    # 提取画面缩略用于总览
    thumbs: list[Image.Image] = []
    for p in pages:
        crop = p.crop((66, 156, 66 + 1088, 156 + 608))
        thumbs.append(crop)

    cover = render_cover_page()
    index = render_index_page(thumbs)
    cover.save(DESKTOP / "00_封面.png", "PNG", dpi=(300, 300))
    index.save(DESKTOP / "00_分镜总览.png", "PNG", dpi=(300, 300))

    pdf_path = DESKTOP / "分镜头脚本-专业绘制图册.pdf"
    all_pages = [cover, index] + pages
    rgb_pages = [p.convert("RGB") for p in all_pages]
    rgb_pages[0].save(
        pdf_path,
        "PDF",
        resolution=300.0,
        save_all=True,
        append_images=rgb_pages[1:],
    )
    print("saved", pdf_path)

    build_docx(DESKTOP / "娃哈哈AD钙奶-广告策划书.docx")
    build_checklist(DESKTOP / "拍摄日检查表.txt")

    # Markdown 备份
    md = DESKTOP / "广告策划书-娃哈哈AD钙奶.md"
    md.write_text(
        "# 《晒不干的一笔》娃哈哈AD钙奶广告策划\n\n详见 Word 与 PDF 分镜图册。\n",
        encoding="utf-8",
    )
    print("DONE →", DESKTOP)


if __name__ == "__main__":
    main()
