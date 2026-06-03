"""
Spotify 排行榜视频 UI 素材 — 生成脚本
"""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.join(os.environ["USERPROFILE"], "Desktop", "Spotify_UI_Kit")
os.makedirs(OUT, exist_ok=True)
SS = 3

WH = lambda a: (255, 255, 255, min(a, 255))
BK = lambda a: (0, 0, 0, min(a, 255))
GN = lambda a: (29, 185, 84, min(a, 255))
RD = lambda a: (255, 68, 68, min(a, 255))
GD = lambda a: (255, 215, 0, min(a, 255))

def F(size, bold=False):
    try:
        return ImageFont.truetype(r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc", size)
    except:
        return ImageFont.load_default()

def save(img, name):
    img.save(os.path.join(OUT, name), "PNG")
    print(f"  [OK] {name}")

def rr(d, xy, r, **kw):
    d.rounded_rectangle(xy, radius=r, **kw)

def topbar():
    W, H = 1920 * SS, 44 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for y in range(H):
        a = int(160 - 120 * (y / H))
        d.line([(0, y), (W, y)], fill=(0, 0, 0, max(a, 30)))
    icx, icy = 22 * SS, 22 * SS
    ir = 11 * SS
    d.ellipse([icx - ir, icy - ir, icx + ir, icy + ir], fill=GN(255))
    for w, yb, rise in [(18, 10, 5), (13, 14, 5), (8, 18, 5)]:
        hs = w * SS / 2
        sy = icy + (yb - 22) * SS / 2
        cy_ctl = sy - rise * SS
        d.line([(icx - hs, sy), (icx, cy_ctl), (icx + hs, sy)], fill=WH(255), width=int(1.8 * SS))
    f1 = F(11 * SS, bold=True)
    d.text((icx + ir + 7 * SS, 4 * SS), "Spotify", font=f1, fill=WH(220))
    d.text((icx + ir + 7 * SS, 22 * SS), "Daily Top 50", font=F(9 * SS), fill=WH(130))
    dx, dy = W - 130 * SS, (H - 28 * SS) // 2
    dw, dh = 110 * SS, 28 * SS
    rr(d, [dx, dy, dx + dw, dy + dh], 14 * SS, fill=BK(50), outline=WH(8), width=SS)
    d.text((dx + 14 * SS, dy + 4 * SS), "2024.5.16", font=F(10 * SS), fill=WH(120))
    return img.resize((1920, 44), Image.LANCZOS)

def panel():
    W, H = 1920 * SS, 165 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for y in range(H):
        a = int(100 + 110 * (y / H))
        d.line([(0, y), (W, y)], fill=(5, 5, 8, min(a, 255)))
    for i in range(SS):
        d.line([(int(W * 0.04), i), (int(W * 0.96), i)], fill=GN(40 - i * 10), width=1)
    return img.resize((1920, 165), Image.LANCZOS)

def album_frame():
    S = 100 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    m = SS * 3; r = SS * 7
    rr(d, [m, m, S - m, S - m], r, fill=BK(70), outline=WH(15), width=SS)
    d.line([(SS * 12, S - SS * 4), (S - SS * 12, S - SS * 4)], fill=GN(140), width=SS * 2)
    for i in range(4):
        o = SS * (1 + i * 2)
        rr(d, [m - o, m - o, S - m + o, S - m + o], r + o, fill=BK(10 - i * 2), width=SS)
    return img.resize((100, 100), Image.LANCZOS)

def rank_badge():
    S = 48 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = cy = S // 2; R = SS * 18
    for i in range(3):
        rr(d, [cx - R - SS * (1 + i * 2), cy - R - SS * (1 + i * 2),
               cx + R + SS * (1 + i * 2), cy + R + SS * (1 + i * 2)],
           R + SS * (1 + i * 2), fill=GN(16 - i * 4))
    rr(d, [cx - R, cy - R, cx + R, cy + R], R, fill=BK(180), outline=WH(18), width=SS)
    return img.resize((48, 48), Image.LANCZOS)

def arrow(dir_):
    S = 36 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = cy = S // 2; sz = SS * 6
    if dir_ == "up":
        d.polygon([(cx, cy - sz), (cx - sz, cy + sz//2), (cx + sz, cy + sz//2)], fill=GN(255))
    elif dir_ == "down":
        d.polygon([(cx, cy + sz), (cx - sz, cy - sz//2), (cx + sz, cy - sz//2)], fill=RD(255))
    else:
        d.line([(cx - sz, cy), (cx + sz, cy)], fill=WH(100), width=SS * 2)
    return img.resize((36, 36), Image.LANCZOS)

def crown():
    S = 52 * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = cy = S // 2; R = SS * 17
    for i in range(3):
        rr(d, [cx - R - SS*(1+i*2), cy - R - SS*(1+i*2), cx + R + SS*(1+i*2), cy + R + SS*(1+i*2)],
           R + SS*(1+i*2), fill=GD(18 - i*5))
    rr(d, [cx - R, cy - R, cx + R, cy + R], R, fill=BK(170), outline=GD(80), width=SS)
    d.polygon([(cx-6*SS, cy+2*SS), (cx-5*SS, cy-5*SS), (cx-2*SS, cy-1*SS),
               (cx, cy-7*SS), (cx+2*SS, cy-1*SS), (cx+5*SS, cy-5*SS), (cx+6*SS, cy+2*SS)], fill=GD(220))
    for dx, dy in [(-2*SS, SS), (0, 3*SS), (2*SS, SS)]:
        d.ellipse([cx+dx-SS, cy+dy-SS, cx+dx+SS, cy+dy+SS], fill=WH(180))
    return img.resize((52, 52), Image.LANCZOS)

def stat_card():
    W, H = 480 * SS, 160 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r = SS * 10
    rr(d, [0, 0, W, H], r, fill=BK(22), outline=WH(8), width=SS)
    d.line([(W // 2, SS * 10), (W // 2, H - SS * 10)], fill=WH(5), width=SS)
    d.line([(SS * 10, H // 2), (W - SS * 10, H // 2)], fill=WH(5), width=SS)
    return img.resize((480, 160), Image.LANCZOS)

def tag():
    W, H = 140 * SS, 32 * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rr(d, [0, 0, W, H], 16 * SS, fill=GN(18), outline=GN(35), width=SS)
    return img.resize((140, 32), Image.LANCZOS)

def reference():
    W, H = 1920, 1080
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for y in range(H):
        a = int(15 * (1 - abs(y/H - 0.5) * 2))
        d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    d.text((40, 25), "MV 画面区域 (透过 UI 可见)", font=F(14), fill=WH(35))
    def pst(name, xy):
        img.paste(name, xy, name)
    pst(topbar(), (0, 0))
    pst(panel(), (0, H - 165))
    pst(album_frame(), (45, H - 165 + 32))
    pst(rank_badge(), (45 + 100 + 8, H - 165 + 36))
    pst(arrow("up"), (45 + 100 + 8 + 50, H - 165 + 40))
    pst(stat_card(), (1060, H - 165 + 12))
    pst(crown(), (1060, H - 165 + 88))
    pst(tag(), (1060 + 54, H - 165 + 90))
    tx, ty = 220, H - 165 + 28
    d.text((tx, ty), "1 歌名", font=F(28, bold=True), fill=WH(255))
    d.text((tx, ty + 35), "2 歌手名", font=F(22), fill=WH(170))
    d.text((tx, ty + 72), "6 排名  |  7 排名变化", font=F(16), fill=WH(140))
    d.text((tx, ty + 98), "8 峰值#1 · 9 在榜45天 · 10 发行01.15 · 11 冠军30天", font=F(14), fill=WH(100))
    rx = 1060
    d.text((rx, ty - 10), "4 今日播放量", font=F(12), fill=WH(80))
    d.text((rx, ty + 6), "1,234,567", font=F(24, bold=True), fill=WH(255))
    d.text((rx + 210, ty + 12), "▲ +5.2%", font=F(16), fill=GN(255))
    d.text((rx, ty + 40), "3 总播放量", font=F(12), fill=WH(80))
    d.text((rx, ty + 56), "99,876,543", font=F(20, bold=True), fill=WH(220))
    d.text((40, H - 25), "1-歌名  2-歌手  3-总播放量  4-今日播放量  5-较昨日变化  6-今日排名  7-排名变化  8-历史最高  9-在榜天数  10-发行日期  11-冠军天数", font=F(13), fill=WH(40))
    return img

def main():
    print("Generating Spotify UI Kit...")
    save(topbar(),       "1_顶部栏_topbar.png")
    save(panel(),        "2_底栏面板_panel.png")
    save(album_frame(),  "3_专辑封面框_album_frame.png")
    save(rank_badge(),   "4_排名徽章_rank_badge.png")
    save(arrow("up"),    "5a_趋势上升_up.png")
    save(arrow("down"),  "5b_趋势下降_down.png")
    save(arrow("flat"),  "5c_趋势持平_flat.png")
    save(crown(),        "6_冠军皇冠_crown.png")
    save(stat_card(),    "7_数据统计卡_stats_card.png")
    save(tag(),          "8_信息标签_tag.png")
    save(reference(),    "00_参考样式_完整布局.png")
    print(f"\nDone -> {OUT}")

if __name__ == "__main__":
    main()
