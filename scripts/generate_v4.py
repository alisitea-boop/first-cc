"""
Spotify 排行榜 UI v4 - 杂志式排版
不靠装饰，靠版式、间距、层级来制造高级感
"""
from PIL import Image, ImageDraw, ImageFont
import os, math

OUTPUT = os.path.join(os.environ["USERPROFILE"], "Desktop", "Spotify_UI_Kit")
os.makedirs(OUTPUT, exist_ok=True)

SS = 3

# ========== 颜色系统 ==========
WH = lambda a: (255, 255, 255, min(a, 255))
BK = lambda a: (0, 0, 0, min(a, 255))
GN = lambda a: (29, 185, 84, min(a, 255))
RD = lambda a: (255, 68, 68, min(a, 255))
GD = lambda a: (255, 215, 0, min(a, 255))

# ========== 字体 ==========
def F(size, bold=False):
    try:
        return ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc", size)
    except:
        return ImageFont.load_default()

def save(img, name):
    path = os.path.join(OUTPUT, name)
    img.save(path, "PNG")
    print(f"  [OK] {name}")

def rr(d, xy, r, **kw):
    d.rounded_rectangle(xy, radius=r, **kw)

# ================================================================
# 1. 主面板 - 纯粹黑玻璃，无任何装饰
# ================================================================
def panel():
    W, H = 1920 * SS, 310 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for y in range(H):
        a = int(75 + 130 * (y / H))
        d.line([(0, y), (W, y)], fill=(3, 3, 6, min(a, 255)))
    # 仅一条极细顶边
    d.line([(0, 1), (W, 1)], fill=WH(50), width=SS)
    return img.resize((1920, 310), Image.LANCZOS)

# ================================================================
# 2. 专辑封面框 - 纯净
# ================================================================
def album():
    S = 190 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r8 = SS * 10
    # 阴影
    for i in range(5):
        o = i * SS * 2
        rr(d, [0 - o, 0 - o, S + o, S + o], r8 + o, fill=BK(18 - i * 3))
    # 主框
    rr(d, [0, 0, S, S], r8, fill=BK(80), outline=WH(20), width=SS)
    # 底部细绿线
    d.line([(SS * 15, S - SS * 3), (S - SS * 15, S - SS * 3)], fill=GN(160), width=SS * 2)
    return img.resize((190, 190), Image.LANCZOS)

# ================================================================
# 3. 排名编号
# ================================================================
def rank_num():
    S = 80 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy = S // 2, S // 2
    R = SS * 30
    for i in range(4):
        rr(d, [cx - R - SS * (1 + i * 2), cy - R - SS * (1 + i * 2),
               cx + R + SS * (1 + i * 2), cy + R + SS * (1 + i * 2)],
           R + SS * (1 + i * 2), fill=GN(20 - i * 4))
    rr(d, [cx - R, cy - R, cx + R, cy + R], R, fill=BK(170), outline=WH(25), width=SS)
    return img.resize((80, 80), Image.LANCZOS)

# ================================================================
# 4. 箭头 - 纯净三角形
# ================================================================
def arrow(dir_):
    S = 36 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy = S // 2, S // 2
    sz = SS * 7
    if dir_ == "up":
        pts = [(cx, cy - sz), (cx - sz, cy + sz//2), (cx + sz, cy + sz//2)]
        d.polygon(pts, fill=GN(255))
    elif dir_ == "down":
        pts = [(cx, cy + sz), (cx - sz, cy - sz//2), (cx + sz, cy - sz//2)]
        d.polygon(pts, fill=RD(255))
    else:
        d.line([(cx - sz, cy), (cx + sz, cy)], fill=WH(120), width=SS*2)
    return img.resize((36, 36), Image.LANCZOS)

# ================================================================
# 5. 皇冠 - 极简
# ================================================================
def crown():
    S = 52 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx, cy = S // 2, S // 2
    R = SS * 18
    for i in range(3):
        rr(d, [cx - R - SS * (1 + i * 2), cy - R - SS * (1 + i * 2),
               cx + R + SS * (1 + i * 2), cy + R + SS * (1 + i * 2)],
           R + SS * (1 + i * 2), fill=GD(20 - i * 6))
    rr(d, [cx - R, cy - R, cx + R, cy + R], R, fill=BK(180), outline=GD(100), width=SS)
    p = [(cx-7*SS, cy+2*SS), (cx-6*SS, cy-5*SS), (cx-2*SS, cy-1*SS),
         (cx, cy-8*SS), (cx+2*SS, cy-1*SS), (cx+6*SS, cy-5*SS), (cx+7*SS, cy+2*SS)]
    d.polygon(p, fill=GD(230))
    for dx, dy in [(-3*SS, SS), (0, 3*SS), (3*SS, SS)]:
        d.ellipse([cx+dx-2*SS, cy+dy-2*SS, cx+dx+2*SS, cy+dy+2*SS], fill=WH(200))
    return img.resize((52, 52), Image.LANCZOS)

# ================================================================
# 6. 完整参考布局 (1920x1080)
# ================================================================
def reference():
    W, H = 1920, 1080
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # === 半透明暗角 (示意 MV 可见) ===
    for y in range(H):
        a = int(15 * (1 - abs(y/H - 0.5) * 2))
        d.line([(0, y), (W, y)], fill=BK(a))
    # MV区域文字
    fs = F(20)
    d.text((50, 30), "MV 画面区域 (透过 UI 可见)", font=fs, fill=WH(50))
    d.text((W - 310, 30), "MV 画面区域 (透过 UI 可见)", font=fs, fill=WH(50))

    PY = H - 310  # panel y

    # === 贴图 ===
    def paste(name, xy):
        img.paste(name, xy, name)
    paste(panel(), (0, PY))

    # 专辑封面
    art = album()
    paste(art, (50, PY + 60))

    # 排名徽章 (叠在封面右下)
    rk = rank_num()
    paste(rk, (50 + 190 - 50, PY + 60 + 190 - 50))

    # 箭头 (排名的趋势)
    for dir_, x, y in [("up", 50 + 190 + 18, PY + 90), ("down", 50 + 190 + 18 + 42, PY + 90),
                        ("flat", 50 + 190 + 18 + 84, PY + 90)]:
        pass  # 参考图不实际贴箭头

    up_arr = arrow("up")
    paste(up_arr, (50 + 190 + 18, PY + 88))

    # ========== 文字布局 ==========
    f_big  = F(48, bold=True)   # 歌名
    f_mid  = F(30)              # 歌手
    f_stat = F(38, bold=True)   # 统计数字
    f_stat_l = F(26)            # 统计标签
    f_tag  = F(22)              # 标签文字
    f_sm   = F(18)              # 小字
    f_lg   = F(42, bold=True)   # 排名数字 (在参考图上标注用)
    f_large = F(60, bold=True)  # 排名数字

    # === 歌名 & 歌手 ===
    tx, ty = 270, PY + 55
    d.text((tx, ty), "1 歌名 (此处放歌名)", font=f_big, fill=WH(255))
    d.text((tx, ty + 52), "2 歌手名 (此处放歌手)", font=f_mid, fill=WH(170))

    # === 排名标签行 (在歌名下面) ===
    tag_y = ty + 105
    # 排名变化: 6 今日排名 / 7 排名变化
    d.text((tx, tag_y), "6 #1", font=F(28, bold=True), fill=WH(220))
    up_a = arrow("up")
    paste(up_a, (tx + 60, tag_y + 1))
    d.text((tx + 100, tag_y), "7 ↑3", font=f_tag, fill=GN(255))

    # === 次级信息标签行 ===
    tag2_y = tag_y + 38
    tags = [
        ("8 峰值 #1", WH(140)),
        ("9 在榜 45 天", WH(140)),
        ("10 发行 2024.01.15", WH(140)),
        ("11 冠军 👑 30 天", GD(220)),
    ]
    cx2 = tx
    for txt, clr in tags:
        d.text((cx2, tag2_y), txt, font=f_tag, fill=clr)
        cx2 += d.textbbox((0, 0), txt, font=f_tag)[2] - d.textbbox((0, 0), txt, font=f_tag)[0] + 28

    # === 右侧统计数据 ===
    rx = 1070
    # 今日播放量
    d.text((rx, ty + 5), "4 今日播放量", font=F(18), fill=WH(120))
    d.text((rx, ty + 28), "1,234,567", font=F(44, bold=True), fill=WH(255))
    d.text((rx + 300, ty + 38), "5 +5.2%", font=F(26, bold=True), fill=GN(255))
    up_a2 = arrow("up")
    paste(up_a2, (rx + 300 + 80, ty + 36))

    # 分割线
    line_y = ty + 82
    d.line([(rx, line_y), (rx + 460, line_y)], fill=WH(15), width=1)

    # 总播放量 + 历史排名
    d.text((rx, line_y + 12), "3 总播放量", font=F(18), fill=WH(120))
    d.text((rx, line_y + 36), "99,876,543", font=F(38, bold=True), fill=WH(255))

    return img

# ================================================================
# Main
# ================================================================
def main():
    print("Generating Spotify UI v4 — editorial layout...\n")
    save(panel(),     "1_主面板_bg_panel.png")
    save(album(),     "2_专辑封面框_album_frame.png")
    save(rank_num(),  "3_排名徽章_rank_badge.png")
    save(arrow("up"),   "4a_趋势上升_trend_up.png")
    save(arrow("down"), "4b_趋势下降_trend_down.png")
    save(arrow("flat"), "4c_趋势持平_trend_flat.png")
    save(crown(),     "5_冠军皇冠_crown_badge.png")
    # 参考图以 "00_" 开头，排在最前
    save(reference(), "00_参考样式_完整布局.png")
    print(f"\nDone! -> {OUTPUT}")

if __name__ == "__main__":
    main()
