"""
Spotify 排行榜 UI v3 - 极简高级感
设计哲学：文字即界面，留白即高级
"""
from PIL import Image, ImageDraw, ImageFont
import os, math

OUTPUT_DIR = os.path.join(os.environ["USERPROFILE"], "Desktop", "Spotify_UI_Kit")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 超采样
SS = 3

# ==== 调色板 ====
GREEN = (29, 185, 84)
RED = (255, 68, 68)
GOLD = (255, 215, 0)

W = lambda a: (255, 255, 255, min(a, 255))
B = lambda a: (0, 0, 0, min(a, 255))
G = lambda a: (29, 185, 84, min(a, 255))
R = lambda a: (255, 68, 68, min(a, 255))
Gl = lambda a: (255, 215, 0, min(a, 255))

# ==== 字体 ====
def font(size, bold=False):
    try:
        p = r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc"
        return ImageFont.truetype(p, size)
    except:
        return ImageFont.load_default()

# ==== 工具 ====
def rr(draw, xy, r, **kw):
    draw.rounded_rectangle(xy, radius=r, **kw)

def save(img, name):
    path = os.path.join(OUTPUT_DIR, name)
    img.save(path, "PNG")
    print(f"  [OK] {name}")

# ================================================================
# 1. 主面板 - 纯粹玻璃质感
# ================================================================
def make_panel():
    pw, ph = 1920 * SS, 340 * SS
    img = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 渐变背景 (从透明黑到实心黑)
    for y in range(ph):
        ratio = y / ph
        a = int(90 * (1 - ratio) + 210 * ratio)
        draw.line([(0, y), (pw, y)], fill=(5, 5, 8, min(a, 255)))

    # 顶部极细发光边
    for i in range(2):
        draw.line([(0, i), (pw, i)], fill=W(15 - i * 5))

    # 顶部绿色细线 (2px)
    draw.line([(int(pw * 0.03), SS * 2), (int(pw * 0.97), SS * 2)],
              fill=G(200), width=SS)

    # 顶部绿色线光晕
    for i in range(SS * 3):
        draw.line([(int(pw * 0.03) - i, SS * 2), (int(pw * 0.97) + i, SS * 2)],
                  fill=G(20 - i * 5), width=1)

    img = img.resize((1920, 340), Image.LANCZOS)
    return img

# ================================================================
# 2. 专辑封面框 - 极简
# ================================================================
def make_album_frame():
    S = 200 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    r = SS * 12

    # 阴影 (多层)
    m = SS * 8
    for i in range(4):
        o = i * SS * 2
        rr(draw, [m - o, m - o, S - m + o, S - m + o], r + o * 2,
           outline=B(20 - i * 4), width=SS)

    # 主框
    rr(draw, [m, m, S - m, S - m], r, fill=B(60), outline=W(25), width=SS)

    # 底部绿色小横条
    bar_w = SS * 50
    bar_y = S - m - SS * 4
    draw.line([(S // 2 - bar_w // 2, bar_y), (S // 2 + bar_w // 2, bar_y)],
              fill=G(180), width=SS * 2)

    img = img.resize((200, 200), Image.LANCZOS)
    return img

# ================================================================
# 3. 排名徽章 - 干净圆形
# ================================================================
def make_rank_badge():
    S = 90 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = S // 2, S // 2
    R = SS * 34

    # 外侧柔光
    for i in range(3):
        rr(draw, [cx - R - SS * (2 + i * 3), cy - R - SS * (2 + i * 3),
                  cx + R + SS * (2 + i * 3), cy + R + SS * (2 + i * 3)],
           R + SS * (2 + i * 3), fill=G(20 - i * 5))

    # 主圆
    rr(draw, [cx - R, cy - R, cx + R, cy + R], R,
       fill=B(180), outline=W(30), width=SS)

    # 内圈
    rr(draw, [cx - R // 2, cy - R // 2, cx + R // 2, cy + R // 2],
       R // 2, fill=B(30))

    img = img.resize((90, 90), Image.LANCZOS)
    return img

# ================================================================
# 4. 趋势箭头 - 极简无底圈
# ================================================================
def make_arrow(direction):
    S = 48 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = S // 2, S // 2

    if direction == "up":
        clr = GREEN
        pts = [(cx, cy - SS * 8), (cx - SS * 7, cy + SS * 2), (cx + SS * 7, cy + SS * 2)]
        draw.polygon(pts, fill=clr)
    elif direction == "down":
        clr = RED
        pts = [(cx, cy + SS * 8), (cx - SS * 7, cy - SS * 2), (cx + SS * 7, cy - SS * 2)]
        draw.polygon(pts, fill=clr)
    else:
        clr = (180, 180, 180)
        draw.line([(cx - SS * 8, cy), (cx + SS * 8, cy)], fill=clr, width=SS * 2)
        draw.ellipse([cx - SS * 2, cy - SS * 2, cx + SS * 2, cy + SS * 2], fill=clr)

    img = img.resize((48, 48), Image.LANCZOS)
    return img

# ================================================================
# 5. 数据标签卡片 - 极简圆角块
# ================================================================
def make_stat_card():
    cw, ch = 500 * SS, 180 * SS
    img = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    r = SS * 12

    # 背景
    rr(draw, [0, 0, cw, ch], r, fill=B(30), outline=W(12), width=SS)

    # 竖向分割
    cx = cw // 2
    draw.line([(cx, SS * 15), (cx, ch - SS * 15)], fill=W(8), width=SS)

    # 横向分割
    cy = ch // 2
    draw.line([(SS * 15, cy), (cw - SS * 15, cy)], fill=W(8), width=SS)

    img = img.resize((500, 180), Image.LANCZOS)
    return img

# ================================================================
# 6. 信息标签 (小药丸)
# ================================================================
def make_tag():
    tw, th = 150 * SS, 38 * SS
    img = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    r = SS * 19
    rr(draw, [0, 0, tw, th], r, fill=G(25), outline=G(50), width=SS)
    img = img.resize((150, 38), Image.LANCZOS)
    return img

# ================================================================
# 7. 冠军皇冠
# ================================================================
def make_crown():
    S = 64 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy = S // 2, S // 2

    R = SS * 22
    rr(draw, [cx - R, cy - R, cx + R, cy + R], R, fill=B(190), outline=Gl(100), width=SS)

    # 背景光晕
    for i in range(3):
        rr(draw, [cx - R - SS * (1 + i * 3), cy - R - SS * (1 + i * 3),
                  cx + R + SS * (1 + i * 3), cy + R + SS * (1 + i * 3)],
           R + SS * (1 + i * 3), fill=Gl(25 - i * 7))

    # 皇冠简图
    pts = [
        (cx - SS * 9, cy + SS * 2),
        (cx - SS * 8, cy - SS * 6), (cx - SS * 3, cy - SS * 1),
        (cx, cy - SS * 10),
        (cx + SS * 3, cy - SS * 1), (cx + SS * 8, cy - SS * 6),
        (cx + SS * 9, cy + SS * 2),
    ]
    draw.polygon(pts, fill=Gl(230))

    # 宝石
    for dx, dy, c in [(-SS * 4, SS, (255, 50, 50)), (0, SS * 3, (50, 200, 255)),
                       (SS * 4, SS, (255, 100, 100))]:
        draw.ellipse([cx + dx - SS * 2, cy + dy - SS * 2,
                      cx + dx + SS * 2, cy + dy + SS * 2], fill=c + (220,))

    img = img.resize((64, 64), Image.LANCZOS)
    return img

# ================================================================
# 8. 分隔线
# ================================================================
def make_divider():
    dh = 80 * SS
    dw = 16 * SS
    img = Image.new("RGBA", (dw, dh), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx = dw // 2

    draw.line([(cx, SS * 5), (cx, dh - SS * 5)], fill=W(15), width=SS)
    draw.ellipse([cx - SS * 2, dh // 2 - SS * 2, cx + SS * 2, dh // 2 + SS * 2],
                 fill=G(80))

    img = img.resize((16, 80), Image.LANCZOS)
    return img

# ================================================================
# 9. 完整布局参考
# ================================================================
def make_reference():
    rw, rh = 1920, 1080
    img = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 暗角示意
    for y in range(rh):
        v = int(18 * (1 - abs(y/rh - 0.5) * 2))
        draw.line([(0, y), (rw, y)], fill=(0, 0, 0, max(0, v)))

    panel_y = rh - 340

    # 组装
    def paste(name, *args):
        img.paste(name, args[0], name)

    paste(make_panel(), (0, panel_y))

    # === 布局 ===
    left = 55
    art = make_album_frame()
    paste(art, (left, panel_y + 70))

    # 排名
    rank_pos = (left + 200 + 25, panel_y + 40)
    rb = make_rank_badge()
    paste(rb, rank_pos)

    # 趋势
    arr = make_arrow("up")
    paste(arr, (rank_pos[0] + 90 + 10, rank_pos[1] + 50))

    # 标题区域 (直接用文字，无卡片)
    ft_l = font(42, bold=True)
    ft_m = font(28)
    ft_s = font(22)
    ft_xs = font(18)

    # === 文字标注 11 条信息 ===
    tx = left + 370
    ty = panel_y + 52

    draw.text((tx - 30, ty), "1 歌名", font=ft_l, fill=W(255))
    draw.text((tx - 30, ty + 50), "2 歌手名", font=ft_m, fill=W(200))

    # 右侧 - 播放数据
    rx = 1120
    draw.text((rx, ty), "3 总播放量", font=ft_m, fill=W(220))
    draw.text((rx, ty + 40), "4 今日播放量", font=ft_m, fill=W(220))
    draw.text((rx + 260, ty + 40), "5 较昨日", font=ft_m, fill=G(255))

    # 右侧下方 - 榜单数据
    rx2 = rx
    cy2 = ty + 110
    draw.text((rx2, cy2), "8 历史最高排名", font=ft_s, fill=W(180))
    draw.text((rx2 + 180, cy2), "9 在榜天数", font=ft_s, fill=W(180))
    draw.text((rx2 + 340, cy2), "10 发行日期", font=ft_s, fill=W(180))

    # 排名信息
    draw.text((rank_pos[0] - 5, rank_pos[1] + 92), "6 今日排名", font=ft_xs, fill=W(160))
    draw.text((rank_pos[0] + 90 + 10, rank_pos[1] + 92), "7 排名变化", font=ft_xs, fill=W(160))

    # 冠军标签位置
    draw.text((1150, cy2 + 45), "11 冠军天数", font=ft_s, fill=Gl(255))

    # 底部索引
    legend = "1-歌名  2-歌手  3-总播放量  4-今日播放量  5-较昨日变化  6-今日排名  7-排名变化  8-历史最高  9-在榜天数  10-发行日期  11-冠军天数"
    draw.text((55, rh - 30), legend, font=ft_xs, fill=W(60))
    draw.text((rw - 190, rh - 30), "可复用: 专辑/歌手榜", font=ft_xs, fill=W(50))

    return img


# ================================================================
# 主程序
# ================================================================
def main():
    print("Generating Spotify UI Kit v3 (clean & minimal)...")
    print(f"Output: {OUTPUT_DIR}\n")

    save(make_panel(),       "1_主面板_bg_panel.png")
    save(make_album_frame(), "2_专辑封面框_album_frame.png")
    save(make_rank_badge(),  "3_排名徽章_rank_badge.png")
    save(make_arrow("up"),   "4a_趋势上升_trend_up.png")
    save(make_arrow("down"), "4b_趋势下降_trend_down.png")
    save(make_arrow("flat"), "4c_趋势持平_trend_flat.png")
    save(make_stat_card(),   "5_数据统计卡_stats_card.png")
    save(make_tag(),         "6_信息标签底框_tag_badge.png")
    save(make_crown(),       "7_冠军皇冠_crown_badge.png")
    save(make_divider(),     "8_装饰分隔线_divider.png")
    save(make_reference(),   "00_参考样式_完整布局.png")

    print(f"\nDone! 11 files -> {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
