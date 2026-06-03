"""
Spotify 排行榜视频 UI 素材生成器 v2
- 超采样 4x 抗锯齿，边缘光滑
- 高精度圆角、阴影、光晕
- 玻璃拟态质感
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import os, math

# ============================================================
# 配置
# ============================================================
OUTPUT_DIR = os.path.join(os.environ["USERPROFILE"], "Desktop", "Spotify_UI_Kit_v2")
os.makedirs(OUTPUT_DIR, exist_ok=True)

SS = 2  # 超采样倍率 (2x 足够平滑)

# 品牌色
GREEN = (29, 185, 84)
GREEN_A = lambda a: (29, 185, 84, a)
WHITE = (255, 255, 255)
WHITE_A = lambda a: (255, 255, 255, a)
BLACK_A = lambda a: (0, 0, 0, a)
GOLD_A = lambda a: (255, 215, 0, a)

# ============================================================
# 字体
# ============================================================
def get_font(size, bold=False):
    try:
        p = r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc"
        return ImageFont.truetype(p, size)
    except:
        try:
            return ImageFont.truetype(r"C:\Windows\Fonts\simhei.ttf", size)
        except:
            return ImageFont.load_default()


# ============================================================
# 高质量绘图工具
# ============================================================
def ss_round_rect(draw, xy, r, fill=None, outline=None, ow=1):
    """超采样圆角矩形 - 通过二次绘制提升边缘"""
    x1, y1, x2, y2 = xy
    r = min(r, (x2 - x1) // 2, (y2 - y1) // 2)
    if fill:
        draw.rounded_rectangle(xy, radius=r, fill=fill)
    if outline:
        draw.rounded_rectangle(xy, radius=r, outline=outline, width=ow)


def glow(draw, cx, cy, r, color, spread=6, steps=5):
    """绘制光晕 (多次叠加)"""
    for i in range(steps):
        radius = r + spread * (steps - i)
        a = int((28 - i * 5) * (color[3] / 255 if len(color) > 3 else 1))
        if a > 0:
            draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
                         fill=(color[0], color[1], color[2], a))


def shadow_rect(w, h, r=16, blur=12, alpha=50):
    """生成带阴影的圆角矩形遮罩"""
    mask = Image.new("L", (w + blur * 2, h + blur * 2), 0)
    dm = ImageDraw.Draw(mask)
    dm.rounded_rectangle([blur, blur, w + blur, h + blur], radius=r, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(radius=blur))
    return mask


def apply_shadow(img, shadow_mask, offset=(0, 8), color=(0, 0, 0, 100)):
    """给图像添加投影"""
    sw, sh = shadow_mask.size
    shadow = Image.new("RGBA", (sw, sh), color)
    shadow.putalpha(ImageChops.multiply(shadow.split()[3], shadow_mask))
    result = Image.new("RGBA", (max(img.width, sw + abs(offset[0])),
                                max(img.height, sh + abs(offset[1]))), (0, 0, 0, 0))
    result.paste(shadow, (max(offset[0], 0), max(offset[1], 0)), shadow)
    blur_val = 12
    result.paste(img, (sw // 2 - blur_val, sh // 2 - blur_val), img)
    return result


# ============================================================
# 1. 主背景面板 - 玻璃拟态底栏
# ============================================================
def create_main_panel():
    W, H = 1920 * SS, 420 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 主背景 - 深色渐变
    for y in range(H):
        ratio = y / H
        r = int(10 * (1 - ratio) + 5 * ratio)
        g = int(10 * (1 - ratio) + 5 * ratio)
        b = int(15 * (1 - ratio) + 10 * ratio)
        a = int(130 * (1 - ratio) + 200 * ratio)
        draw.line([(0, y), (W, y)], fill=(r, g, b, a))

    # 玻璃拟态高光条纹 (顶部)
    for i in range(SS * 3):
        a = 12 - i * 3
        if a > 0:
            draw.line([(int(W * 0.05), i), (int(W * 0.95), i)], fill=WHITE_A(a))

    # 顶部绿色发光边框
    glow_y = SS * 2
    for i in range(SS * 4):
        w = i
        a = 40 - i * 8
        if a > 0:
            draw.line([(int(W * 0.02) - w, glow_y), (int(W * 0.98) + w, glow_y)],
                      fill=GREEN_A(max(a, 0)))

    # 主发光线
    draw.line([(int(W * 0.02), glow_y), (int(W * 0.98), glow_y)],
              fill=GREEN_A(180), width=SS * 2)

    # 左右端点光晕
    for cx in [int(W * 0.02), int(W * 0.98)]:
        draw.ellipse([cx - SS * 10, glow_y - SS * 8, cx + SS * 10, glow_y + SS * 8],
                     fill=GREEN_A(40))

    # 底部柔光
    draw.ellipse([W // 2 - W // 4, H - SS * 60, W // 2 + W // 4, H + SS * 40],
                 fill=GREEN_A(12))

    # 面板底部细边
    draw.line([(0, H - 1), (W, H - 1)], fill=WHITE_A(5))

    # 缩小到原始尺寸
    if SS > 1:
        img = img.resize((1920, 420), Image.LANCZOS)

    return img


# ============================================================
# 2. 专辑封面框 - 带阴影和装饰
# ============================================================
def create_album_frame():
    S = 240 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    m = SS * 10
    r = SS * 18
    inner = S - m * 2

    # 外发光多层
    for i in range(6):
        off = i * SS * 3
        a = 20 - i * 3
        ss_round_rect(draw,
                      [m - off, m - off, S - m + off, S - m + off],
                      r + off,
                      outline=GREEN_A(max(a, 0)), ow=SS)

    # 主框 - 半透明底 + 边框
    ss_round_rect(draw, [m, m, S - m, S - m], r,
                  fill=BLACK_A(100), outline=WHITE_A(30), ow=SS)

    # 内部细微渐变
    inner_rect = [m + SS * 6, m + SS * 6, S - m - SS * 6, S - m - SS * 6]
    ss_round_rect(draw, inner_rect, r // 2, fill=BLACK_A(40))

    # 右下角绿色装饰
    cm = S - m - SS * 8
    for i in range(3):
        d = SS * (3 + i * 5)
        sz = SS * 4
        draw.ellipse([cm + d, S - m - sz, cm + d + sz, S - m], fill=GREEN_A(60 - i * 15))

    # 底部绿色短线
    lx1 = m + SS * 15
    lx2 = m + SS * 60
    draw.line([(lx1, S - SS * 4), (lx2, S - SS * 4)], fill=GREEN_A(120), width=SS * 2)
    draw.line([(lx1, S - SS * 3), (lx2 - SS * 10, S - SS * 3)], fill=GREEN_A(40), width=SS)

    # 中央播放装饰图标 (半透明)
    cx, cy = S // 2, S // 2
    draw.ellipse([cx - SS * 18, cy - SS * 18, cx + SS * 18, cy + SS * 18],
                 outline=WHITE_A(25), width=SS)
    tri = [
        (cx - SS * 5, cy - SS * 8),
        (cx - SS * 5, cy + SS * 8),
        (cx + SS * 10, cy)
    ]
    draw.polygon(tri, fill=WHITE_A(35))

    if SS > 1:
        img = img.resize((240, 240), Image.LANCZOS)
    return img


# ============================================================
# 3. 排名徽章 - 带弧形进度环
# ============================================================
def create_rank_badge():
    S = 120 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = S // 2, S // 2
    R = SS * 44

    # 多层光晕
    for i in range(5):
        gr = R + SS * (4 + i * 5)
        a = 40 - i * 7
        draw.ellipse([cx - gr, cy - gr, cx + gr, cy + gr], fill=GREEN_A(max(a, 0)))

    # 主圆形
    draw.ellipse([cx - R, cy - R, cx + R, cy + R], fill=BLACK_A(170))
    draw.ellipse([cx - R, cy - R, cx + R, cy + R], outline=WHITE_A(35), width=SS)

    # 内圈
    inner_R = R - SS * 6
    draw.ellipse([cx - inner_R, cy - inner_R, cx + inner_R, cy + inner_R],
                 outline=WHITE_A(10), width=SS)

    # 绿色弧形进度环 (约 210度 到 330度)
    for a_deg in range(200, 340):
        rad = a_deg * math.pi / 180
        a_alpha = int(160 - abs(a_deg - 270) * 1.2)
        for w in range(SS * 2):
            px = cx + (inner_R - w) * math.cos(rad)
            py = cy + (inner_R - w) * math.sin(rad)
            draw.point((px, py), fill=GREEN_A(max(a_alpha, 20)))

    # 弧形端点亮点
    for a_deg in [200, 340]:
        rad = a_deg * math.pi / 180
        px = cx + (inner_R - SS) * math.cos(rad)
        py = cy + (inner_R - SS) * math.sin(rad)
        draw.ellipse([px - SS * 2, py - SS * 2, px + SS * 2, py + SS * 2], fill=GREEN_A(200))

    if SS > 1:
        img = img.resize((120, 120), Image.LANCZOS)
    return img


# ============================================================
# 4. 趋势指示器
# ============================================================
def create_trend(direction):
    S = 100 * SS  # 正方形
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = S // 2, S // 2
    R = SS * 22

    if direction == "up":
        bg = GREEN_A(25)
        border = GREEN_A(70)
        arrow = GREEN
    elif direction == "down":
        bg = (255, 68, 68, int(25 * SS))
        border = (255, 68, 68, int(70 * SS))
        arrow = (255, 68, 68, 255)
    else:
        bg = WHITE_A(15)
        border = WHITE_A(40)
        arrow = (180, 180, 180, 255)

    # 圆底
    draw.ellipse([cx - R, cy - R, cx + R, cy + R], fill=bg)
    draw.ellipse([cx - R, cy - R, cx + R, cy + R], outline=border, width=SS)

    # 箭头
    if direction == "up":
        pts = [(cx, cy - SS * 8), (cx - SS * 7, cy + SS * 2), (cx + SS * 7, cy + SS * 2)]
        draw.polygon(pts, fill=arrow)
        draw.line([(cx, cy - SS * 8), (cx, cy + SS * 12)], fill=arrow, width=SS * 2)
    elif direction == "down":
        pts = [(cx, cy + SS * 8), (cx - SS * 7, cy - SS * 2), (cx + SS * 7, cy - SS * 2)]
        draw.polygon(pts, fill=arrow)
        draw.line([(cx, cy + SS * 8), (cx, cy - SS * 12)], fill=arrow, width=SS * 2)
    else:
        draw.line([(cx - SS * 8, cy), (cx + SS * 8, cy)], fill=arrow, width=SS * 2)

    if SS > 1:
        img = img.resize((100, 100), Image.LANCZOS)
    return img


# ============================================================
# 5. 标题卡片 (歌名+歌手)
# ============================================================
def create_title_card():
    W, H = 620 * SS, 130 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    r = SS * 14

    # 卡片背景
    ss_round_rect(draw, [0, 0, W, H], r, fill=BLACK_A(30))
    ss_round_rect(draw, [0, 0, W, H], r, outline=WHITE_A(12), ow=SS)

    # 左侧绿色装饰条 (多层圆点)
    for i in range(4):
        x = SS * 10
        y0 = SS * 25 + i * SS * 16
        a = 80 - i * 12
        draw.ellipse([x, y0, x + SS * 4, y0 + SS * 4], fill=GREEN_A(max(a, 20)))

    # 底部装饰点
    for i in range(5):
        dx = SS * (30 + i * 28)
        a = 25 - i * 4
        draw.ellipse([dx, H - SS * 14, dx + SS * 3, H - SS * 11], fill=WHITE_A(max(a, 5)))

    if SS > 1:
        img = img.resize((620, 130), Image.LANCZOS)
    return img


# ============================================================
# 6. 数据统计卡片 (两列四行)
# ============================================================
def create_stats_card():
    W, H = 600 * SS, 220 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    r = SS * 14

    # 卡片背景
    ss_round_rect(draw, [0, 0, W, H], r, fill=BLACK_A(25))
    ss_round_rect(draw, [0, 0, W, H], r, outline=WHITE_A(10), ow=SS)

    # 分割线 (竖向中线)
    cx = W // 2
    draw.line([(cx, SS * 20), (cx, H - SS * 20)], fill=WHITE_A(6), width=SS)

    # 横向分割
    y_half = H // 2
    draw.line([(SS * 15, y_half), (W - SS * 15, y_half)], fill=WHITE_A(6), width=SS)

    # 四角小装饰
    for (x, y) in [(SS * 10, SS * 10), (W - SS * 10, SS * 10),
                   (SS * 10, H - SS * 10), (W - SS * 10, H - SS * 10)]:
        draw.ellipse([x - SS, y - SS, x + SS, y + SS], fill=WHITE_A(18))

    # 顶部绿色装饰线
    draw.line([(SS * 20, SS * 3), (W - SS * 20, SS * 3)], fill=GREEN_A(60), width=SS)

    if SS > 1:
        img = img.resize((600, 220), Image.LANCZOS)
    return img


# ============================================================
# 7. 冠军皇冠徽章
# ============================================================
def create_crown():
    S = 80 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = S // 2, S // 2

    # 金色光晕
    for i in range(4):
        r = SS * (20 + i * 6)
        a = 50 - i * 10
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD_A(max(a, 0)))

    # 底圆
    R = SS * 24
    draw.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(40, 25, 0, 220))
    draw.ellipse([cx - R, cy - R, cx + R, cy + R], outline=GOLD_A(120), width=SS)

    # 皇冠形状
    pts = [
        (cx - SS * 12, cy + SS * 2),     # 左下
        (cx - SS * 12, cy - SS * 4),
        (cx - SS * 7, cy - SS * 1),      # 左凹
        (cx - SS * 3, cy - SS * 12),     # 左尖
        (cx, cy - SS * 3),               # 中凹
        (cx + SS * 3, cy - SS * 12),     # 右尖
        (cx + SS * 7, cy - SS * 1),      # 右凹
        (cx + SS * 12, cy - SS * 4),
        (cx + SS * 12, cy + SS * 2),     # 右下
    ]
    draw.polygon(pts, fill=GOLD_A(220))

    # 宝石
    gems = [
        (cx - SS * 6, cy + SS * 1, (255, 60, 60, 200)),
        (cx, cy + SS * 4, (60, 180, 255, 200)),
        (cx + SS * 6, cy + SS * 1, (255, 100, 100, 200)),
    ]
    for gx, gy, gc in gems:
        draw.ellipse([gx - SS * 2, gy - SS * 2, gx + SS * 2, gy + SS * 2], fill=gc)
        # 高光
        draw.ellipse([gx - SS, gy - SS, gx + SS // 2, gy + SS // 2], fill=WHITE_A(120))

    if SS > 1:
        img = img.resize((80, 80), Image.LANCZOS)
    return img


# ============================================================
# 8. 分隔线
# ============================================================
def create_divider():
    H = 100 * SS
    W = 24 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx = W // 2

    # 竖线
    draw.line([(cx, SS * 5), (cx, H - SS * 5)], fill=WHITE_A(15), width=SS)
    # 端点
    draw.ellipse([cx - SS * 2, SS * 5 - SS * 2, cx + SS * 2, SS * 5 + SS * 2], fill=WHITE_A(20))
    draw.ellipse([cx - SS * 2, H - SS * 5 - SS * 2, cx + SS * 2, H - SS * 5 + SS * 2], fill=WHITE_A(20))

    # 中点绿色圆
    draw.ellipse([cx - SS * 3, H // 2 - SS * 3, cx + SS * 3, H // 2 + SS * 3], fill=GREEN_A(60))
    draw.ellipse([cx - SS * 2, H // 2 - SS * 2, cx + SS * 2, H // 2 + SS * 2], fill=GREEN_A(100))

    if SS > 1:
        img = img.resize((24, 100), Image.LANCZOS)
    return img


# ============================================================
# 9. 标签底框
# ============================================================
def create_tag():
    W, H = 170 * SS, 44 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    r = SS * 22
    ss_round_rect(draw, [0, 0, W, H], r, fill=GREEN_A(25), outline=GREEN_A(50), ow=SS)

    # 内部高光
    ss_round_rect(draw, [SS * 3, SS * 2, W - SS * 3, H // 2], r // 2, fill=WHITE_A(6))

    if SS > 1:
        img = img.resize((170, 44), Image.LANCZOS)
    return img


# ============================================================
# 10. 文字装饰元素（排行榜词条底框）
# ============================================================
def create_list_item():
    """排名列表项的底框 - 可复用"""
    W, H = 700 * SS, 64 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    r = SS * 10
    ss_round_rect(draw, [0, 0, W, H], r, fill=BLACK_A(20))
    ss_round_rect(draw, [0, 0, W, H], r, outline=WHITE_A(8), ow=SS)

    # 左侧排名序号装饰位
    draw.ellipse([SS * 12, SS * 12, SS * 12 + SS * 6, SS * 12 + SS * 6], fill=GREEN_A(60))

    if SS > 1:
        img = img.resize((700, 64), Image.LANCZOS)
    return img


# ============================================================
# 11. 完整布局参考 (1920x1080)
# ============================================================
def create_reference():
    W, H = 1920, 1080
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # --- 底层 MV 模拟 (极淡暗角，示意 MV 可见) ---
    for y in range(H):
        ratio = y / H
        a = int(20 * (1 - abs(ratio - 0.5) * 2))
        draw.line([(0, y), (W, y)], fill=(0, 0, 0, a))

    # 文字: MV 画面区域示意
    font_info = get_font(22)
    draw.text((50, 30), "MV 画面区域 (透过 UI 可见)", font=font_info, fill=WHITE_A(50))
    draw.text((W - 300, 30), "MV 画面区域 (透过 UI 可见)", font=font_info, fill=WHITE_A(50))

    # --- 组合主面板 ---
    panel_y = H - 420
    panel = create_main_panel()
    img.paste(panel, (0, panel_y), panel)

    # --- 专辑封面框 ---
    af = create_album_frame()
    img.paste(af, (60, panel_y + 90), af)

    # --- 排名徽章 ---
    rb = create_rank_badge()
    img.paste(rb, (320, panel_y + 85), rb)

    # --- 趋势 (位于排名右侧) ---
    tu = create_trend("up")
    img.paste(tu, (320 + 120 + 20, panel_y + 85), tu)

    # --- 标题卡片 ---
    tc = create_title_card()
    img.paste(tc, (500, panel_y + 55), tc)

    # --- 统计卡片1 (播放数据) ---
    sc1 = create_stats_card()
    img.paste(sc1, (500, panel_y + 200), sc1)

    # --- 分隔线 ---
    dv = create_divider()
    img.paste(dv, (1120, panel_y + 100), dv)

    # --- 统计卡片2 (榜单数据) ---
    sc2 = create_stats_card()
    img.paste(sc2, (1160, panel_y + 85), sc2)

    # --- 冠军徽章 ---
    cr = create_crown()
    img.paste(cr, (1160 + 600 + 20, panel_y + 90), cr)

    # --- 标签 ---
    tg = create_tag()
    img.paste(tg, (1160 + 600 + 20 + 90, panel_y + 100), tg)

    # ========== 标注 11 条信息位置 ==========
    ft = get_font(34, bold=True)
    fm = get_font(26)
    fs = get_font(20)
    fx = get_font(17)

    labels = [
        # (text, x, y, font, color)
        ("1 歌名", 530, panel_y + 63, ft, WHITE),
        ("2 歌手名", 535, panel_y + 100, fm, WHITE_A(180)),
        ("6 今日排名", 340, panel_y + 140, fs, WHITE_A(160)),
        ("7 排名变化", 385, panel_y + 163, fx, GREEN),
        ("4 今日播放量", 1120, panel_y + 93, fm, WHITE_A(180)),
        ("5 较昨日变化", 1130, panel_y + 128, fx, GREEN),
        ("3 总播放量", 1120, panel_y + 170, fm, WHITE_A(180)),
        ("8 历史最高排名", 1270, panel_y + 93, fm, WHITE_A(160)),
        ("9 在榜天数", 1270, panel_y + 128, fx, WHITE_A(130)),
        ("10 发行日期", 1270, panel_y + 158, fx, WHITE_A(130)),
        ("11 冠军天数", 1270, panel_y + 188, fx, GOLD_A(200)),
    ]

    for txt, x, y, fn, cl in labels:
        draw.text((x, y), txt, font=fn, fill=cl)

    # --- 底部索引表 ---
    ly = H - 35
    legend = ("1-歌名  2-歌手  3-总播放量  4-今日播放量  5-较昨日变化  "
              "6-今日排名  7-排名变化  8-历史最高  9-在榜天数  10-发行日期  11-冠军天数")
    draw.text((60, ly), legend, font=fx, fill=WHITE_A(60))

    # --- 右上角 "可复用" 标记 ---
    draw.text((W - 200, H - 35), "专辑榜 | 歌手榜 通用", font=fx, fill=WHITE_A(50))

    return img


# ============================================================
# 主程序
# ============================================================
def main():
    print("Generating Spotify UI Kit v2 (super-sampled, smooth edges)...")
    print(f"Output: {OUTPUT_DIR}\n")

    save = lambda img, name: (img.save(os.path.join(OUTPUT_DIR, name), "PNG"),
                               print(f"  [OK] {name}"))

    save(create_main_panel(),    "1_主面板_bg_panel.png")
    save(create_album_frame(),   "2_专辑封面框_album_frame.png")
    save(create_rank_badge(),    "3_排名徽章_rank_badge.png")
    save(create_trend("up"),     "4a_趋势上升_trend_up.png")
    save(create_trend("down"),   "4b_趋势下降_trend_down.png")
    save(create_trend("flat"),   "4c_趋势持平_trend_flat.png")
    save(create_title_card(),    "5_歌名歌手卡_title_card.png")
    save(create_stats_card(),    "6_数据统计卡_stats_card.png")
    save(create_crown(),         "7_冠军皇冠_crown_badge.png")
    save(create_divider(),       "8_装饰分隔线_divider.png")
    save(create_tag(),           "9_信息标签底框_tag_badge.png")
    save(create_list_item(),     "10_排行条目底框_list_item.png")
    save(create_reference(),     "00_参考样式_完整布局.png")

    print(f"\nDone! 13 files -> {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
