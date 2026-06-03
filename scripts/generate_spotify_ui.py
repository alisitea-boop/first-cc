"""
Spotify 每日排行榜视频 UI 素材生成器
生成半透明 PNG UI 元素，可直接拖入剪映/PR 使用
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

# ============================================================
# 配置
# ============================================================
OUTPUT_DIR = os.path.join(os.environ["USERPROFILE"], "Desktop", "Spotify_UI_Kit")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 品牌色
SPOTIFY_GREEN = (29, 185, 84, 255)
GREEN_SOFT = (29, 185, 84, 80)
GREEN_GLOW = (29, 185, 84, 40)

# 暗色半透明 (玻璃拟态)
BG_PANEL = (8, 8, 12, 200)       # 主面板底色
BG_PANEL_TOP = (8, 8, 12, 160)   # 面板上部（渐变用）
CARD_BG = (255, 255, 255, 20)    # 卡片背景
CARD_BG_HOVER = (255, 255, 255, 35)
BORDER_LIGHT = (255, 255, 255, 20)
BORDER_ACCENT = (29, 185, 84, 120)

# 文字色
TEXT_WHITE = (255, 255, 255, 255)
TEXT_MUTED = (255, 255, 255, 180)
TEXT_DIM = (255, 255, 255, 120)
TEXT_VERY_DIM = (255, 255, 255, 70)

# 趋势色
TREND_UP = (29, 185, 84, 255)
TREND_DOWN = (255, 80, 80, 255)
TREND_FLAT = (180, 180, 180, 255)
GOLD = (255, 215, 0, 255)

# ============================================================
# 字体加载
# ============================================================
def get_font(size, bold=False):
    """加载中文字体"""
    try:
        if bold:
            return ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc", size)
        return ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", size)
    except:
        try:
            return ImageFont.truetype(r"C:\Windows\Fonts\simhei.ttf", size)
        except:
            return ImageFont.load_default()


# ============================================================
# 绘图工具函数
# ============================================================
def rounded_rect(draw, xy, radius, fill=None, outline=None, width=1):
    """绘制圆角矩形"""
    x1, y1, x2, y2 = xy
    r = min(radius, (x2 - x1) // 2, (y2 - y1) // 2)

    if fill:
        draw.rounded_rectangle(xy, radius=r, fill=fill)
    if outline:
        draw.rounded_rectangle(xy, radius=r, outline=outline, width=width)


def draw_gradient_bar(draw, xy, color_top, color_bottom, radius=0):
    """绘制垂直渐变矩形"""
    x1, y1, x2, y2 = xy
    steps = max(1, y2 - y1)
    for i in range(steps):
        ratio = i / steps
        r = int(color_top[0] * (1 - ratio) + color_bottom[0] * ratio)
        g = int(color_top[1] * (1 - ratio) + color_bottom[1] * ratio)
        b = int(color_top[2] * (1 - ratio) + color_bottom[2] * ratio)
        a = int(color_top[3] * (1 - ratio) + color_bottom[3] * ratio)
        if a > 0:
            draw.line([(x1, y1 + i), (x2 - 1, y1 + i)], fill=(r, g, b, a))


def draw_glow(draw, cx, cy, radius, color, alpha_steps=5):
    """绘制光晕效果"""
    for i in range(alpha_steps):
        r = radius + i * 6
        a = int(alpha_steps - i - 1) * 8
        if a > 0:
            c = (color[0], color[1], color[2], min(a, color[3] if len(color) > 3 else a))
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)


def save_png(img, name):
    """保存 PNG 并打印路径"""
    path = os.path.join(OUTPUT_DIR, name)
    img.save(path, "PNG")
    print(f"  [OK] {name}")
    return path


# ============================================================
# 1. 主背景面板 (Main Bottom Panel)
# ============================================================
def create_main_panel():
    W, H = 1920, 400
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 渐变背景
    draw_gradient_bar(draw, (0, 0, W, H), BG_PANEL_TOP, BG_PANEL)

    # 顶部发光线条
    for i in range(3):
        a = 30 - i * 8
        if a > 0:
            draw.line([(80, i), (W - 80, i)], fill=(29, 185, 84, a), width=1 if i == 2 else 2)

    # 顶角装饰 - 左右两个小光点
    draw.ellipse([78, -3, 82, 1], fill=(29, 185, 84, 60))
    draw.ellipse([W - 82, -3, W - 78, 1], fill=(29, 185, 84, 60))

    # 底部细微光晕
    draw.ellipse([W // 2 - 300, H - 40, W // 2 + 300, H + 20], fill=(29, 185, 84, 15))

    return img


# ============================================================
# 2. 专辑封面框 (Album Cover Frame)
# ============================================================
def create_album_frame():
    S = 240
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    margin = 8
    r = 18

    # 外层阴影/光晕
    for i in range(4):
        offset = i * 3
        a = 25 - i * 5
        if a > 0:
            draw.rounded_rectangle(
                [margin - offset, margin - offset, S - margin + offset, S - margin + offset],
                radius=r + offset,
                outline=(29, 185, 84, a if a > 0 else 0),
                width=1
            )

    # 主边框 (白色半透明)
    draw.rounded_rectangle(
        [margin, margin, S - margin, S - margin],
        radius=r,
        outline=BORDER_LIGHT,
        width=2
    )

    # 右下角绿色装饰角
    deco_size = 30
    points = [
        (S - margin - deco_size, S - margin - 5),
        (S - margin - 5, S - margin - 5),
        (S - margin - 5, S - margin - deco_size),
    ]
    for i, p in enumerate(points):
        draw.ellipse([p[0] - 2, p[1] - 2, p[0] + 2, p[1] + 2], fill=GREEN_SOFT)

    # 底部淡淡的绿色线
    draw.line(
        [margin + 20, S - 3, margin + 80, S - 3],
        fill=GREEN_SOFT, width=2
    )

    # 中间播放图标暗示（小三角装饰）
    cx, cy = S // 2, S // 2
    # 外圈
    draw.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], outline=(255, 255, 255, 30), width=1)
    # 三角
    triangle = [
        (cx - 6, cy - 9),
        (cx - 6, cy + 9),
        (cx + 11, cy)
    ]
    draw.polygon(triangle, fill=(255, 255, 255, 40))

    return img


# ============================================================
# 3. 排名徽章 (Rank Badge)
# ============================================================
def create_rank_badge():
    S = 120
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = S // 2, S // 2
    r = 45  # 圆半径

    # 光晕
    draw_glow(draw, cx, cy, r, SPOTIFY_GREEN, 4)

    # 主圆
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 0, 0, 160))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255, 40), width=2)

    # 底部绿色弧线（约 120 度）
    for angle in range(210, 330):
        rad = angle * 3.14159 / 180
        px = cx + (r - 4) * math.cos(rad)
        py = cy + (r - 4) * math.sin(rad)
        a = 80 - abs(angle - 270) * 0.5
        if a > 0:
            draw.point((px, py), fill=(29, 185, 84, int(a)))

    return img


# ============================================================
# 4. 趋势指示器 (Trend Indicators)
# ============================================================
def create_trend_indicator(direction):
    """direction: 'up', 'down', or 'flat'"""
    if direction == "up":
        H, W = 60, 80
        color = TREND_UP
    elif direction == "down":
        H, W = 60, 80
        color = TREND_DOWN
    else:
        H, W = 50, 70
        color = TREND_FLAT

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = W // 2, H // 2

    if direction == "up":
        # 向上箭头 + 背景圆
        draw.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(29, 185, 84, 30))
        draw.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], outline=(29, 185, 84, 80), width=1)
        # 箭头
        points = [(cx, cy - 10), (cx - 9, cy + 2), (cx + 9, cy + 2)]
        draw.polygon(points, fill=color)
        draw.line([(cx, cy - 10), (cx, cy + 14)], fill=color, width=3)

    elif direction == "down":
        draw.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(255, 80, 80, 30))
        draw.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], outline=(255, 80, 80, 80), width=1)
        points = [(cx, cy + 10), (cx - 9, cy - 2), (cx + 9, cy - 2)]
        draw.polygon(points, fill=color)
        draw.line([(cx, cy + 10), (cx, cy - 14)], fill=color, width=3)

    else:
        draw.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=(180, 180, 180, 25))
        draw.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], outline=(180, 180, 180, 70), width=1)
        draw.line([(cx - 10, cy), (cx + 10, cy)], fill=color, width=3)

    return img


# ============================================================
# 5. 标题+歌手 装饰卡片 (Title Card)
# ============================================================
def create_title_card():
    W, H = 620, 130
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 卡片背景
    rounded_rect(draw, (0, 0, W, H), 14, fill=CARD_BG, outline=BORDER_LIGHT, width=1)

    # 左侧绿色装饰条
    for i in range(4):
        a = 60 - i * 10
        y_offset = i * 15
        draw.rounded_rectangle(
            [6, 25 + y_offset, 8, 30 + y_offset],
            radius=2,
            fill=(29, 185, 84, a if a > 0 else 0)
        )

    # 底部装饰点
    for i in range(3):
        x = 40 + i * 30
        draw.ellipse([x, H - 18, x + 4, H - 14], fill=(255, 255, 255, 20 - i * 5))

    return img


# ============================================================
# 6. 统计数据卡片 (Stats Panel)
# ============================================================
def create_stats_card():
    W, H = 580, 200
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 卡片背景
    rounded_rect(draw, (0, 0, W, H), 14, fill=CARD_BG, outline=BORDER_LIGHT, width=1)

    # 网格装饰线 (分割线)
    draw.line([(0, H // 2), (W, H // 2)], fill=(255, 255, 255, 8), width=1)
    draw.line([(W // 2, 0), (W // 2, H)], fill=(255, 255, 255, 8), width=1)

    # 四个角的小装饰
    corners = [(8, 8), (W - 8, 8), (8, H - 8), (W - 8, H - 8)]
    for cx, cy in corners:
        draw.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 255, 255, 20))

    return img


# ============================================================
# 7. 冠军皇冠徽章 (Crown Badge)
# ============================================================
def create_crown_badge():
    S = 80
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx, cy = S // 2, S // 2

    # 背景圆 - 金色的光晕
    draw_glow(draw, cx, cy, 25, GOLD, 3)
    draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(30, 20, 0, 200))
    draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=(255, 215, 0, 150), width=2)

    # 皇冠图案 (简化)
    crown_points = [
        (cx - 15, cy + 10),  # 左下
        (cx - 15, cy - 5),
        (cx - 10, cy - 2),
        (cx - 5, cy - 12),   # 左尖
        (cx, cy - 5),
        (cx + 5, cy - 12),   # 右尖
        (cx + 10, cy - 2),
        (cx + 15, cy - 5),
        (cx + 15, cy + 10),  # 右下
    ]
    draw.polygon(crown_points, fill=(255, 215, 0, 230))

    # 宝石装饰
    gem_colors = [(255, 50, 50, 200), (50, 200, 255, 200), (255, 100, 100, 200)]
    for i, gc in enumerate(gem_colors):
        gx = cx - 8 + i * 8
        gy = cy + 4
        draw.ellipse([gx - 3, gy - 3, gx + 3, gy + 3], fill=gc)

    return img


# ============================================================
# 8. 装饰分隔线 (Divider)
# ============================================================
def create_divider():
    H = 120
    W = 20
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    cx = W // 2

    # 竖线
    draw.line([(cx, 10), (cx, H - 10)], fill=(255, 255, 255, 20), width=1)

    # 中间圆点
    draw.ellipse([cx - 3, H // 2 - 3, cx + 3, H // 2 + 3], fill=(29, 185, 84, 60))

    return img


# ============================================================
# 9. 信息标签底框 (Tag Badge)
# ============================================================
def create_tag_badge():
    """通用标签背景，可用于 '在榜X天' '冠军X天' 等"""
    W, H = 160, 42
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    rounded_rect(draw, (0, 0, W, H), 21, fill=(29, 185, 84, 30), outline=(29, 185, 84, 60), width=1)

    return img


# ============================================================
# 10. 完整布局参考样式
# ============================================================
def create_reference_layout():
    """生成一张完整的参考布局 (1920x1080)，标注11条信息的展示位置"""
    W, H = 1920, 1080
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # ---- 主面板 ----
    panel = create_main_panel()
    img.paste(panel, (0, H - 400), panel)

    # ---- 专辑封面框 ----
    album = create_album_frame()
    img.paste(album, (60, H - 400 + 80), album)

    # ---- 排名徽章 ----
    rank = create_rank_badge()
    img.paste(rank, (320, H - 400 + 70), rank)

    # ---- 标题卡片 ----
    title_card = create_title_card()
    img.paste(title_card, (460, H - 400 + 55), title_card)

    # ---- 趋势指示器 (上) ----
    trend = create_trend_indicator("up")
    img.paste(trend, (460 + 620 + 30, H - 400 + 68), trend)

    # ---- 统计卡片 ----
    stats = create_stats_card()
    img.paste(stats, (460, H - 400 + 200), stats)

    # ---- 分隔线 ----
    div = create_divider()
    img.paste(div, (1100, H - 400 + 90), div)

    # ---- 右侧另一组统计 ----
    stats2 = create_stats_card()
    img.paste(stats2, (1130, H - 400 + 75), stats2)

    # ---- 冠军徽章 ----
    crown = create_crown_badge()
    img.paste(crown, (1130 + 580 + 30, H - 400 + 78), crown)

    # ---- 标签 ----
    tag = create_tag_badge()
    img.paste(tag, (1130 + 580 + 30 + 90, H - 400 + 88), tag)

    # ---- 标注文字 (说明11条信息的对应位置) ----
    font_large = get_font(42, bold=True)
    font_mid = get_font(28)
    font_small = get_font(22)
    font_tiny = get_font(18)

    # 参考文字渲染
    annotations = [
        # (text, x, y, font, color, max_width)
        ("[1] 歌名", 490, H - 400 + 65, font_large, TEXT_WHITE, 500),
        ("[2] 歌手名", 495, H - 400 + 115, font_mid, TEXT_MUTED, 500),
        ("[6] 今日排名", 340, H - 400 + 120, font_small, TEXT_MUTED, 200),
        ("[7] 排名变化", 335, H - 400 + 155, font_tiny, TREND_UP, 200),
        ("[4] 今日播放量", 1100, H - 400 + 85, font_mid, TEXT_MUTED, 200),
        ("[5] 较昨日变化", 1100, H - 400 + 122, font_tiny, TREND_UP, 200),
        ("[3] 总播放量", 1100, H - 400 + 152, font_mid, TEXT_MUTED, 200),
        ("[8] 历史最高排名", 1110, H - 400 + 185, font_tiny, TEXT_DIM, 200),
        ("[9] 在榜天数", 1300, H - 400 + 85, font_mid, TEXT_MUTED, 200),
        ("[10] 发行日期", 1300, H - 400 + 122, font_tiny, TEXT_DIM, 200),
        ("[11] 冠军天数", 1280, H - 400 + 152, font_mid, GOLD, 200),
    ]

    for text, x, y, font, color, mw in annotations:
        try:
            draw.text((x, y), text, font=font, fill=color)
        except:
            pass

    # 信息索引表（右下说明）
    legend_y = H - 80
    legend_items = [
        "① 歌名  ② 歌手  ③ 总播放量  ④ 今日播放量  ⑤ 较昨日变化",
        "⑥ 今日排名  ⑦ 排名变化  ⑧ 历史最高  ⑨ 在榜天数  ⑩ 发行日期  ⑪ 冠军天数"
    ]
    for i, item in enumerate(legend_items):
        try:
            draw.text((60, legend_y + i * 30), item, font=font_small, fill=TEXT_VERY_DIM)
        except:
            pass

    # 四个角落标注 "MV 画面区域"
    corner_font = get_font(24)
    for cx, cy, label in [(40, 40, "MV 画面区域 ← 可见"), (W - 280, 40, "MV 画面区域 ← 可见")]:
        try:
            draw.text((cx, cy), label, font=corner_font, fill=TEXT_VERY_DIM)
        except:
            pass

    return img


# ============================================================
# 主程序
# ============================================================
def main():
    print("[Spotify] 正在生成 Spotify 排行榜 UI 素材...")
    print(f"[输出目录] {OUTPUT_DIR}\n")

    # 1. 主背景面板
    img = create_main_panel()
    save_png(img, "1_主面板_bg_panel.png")

    # 2. 专辑封面框
    img = create_album_frame()
    save_png(img, "2_专辑封面框_album_frame.png")

    # 3. 排名徽章
    img = create_rank_badge()
    save_png(img, "3_排名徽章_rank_badge.png")

    # 4. 趋势指示器
    img = create_trend_indicator("up")
    save_png(img, "4a_趋势上升_trend_up.png")
    img = create_trend_indicator("down")
    save_png(img, "4b_趋势下降_trend_down.png")
    img = create_trend_indicator("flat")
    save_png(img, "4c_趋势持平_trend_flat.png")

    # 5. 标题卡片
    img = create_title_card()
    save_png(img, "5_歌名歌手卡_title_card.png")

    # 6. 统计卡片
    img = create_stats_card()
    save_png(img, "6_数据统计卡_stats_card.png")

    # 7. 冠军皇冠
    img = create_crown_badge()
    save_png(img, "7_冠军皇冠_crown_badge.png")

    # 8. 装饰分隔线
    img = create_divider()
    save_png(img, "8_装饰分隔线_divider.png")

    # 9. 标签底框
    img = create_tag_badge()
    save_png(img, "9_信息标签底框_tag_badge.png")

    # 10. 完整布局参考
    img = create_reference_layout()
    save_png(img, "00_参考样式_完整布局.png")

    print(f"\n[完成] 生成完毕! 共 12 个文件")
    print(f"[完成] 打开文件夹: {OUTPUT_DIR}")


if __name__ == "__main__":
    import math  # 用于 rank badge 的弧线计算
    main()
