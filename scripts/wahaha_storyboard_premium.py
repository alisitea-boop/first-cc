# -*- coding: utf-8 -*-
"""娃哈哈AD钙奶 · 宿舍版 · 全镜细化 · 素描风专业分镜头（质量优先版）"""
from __future__ import annotations

import math
import random
import textwrap
from dataclasses import dataclass, field
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = Path(r"C:\Users\huoyuchen\Desktop\娃哈哈AD钙奶-分镜头图册-完整细化版")
FONT_REG = r"C:\Windows\Fonts\msyh.ttc"
FONT_BOLD = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_SIM = r"C:\Windows\Fonts\simhei.ttf"

PAPER = (252, 248, 240)
PAPER2 = (242, 236, 224)
PENCIL = (38, 36, 34)
PENCIL_M = (88, 84, 78)
PENCIL_F = (168, 162, 152)
BRAND = (40, 130, 75)
BRAND_L = (130, 210, 150)
INK = (28, 32, 38)
INK_M = (82, 88, 98)
BORDER = (52, 48, 44)
LAMP = (255, 205, 120)
LAMP_GLOW = (255, 230, 180)
WIN = (180, 210, 235)
RED = (190, 55, 45)
CAM = (200, 70, 60)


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
    actor_action: str
    audio: str
    props: str
    lighting: str
    camera_tech: str
    timing: str
    note: str
    continuity: str
    post: str
    mistakes: str
    steps: str
    transition: str
    diagram_desc: str


SHOTS: list[Shot] = [
    Shot(
        1, "宿舍·书桌区", "中景 MS", "侧面45°", "固定 Lock-off", "4s", "宿舍内",
        "【建立镜头】期末周约21:00，宿舍仅小夏书桌一盏台灯亮。小夏（浅灰/米白卫衣）"
        "坐于书桌前，背微驼，盯笔记本电脑。画左：台灯暖光圈；画右深处：上铺床帘、书架、"
        "小宇空桌。小夏依次：盯屏→用指节揉右眼→微张嘴打哈欠。整体色调暖黄+暗角。",
        "0-1.5s：双手放键盘，视线固定屏幕，肩线紧张。\n"
        "1.5-2.5s：右手抬起揉右眼，左眼仍看屏，眉心微皱。\n"
        "2.5-4s：放下手，打哈欠（手可遮嘴），轻轻叹气，恢复看屏。",
        "环境：极轻键盘声、远处走廊脚步1-2次。\n角色：小夏轻叹（无台词）。\nBGM：无或极弱。",
        "台灯×1 | 笔记本电脑 | 鼠标 | 水杯 | 几本摊开的教材 | 上铺床帘",
        "【主光】台灯位于小夏左前方45°、略高于眼平，距脸约40cm，暖色温。\n"
        "【辅光】窗外天光（若傍晚）从画右后方进入，比台灯暗2档。\n"
        "【禁忌】不开宿舍顶灯；不用手机闪光灯。",
        "手机横屏16:9 | 1080P60 | 三脚架固定\n机位高度≈桌面（1.1-1.2m）\n"
        "距小夏约2m | 对焦：小夏侧脸 | 曝光：点测光对准脸部\n"
        "快门1/50 | ISO400-800 | 白平衡：暖光/3200K",
        "0s───────1.5s───────2.5s───────4s\n  看屏      揉眼       哈欠+叹气",
        "① 拍摄前整理入画区：桌面只留电脑+书+台灯+水杯。\n"
        "② 台灯灯罩转向墙壁再回正，避免直射过曝。\n"
        "③ 让小夏坐定3秒再开拍，避免入画晃动。\n"
        "④ 连拍2条，选哈欠最自然的一条。",
        "小夏：浅灰卫衣（全程不换）。小宇桌在画右但本镜不出镜。",
        "可略压暗画四角（剪映→调节→暗角）。",
        "❌ 顶灯全开导致脸平无层次\n❌ 机位过高像监控\n❌ 哈欠夸张像喜剧",
        "1.摆机位→2.测光→3.演员就位→4.录3秒预备→5.开拍→6.检查对焦",
        "硬切→镜02（屏幕特写）或叠0.3s淡入",
        "俯视图：台灯(左前) · 小夏(中) · 电脑 · 📷在左前45°距2m",
    ),
    Shot(
        2, "宿舍·电脑屏幕", "特写 CU", "俯拍90°", "固定", "2s", "宿舍内",
        "【压力强化】电脑屏幕占画面90%以上。可见：文档标题「课程论文-待提交」、"
        "红色提醒条「截止：今晚23:59」、空白段落与闪烁光标。屏幕略带蓝白反光。",
        "无人物。光标闪烁2次即可（后期可加速）。",
        "键盘敲击声略加重；可选系统提示音「叮」。",
        "笔记本电脑（界面提前打开并固定）",
        "屏幕自发光为主；环境暗。可用手挡在屏幕侧减少反光。",
        "俯拍：手机固定在小型俯拍架/三脚架+延长杆，垂直于屏幕。\n"
        "对焦屏幕文字 | 亮度50% | 关闭自动休眠\n备选：截图后期插入更稳。",
        "0s──────────1s──────────2s\n  标题+红线      光标闪2次",
        "① 提前写好论文标题与截止字样（Word/WPS全屏）。\n"
        "② 拍摄时关通知弹窗。\n③ 若拍屏摩尔纹，改用截图+Ken Burns微推。",
        "与镜1同一电脑界面。",
        "可加轻微屏幕Glitch（0.1s）可选。",
        "❌ 屏幕过曝成白板\n❌ 拍到人脸反光",
        "1.全屏界面→2.俯拍架就位→3.对焦文字→4.录2s",
        "硬切→镜03",
        "俯拍：📷垂直于屏幕中心",
    ),
    Shot(
        3, "宿舍·门口", "中景 MS", "正面略侧", "固定", "3s", "宿舍内",
        "【产品首次入画】门从画左向内推开（约45°）。小宇（深灰/藏青卫衣）迈一步入画，"
        "双手举一排娃哈哈AD钙奶（4瓶）于胸口，微笑看向画右。小夏在画右前景，回头，"
        "伸手接。产品绿色标签清晰，瓶身无指纹。",
        "0-1s：小宇推门，门轴动。\n1-2s：小宇举奶说台词，迈半步。\n2-3s：小夏回头伸手，"
        "小宇递出，小夏接住画右边缘。",
        "门轴轻响。\n小宇：「给你补补钙，别熬傻了。」（自然、像聊天，可后期补录对口型）",
        "AD钙奶1排(4瓶) | 宿舍门 | 门把手",
        "主光仍来自小夏桌台灯，小宇面部需补光：可用白纸反光板（A4纸）放在小宇胸前下方。"
        "门后走廊略暗形成纵深。",
        "机位在小夏与小宇之间偏左，距门2.5m，高度1.4m。\n"
        "景深：f/2.8等效（手机人像模式）产品与小宇脸清晰。",
        "0s────1s────2s────3s\n 推门   举奶台词  递接",
        "① 先单独拍一条产品特写备用。\n② 台词录3遍选最自然。\n"
        "③ 标签统一朝镜头。\n④ 门后不要堆杂物。",
        "小宇深色卫衣；产品批次一致。",
        "若对口型不准可画外音+画面。",
        "❌ 产品举太低看不见\n❌ 背光导致脸黑",
        "1.对焦产品→2.试光→3.走位→4.实拍2条",
        "硬切→镜04",
        "侧视：🚪←小宇(举排奶)→小夏 | 📷在两人左前方",
    ),
    Shot(
        4, "宿舍·手部+产品", "特写 CU", "侧面平视", "固定", "3s", "宿舍内",
        "【情绪转折】小夏双手占画面70%。动作链：撕吸管包装→插入瓶口→举至唇边→"
        "吸饮一口。浅景深，背景宿舍成柔和色块。可见指节、瓶身 condensation、"
        "绿色AD标签。吸饮后眉头由紧到松。",
        "0-0.8s：左手握瓶，右手撕吸管。\n0.8-1.8s：插吸管，调整角度。\n"
        "1.8-3s：喝一口，喉结/嘴角微动，眼神略抬。",
        "包装撕纸声 | 吸管插入轻噗声 | 吸饮声 | 一口长呼气",
        "AD钙奶1瓶(开盖前) | 吸管1根 | 纸巾擦瓶",
        "侧光：台灯在画左，在瓶身形成绿色透射高光。背景压暗。",
        "距手0.4-0.6m | 手机人像/电影模式 | 对焦在手与瓶 | 50fps可选慢动作0.8x",
        "0s──0.8s──1.8s──3s\n 撕管  插入  喝+松眉",
        "① 拍前擦净瓶身。\n② 真喝或假喝后擦嘴。\n③ 连拍3条选插入最顺的一条。",
        "同一瓶产品贯穿镜4-6。",
        "吸饮瞬间可0.9x慢放0.5s。",
        "❌ 标签背对镜头\n❌ 对焦对在背景",
        "1.摆产品→2.试对焦手→3.录",
        "硬切→镜05（抽屉）",
        "侧机位：📷──手+瓶──台灯(左)",
    ),
    Shot(
        5, "宿舍·抽屉", "特写 CU", "俯拍90°", "缓推 Dolly In*", "4s", "宿舍内",
        "【回忆触发】俯拍抽屉拉开。内物：塑封童年照片（6寸，小孩背书包）、"
        "旧跳绳（部分露出）、贴满卡通贴纸的笔筒、橡皮、旧铅笔。抽屉右角1小瓶AD钙奶。"
        "小夏手从画上方入，拉抽屉。全程4s，后期2%缓慢放大模拟缓推。",
        "0-1s：手入画抓住抽屉把手。\n1-2.5s：匀速拉开抽屉。\n2.5-4s：手停顿在照片上方。",
        "抽屉滑轨声 | 可选极轻童年环境音（鸟叫/远处叫卖，-20dB）",
        "童年照片 | 跳绳 | 贴纸笔筒 | 旧文具 | AD钙奶小瓶",
        "台灯从画外右上方打下来，抽屉内形成柔和明暗。照片塑封面忌强反光。",
        "俯拍：手机固定在俯拍架，距抽屉40cm。\n固定机位拍满4s，后期剪映→关键帧缩放102%。",
        "0s──1s──2.5s──4s\n 抓手  拉开  停于照片\n*缓推=后期模拟",
        "① 道具提前按构图摆好再拉抽屉。\n② 照片内容选正面清晰童年照。\n"
        "③ 贴纸笔筒色彩丰富增记忆感。",
        "照片、笔筒与镜6同。",
        "缓推+可选0.5s叠化闪白接镜6。",
        "❌ 抽屉拉太快\n❌ 俯拍手抖",
        "1.摆道具→2.固定俯拍→3.录4s→4.后期推",
        "叠化0.5s→镜06",
        "俯拍：📷垂直抽屉中心，手从画上入",
    ),
    Shot(
        6, "宿舍·小夏面部", "近景 MCU", "正面", "固定", "2s", "宿舍内",
        "【情感流露】小夏近景，胸以上。低头看手中童年照片（或看抽屉方向），"
        "嘴角慢慢上扬，眼神柔软。台灯在瞳孔形成小光点（眼神光）。皮肤暖调。",
        "0-2s：持照片于胸下，视线落照片，呼吸放缓，轻笑（不露齿）。",
        "环境音减弱至几乎静音；呼吸声。",
        "童年照片（手持）",
        "主光：台灯45°侧脸，暗部保留细节。眼平机位。",
        "距脸0.8-1m | 对焦双眼 | 浅景深可选",
        "0s──────────────2s\n  看照片→轻笑",
        "① 表情自然，导演可说「想到妈妈塞奶进书包」。\n② 勿笑太开破坏情绪。",
        "与镜4同一瓶奶可在桌边入画边缘。",
        "为镜7画外音留情绪铺垫。",
        "❌ 顶光眼窝黑\n❌ 笑场",
        "1.持照片→2.对焦眼→3.录2s",
        "叠化/淡入黑→镜07",
        "正面：📷──小夏面部──台灯(侧)",
    ),
    Shot(
        7, "字幕·画外音", "全屏 GFX", "——", "——", "3s", "后期",
        "【情感升华】方案A：纯黑底+居中白字两行。方案B：镜6画面高斯模糊作底+"
        "半透明黑遮罩+白字。可选小夏侧脸轮廓10%透明度。",
        "无演员实拍。字幕逐行出现或淡入。",
        "画外音（小夏本人，安静环境录）：\n"
        "「以前妈妈总往我书包里塞这个。原来想家的时候，还是这个味道。」\n"
        "语速慢，停顿在「这个」后0.3s。",
        "无",
        "无",
        "手机+有线耳机在衣柜/卫生间录VO；剪映加字幕，字体：思源宋体/微软雅黑 Light。",
        "0s──1.5s──────────3s\n VO第一句    VO第二句+字幕全显",
        "① 录3遍选情感最真。\n② 字幕每行≤14字。\n③ BGM在此镜进入（轻柔钢琴）。",
        "VO音色与镜6小夏一致。",
        "BGM -18dB under VO；字距适中。",
        "❌ 配乐盖过旁白\n❌ 字幕太小",
        "1.录VO→2.选底图→3.加字幕→4.铺BGM",
        "淡入→镜08或直切镜09",
        "后期时间线示意",
    ),
    Shot(
        8, "校园·楼下空镜", "远景 LS", "平视", "固定", "2s", "宿舍楼下",
        "【呼吸镜头】傍晚校园：一棵大树枝影婆娑，或空长椅占画面下1/3，背景教学楼虚化。"
        "无人无车。色调偏金蓝（Magic Hour）。与宿舍暖黄形成对比后回到宿舍。",
        "无",
        "风声 | 远处球声/虫鸣 | 无对白",
        "无",
        "自然光；日落前30分钟。避免强逆光过曝。",
        "手机固定三脚架 | 广角 | 曝光略欠0.3档保留天空层次",
        "0s──────────2s\n  树影/长椅静止",
        "① 与宿舍戏可不同天拍。\n② 10分钟可完成。\n③ 横摇备选但本镜固定。",
        "独立空镜，无人物连续性。",
        "调色略偏冷蓝。",
        "❌ 画面有人抢戏\n❌ 正午光太硬",
        "1.选傍晚→2.架机→3.录2s×2条",
        "淡入淡出→镜09",
        "平视：📷──树/长椅──教学楼(虚)",
    ),
    Shot(
        9, "宿舍·双书桌", "中景 MS", "正面", "固定", "4s", "宿舍内",
        "【情感落点·默契】两床书桌对称构图。小夏（左桌）推一小瓶AD钙奶过中线，"
        "小宇（右桌）接住。两人瓶身轻碰（像碰杯），相视微点头，各转回电脑。"
        "两盏台灯亮，标签均朝前。",
        "0-1.5s：小夏推瓶过中线。\n1.5-2.5s：小宇接住，两人瓶身相碰。\n"
        "2.5-4s：各自转回屏幕，继续学习。",
        "瓶身轻碰「叮」声（可后期配）| 键盘声恢复",
        "AD钙奶2小瓶",
        "双台灯对称，面部均有光。机位略高0.2m使两桌同时入画。",
        "距两桌中线2.5m | 广角26mm等效 | 深景深两人均清晰",
        "0s──1.5s──2.5s──4s\n 推瓶  碰瓶  各忙各",
        "① 走位排练2次。\n② 碰瓶要轻，像默契不是庆祝。\n③ 两人间距约1.2m。",
        "同一卫衣；小宇深色。",
        "BGM在此镜延续并稍升。",
        "❌ 碰瓶太响像喝酒\n❌ 一人出画",
        "1.排练→2.实拍2条",
        "硬切→镜10",
        "正面：小夏(左桌) ←→ 小宇(右桌) | 📷正中对中线",
    ),
    Shot(
        10, "宿舍·门口向内", "远景 LS", "门口向内", "固定", "3s", "宿舍内",
        "【温馨收束】从宿舍门口向内看：纵深构图，两盏台灯如两盏小太阳，"
        "小夏与小宇各自坐于前景两桌，背影/侧影，偶尔敲键盘。门框形成自然画框。",
        "3s内各敲键盘1-2次即可，身体基本静止。",
        "键盘声 | 翻书声 | BGM持续（轻柔）",
        "两盏台灯",
        "曝光以台灯为准，门口略暗形成框景。勿开走廊大灯。",
        "门口架三脚架 | 广角 | 高度1.5m | 确保不挡室友过道",
        "0s──────────3s\n  双人学习静态",
        "① 机位尽量靠门内侧面。\n② 拍前确认门口无人经过。",
        "与镜9同一布置。",
        "可略降饱和度增安静感。",
        "❌ 机位挡门\n❌ 画面过亮无层次",
        "1.门口架机→2.两人就位→3.录3s",
        "硬切→镜11",
        "门口：🚪=画框 | 📷在门内 | 两桌+两灯纵深",
    ),
    Shot(
        11, "宿舍·桌面静物", "特写 CU", "俯拍45°", "固定", "4s", "宿舍内",
        "【产品定帧】桌面静物：一排娃哈哈AD钙奶（4瓶，标签统一朝右上），"
        "旁边叠放2本书、台灯灯臂入画、贴纸笔筒在画左。产品占视觉中心。"
        "构图稳定，无手入画。",
        "无人物出镜，静物完全静止4秒。",
        "BGM渐强至-12dB；无对白。",
        "AD钙奶1排 | 书本 | 台灯 | 笔筒",
        "台灯从画右后打轮廓光，瓶身有绿色边缘光。桌面清干净。",
        "俯拍45°：手机架在桌面斜上方50cm | 对焦中间两瓶 | f/4等效",
        "0s──────────4s\n  静物完全静止",
        "① 四瓶标签方向必须一致。\n② 擦净瓶身。\n③ 连拍5张选最好。",
        "与镜5笔筒同款。",
        "可做2% slow push optional。",
        "❌ 标签方向乱\n❌ 桌面杂乱",
        "1.摆静物→2.测光→3.连拍",
        "硬切→镜12",
        "45°俯拍：📷斜上方对准产品排",
    ),
    Shot(
        12, "片尾定帧", "定帧 End Card", "正面", "固定", "3s", "后期/桌面",
        "【品牌落版】品牌绿渐变背景（上深下浅）。居中：娃哈哈AD钙奶产品正面大图。"
        "下方两行字幕：「娃哈哈AD钙奶，还是熟悉的味儿。」「给努力的你，补一口童年。」"
        "可选口播同字幕。",
        "无",
        "口播（可选，男/女均可）：同上字幕。\n品牌音效（可选，极短）。\nBGM落点收束。",
        "AD钙奶1瓶全新 | 绿色卡纸背景",
        "桌面靠窗自然光拍产品正面，后期抠图换绿底；或剪映品牌模板。",
        "产品正面静物 | 中心构图 | 留字幕安全区",
        "0s──1s──2s──3s\n 产品显  字幕1  字幕2全",
        "① 合规：不出现「治疗」「药用」。\n② 字幕≥48px（1080P）。",
        "产品包装与全片一致。",
        "最后1s BGM fade out。",
        "❌ 广告语违规\n❌ 产品模糊",
        "1.拍产品→2.抠图→3.加字→4.导出",
        "全片结束",
        "正面产品居中，字幕下1/3",
    ),
]


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    for p in (FONT_BOLD if bold else FONT_REG, FONT_SIM):
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            continue
    return ImageFont.load_default()


def wrap(text: str, w: int, f: ImageFont.FreeTypeFont) -> list[str]:
    c = max(8, w // (max(f.size, 10) // 2 + 1))
    out: list[str] = []
    for p in text.split("\n"):
        out.extend(textwrap.wrap(p, width=c) or [""])
    return out


def hatch(d: ImageDraw.ImageDraw, box: tuple[int, int, int, int], sp: int = 5, col=PENCIL_F) -> None:
    x0, y0, x1, y1 = box
    for i in range(x0 - y1, x1 + y1, sp):
        d.line([(i, y0), (i + y1 - y0, y1)], fill=col, width=1)


def crosshatch(d: ImageDraw.ImageDraw, box: tuple[int, int, int, int]) -> None:
    hatch(d, box, 6, PENCIL_F)
    x0, y0, x1, y1 = box
    for i in range(x0 - y1, x1 + y1, 7):
        d.line([(i + y1 - y0, y1), (i, y0)], fill=PENCIL_F, width=1)


def arrow(d: ImageDraw.ImageDraw, a: tuple[int, int], b: tuple[int, int], col=CAM, w: int = 3) -> None:
    d.line([a, b], fill=col, width=w)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for da in (2.5, -2.5):
        d.polygon([b, (int(b[0] - 12 * math.cos(ang + da)), int(b[1] - 12 * math.sin(ang + da)))], fill=col)


def paper_tex(d: ImageDraw.ImageDraw, box: tuple[int, int, int, int], seed: int) -> None:
    x0, y0, x1, y1 = box
    random.seed(seed)
    for _ in range(120):
        d.point((random.randint(x0, x1), random.randint(y0, y1)), fill=PAPER2)


def draw_lamp_det(d: ImageDraw.ImageDraw, x: int, y: int, h: int = 90) -> None:
    d.ellipse([x - 45, y + h - 8, x + 45, y + h + 38], fill=LAMP_GLOW, outline=PENCIL, width=1)
    d.line([(x, y), (x, y + h)], fill=PENCIL, width=3)
    d.polygon([(x - 28, y + h), (x + 28, y + h), (x + 20, y + h + 22), (x - 20, y + h + 22)], outline=PENCIL, width=2)
    for i in range(-20, 25, 8):
        d.line([(x + i, y + h + 22), (x + i - 15, y + h + 55)], fill=LAMP, width=1)


def draw_bottle_det(d: ImageDraw.ImageDraw, cx: int, cy: int, h: int = 60) -> None:
    w = int(h * 0.34)
    pts = [(cx - w, cy - h // 2 + 8), (cx + w, cy - h // 2 + 8), (cx + w - 4, cy + h // 2), (cx - w + 4, cy + h // 2)]
    d.polygon(pts, fill=PAPER, outline=PENCIL, width=2)
    crosshatch(d, (cx - w + 4, cy - 5, cx + w - 4, cy + h // 2 - 4))
    d.rectangle([cx - w // 3, cy - h // 2 - 3, cx + w // 3, cy - h // 2 + 10], outline=BRAND, width=2)
    d.rectangle([cx - w + 3, cy - 2, cx + w - 3, cy + 16], outline=BRAND, width=1)
    f = font(max(8, h // 8), True)
    d.text((cx - w + 6, cy), "AD钙", fill=BRAND, font=f)
    d.line([(cx, cy - h // 2 - 3), (cx, cy - h // 2 - 18)], fill=PENCIL, width=2)
    d.ellipse([cx - 6, cy - h // 2 - 24, cx + 6, cy - h // 2 - 12], outline=PENCIL, width=2)


def draw_person_det(
    d: ImageDraw.ImageDraw, cx: int, cy: int, sc: float = 1.0,
    sit: bool = True, dark: bool = False, act: str = "idle",
) -> None:
    s = sc
    bc = (35, 38, 42) if dark else PENCIL
    # head
    d.ellipse([cx - 11 * s, cy - 42 * s, cx + 11 * s, cy - 20 * s], outline=PENCIL, width=2)
    hatch(d, (int(cx - 9 * s), int(cy - 40 * s), int(cx + 9 * s), int(cy - 22 * s)), 7)
    # hair
    d.arc([cx - 12 * s, cy - 44 * s, cx + 12 * s, cy - 24 * s], 180, 0, fill=PENCIL, width=2)
    # body
    d.rounded_rectangle([cx - 16 * s, cy - 18 * s, cx + 16 * s, cy + 10 * s], radius=4, outline=bc, width=2)
    if sit:
        d.line([(cx - 12 * s, cy + 10 * s), (cx - 14 * s, cy + 32 * s)], fill=PENCIL, width=3)
        d.line([(cx + 12 * s, cy + 10 * s), (cx + 16 * s, cy + 32 * s)], fill=PENCIL, width=3)
    else:
        d.line([(cx - 10 * s, cy + 10 * s), (cx - 12 * s, cy + 45 * s)], fill=PENCIL, width=3)
        d.line([(cx + 10 * s, cy + 10 * s), (cx + 14 * s, cy + 45 * s)], fill=PENCIL, width=3)
    # arms by action
    if act == "rub_eye":
        d.line([(cx + 14 * s, cy - 8 * s), (cx + 28 * s, cy - 18 * s)], fill=PENCIL, width=2)
        d.line([(cx - 14 * s, cy - 5 * s), (cx - 5 * s, cy - 22 * s)], fill=PENCIL, width=3)
    elif act == "drink":
        d.line([(cx + 10 * s, cy - 5 * s), (cx + 35 * s, cy - 15 * s)], fill=PENCIL, width=2)
    elif act == "pass":
        d.line([(cx + 14 * s, cy), (cx + 38 * s, cy - 5 * s)], fill=PENCIL, width=2)
        d.line([(cx - 14 * s, cy), (cx - 30 * s, cy - 5 * s)], fill=PENCIL, width=2)
    elif act == "yawn":
        d.line([(cx + 14 * s, cy - 10 * s), (cx + 22 * s, cy - 25 * s)], fill=PENCIL, width=2)
    else:
        d.line([(cx + 14 * s, cy - 5 * s), (cx + 30 * s, cy + 8 * s)], fill=PENCIL, width=2)


def draw_desk_det(d: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y1: int) -> None:
    d.rounded_rectangle([x0, y0, x1, y1], radius=3, outline=PENCIL, width=2)
    hatch(d, (x0 + 6, y0 + 6, x1 - 6, y1 - 6), 9)
    for lx in (x0 + 18, x1 - 18):
        d.line([(lx, y1), (lx, y1 + 45)], fill=PENCIL, width=3)
        d.line([(lx - 8, y1 + 45), (lx + 8, y1 + 45)], fill=PENCIL, width=2)


def draw_monitor_det(d: ImageDraw.ImageDraw, x: int, y: int, w: int, h: int, lines: list[str] | None = None) -> None:
    d.rounded_rectangle([x, y, x + w, y + h], radius=2, outline=PENCIL, width=2, fill=PAPER)
    d.rectangle([x + 6, y + 6, x + w - 6, y + h - 6], outline=PENCIL_M, width=1)
    if lines:
        fy = font(11)
        for i, ln in enumerate(lines):
            d.text((x + 10, y + 12 + i * 18), ln, fill=INK if i == 0 else RED if "23:59" in ln else INK_M, font=fy)
    d.rectangle([x + w // 2 - 15, y + h, x + w // 2 + 15, y + h + 8], fill=PENCIL_M)


def draw_window(d: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y1: int) -> None:
    d.rectangle([x0, y0, x1, y1], outline=PENCIL, width=2)
    d.line([(x0 + (x1 - x0) // 2, y0), (x0 + (x1 - x0) // 2, y1)], fill=PENCIL_M, width=1)
    d.line([(x0, y0 + (y1 - y0) // 2), (x1, y0 + (y1 - y0) // 2)], fill=PENCIL_M, width=1)
    hatch(d, (x0 + 4, y0 + 4, x1 - 4, y1 - 4), 12, (200, 220, 235))


def draw_bunk(d: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y1: int) -> None:
    d.rectangle([x0, y0, x1, y1], outline=PENCIL, width=2)
    d.line([(x0, y0 + 18), (x1, y0 + 18)], fill=PENCIL_M, width=2)
    crosshatch(d, (x0 + 4, y0 + 22, x1 - 4, y1 - 4))
    d.rectangle([x0, y0 - 8, x1, y0 + 4], fill=PAPER, outline=PENCIL, width=1)
    d.text((x0 + 8, y0 + 30), "床帘", fill=INK_M, font=font(10))


def draw_camera_icon(d: ImageDraw.ImageDraw, x: int, y: int, label: str = "CAM") -> None:
    d.rectangle([x - 14, y - 10, x + 14, y + 10], outline=CAM, width=2)
    d.ellipse([x - 6, y - 6, x + 6, y + 6], outline=CAM, width=2)
    d.text((x - 16, y + 14), label, fill=CAM, font=font(10, True))


def draw_thirds(d: ImageDraw.ImageDraw, box: tuple[int, int, int, int]) -> None:
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    for i in (1, 2):
        d.line([(x0 + w * i // 3, y0), (x0 + w * i // 3, y1)], fill=(220, 100, 80), width=1)
        d.line([(x0, y0 + h * i // 3), (x1, y0 + h * i // 3)], fill=(220, 100, 80), width=1)


def render_main_frame(img: Image.Image, shot: Shot, box: tuple[int, int, int, int]) -> None:
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = box
    inner = (x0 + 10, y0 + 10, x1 - 10, y1 - 10)
    ix0, iy0, ix1, iy1 = inner
    iw, ih = ix1 - ix0, iy1 - iy0
    d.rounded_rectangle(inner, radius=4, fill=PAPER, outline=BORDER, width=3)
    paper_tex(d, inner, shot.no * 17)
    n = shot.no

    if n == 1:
        draw_window(d, ix1 - iw // 3, iy0 + 15, ix1 - 15, iy0 + ih // 3)
        draw_bunk(d, ix1 - iw // 3 - 10, iy0 + ih // 4, ix1 - 5, iy0 + ih // 2 + 20)
        draw_desk_det(d, ix0 + 30, iy0 + ih // 2 - 20, ix0 + iw * 2 // 3, iy1 - 35)
        draw_lamp_det(d, ix0 + 55, iy0 + ih // 2 - 110)
        draw_monitor_det(d, ix0 + iw // 4, iy0 + ih // 2 - 15, 100, 65)
        draw_person_det(d, ix0 + iw // 3 + 20, iy0 + ih // 2 + 25, 1.5, True, False, "rub_eye")
        draw_camera_icon(d, ix0 + 25, iy1 - 55, "A机")
        arrow(d, (ix0 + 40, iy1 - 45), (ix0 + iw // 3, iy0 + ih // 2 + 30))
        d.text((ix0 + 14, iy0 + 14), "①侧光  ②小夏MS  ③纵深背景", fill=INK_M, font=font(13))
    elif n == 2:
        draw_monitor_det(d, ix0 + 25, iy0 + 25, iw - 50, ih - 50, ["课程论文 - 待提交", "截止：今晚 23:59", "（空白段落...）"])
        d.rectangle([ix0 + 60, iy0 + ih - 80, ix0 + 62, iy0 + ih - 76], fill=INK)
        d.text((ix0 + 14, iy0 + 14), "俯拍90° · 屏幕特写", fill=INK_M, font=font(13))
    elif n == 3:
        d.rectangle([ix0 + 5, iy0 + 40, ix0 + 35, iy1 - 30], outline=PENCIL, width=3)
        d.text((ix0 + 8, iy0 + ih // 2), "门", fill=INK_M, font=font(11))
        draw_person_det(d, ix0 + iw // 3, iy0 + ih // 2 + 10, 1.3, False, True, "pass")
        for i in range(4):
            draw_bottle_det(d, ix0 + iw // 3 + 35 + i * 22, iy0 + ih // 2 - 55, 42)
        draw_person_det(d, ix1 - iw // 4, iy0 + ih // 2 + 30, 1.2, True, False, "idle")
        arrow(d, (ix0 + iw // 3 + 50, iy0 + ih // 2), (ix1 - iw // 4 - 20, iy0 + ih // 2 + 20), (200, 60, 60))
        d.text((ix0 + 14, iy0 + 14), "产品首次入画 · 标签清晰", fill=INK_M, font=font(13))
    elif n == 4:
        d.ellipse([ix0 + iw // 2 - 90, iy0 + ih // 2 - 30, ix0 + iw // 2 + 90, iy0 + ih // 2 + 60], outline=PENCIL_F, width=2)
        d.text((ix0 + iw // 2 - 30, iy0 + ih // 2 - 25), "浅景深", fill=INK_M, font=font(11))
        draw_bottle_det(d, ix0 + iw // 2, iy0 + ih // 2 + 10, 100)
        d.line([(ix0 + iw // 2 - 50, iy0 + ih // 2 - 70), (ix0 + iw // 2 - 15, iy0 + ih // 2 - 50)], fill=PENCIL, width=3)
        d.text((ix0 + iw // 2 + 25, iy0 + ih // 2 - 65), "吸管", fill=PENCIL, font=font(12))
        draw_lamp_det(d, ix0 + 30, iy0 + ih // 2 - 80, 50)
    elif n == 5:
        draw_desk_det(d, ix0 + 20, iy0 + ih // 4, ix1 - 20, iy1 - 15)
        dx0, dy0, dx1, dy1 = ix0 + 50, iy0 + ih // 3, ix1 - 50, iy1 - 40
        d.rectangle([dx0, dy0, dx1, dy1], outline=PENCIL, width=2)
        hatch(d, (dx0 + 4, dy0 + 4, dx1 - 4, dy1 - 4), 7)
        d.rectangle([dx0 + 15, dy0 + 15, dx0 + 95, dy0 + 95], outline=PENCIL, width=2)
        d.text((dx0 + 22, dy0 + 45), "童年照", fill=INK_M, font=font(11))
        d.ellipse([dx0 + 110, dy0 + 50, dx0 + 170, dy0 + 70], outline=PENCIL, width=2)
        d.text((dx0 + 118, dy0 + 75), "笔筒", fill=INK_M, font=font(10))
        draw_bottle_det(d, dx1 - 50, dy0 + 40, 38)
        arrow(d, (ix0 + iw // 2, iy0 + 20), (ix0 + iw // 2, dy0 + 10), (80, 120, 200))
        d.text((ix0 + 14, iy0 + 14), "俯拍 · 后期缓推102%", fill=INK_M, font=font(13))
    elif n == 6:
        draw_lamp_det(d, ix0 + 40, iy0 + 30, 70)
        draw_person_det(d, ix0 + iw // 2, iy0 + ih // 2 + 40, 2.0, True, False, "idle")
        d.ellipse([ix0 + iw // 2 - 6, iy0 + ih // 2 - 20, ix0 + iw // 2 + 2, iy0 + ih // 2 - 12], fill=LAMP)
        d.rectangle([ix0 + iw // 2 - 40, iy0 + ih // 2 + 15, ix0 + iw // 2 + 40, iy0 + ih // 2 + 75], outline=PENCIL, width=2)
        d.text((ix0 + iw // 2 - 30, iy0 + ih // 2 + 35), "童年照", fill=INK_M, font=font(11))
    elif n == 7:
        d.rounded_rectangle(inner, radius=4, fill=(22, 24, 28))
        f = font(22, True)
        d.text((ix0 + 50, iy0 + ih // 2 - 35), "原来想家的时候，", fill=(255, 255, 255), font=f)
        d.text((ix0 + 50, iy0 + ih // 2 + 5), "还是这个味道。", fill=(255, 255, 255), font=f)
        d.text((ix0 + 14, iy0 + 14), "GFX · 画外音字幕", fill=(180, 180, 190), font=font(13))
    elif n == 8:
        for i in range(6):
            d.line([(ix0 + 30 + i * 30, iy0 + 20), (ix0 + 10 + i * 30, iy1 - 60)], fill=PENCIL, width=2)
        d.line([(ix0, iy1 - 70), (ix1, iy1 - 70)], fill=PENCIL, width=2)
        d.rounded_rectangle([ix0 + iw // 3, iy1 - 68, ix1 - iw // 3, iy1 - 45], radius=2, outline=PENCIL, width=2)
        d.text((ix0 + 14, iy0 + 14), "Magic Hour · 空镜呼吸", fill=INK_M, font=font(13))
    elif n == 9:
        draw_desk_det(d, ix0 + 25, iy0 + ih // 2, ix0 + iw // 2 - 15, iy1 - 30)
        draw_desk_det(d, ix0 + iw // 2 + 15, iy0 + ih // 2, ix1 - 25, iy1 - 30)
        draw_lamp_det(d, ix0 + iw // 4, iy0 + ih // 2 - 70, 45)
        draw_lamp_det(d, ix1 - iw // 4, iy0 + ih // 2 - 70, 45)
        draw_person_det(d, ix0 + iw // 3, iy0 + ih // 2 + 10, 1.1, True, False, "pass")
        draw_person_det(d, ix1 - iw // 3, iy0 + ih // 2 + 10, 1.1, True, True, "pass")
        draw_bottle_det(d, ix0 + iw // 2 - 12, iy0 + ih // 2 + 25, 38)
        draw_bottle_det(d, ix0 + iw // 2 + 12, iy0 + ih // 2 + 25, 38)
        d.text((ix0 + iw // 2 - 18, iy0 + ih // 2 + 5), "碰", fill=RED, font=font(14, True))
    elif n == 10:
        d.rectangle([ix0 + 5, iy0 + 15, ix0 + 40, iy1 - 10], outline=PENCIL, width=3)
        d.text((ix0 + 10, iy0 + ih // 2 - 10), "门框", fill=INK_M, font=font(10))
        draw_lamp_det(d, ix0 + iw // 3, iy0 + ih // 2 - 55, 40)
        draw_lamp_det(d, ix1 - iw // 3, iy0 + ih // 2 - 55, 40)
        draw_person_det(d, ix0 + iw // 3, iy1 - 75, 0.75, True, False)
        draw_person_det(d, ix1 - iw // 3, iy1 - 75, 0.75, True, True)
        draw_camera_icon(d, ix0 + 22, iy0 + ih - 50, "A机")
    elif n == 11:
        draw_desk_det(d, ix0 + 25, iy0 + ih // 4, ix1 - 25, iy1 - 25)
        draw_lamp_det(d, ix1 - 70, iy0 + ih // 4 - 45, 40)
        for i in range(4):
            draw_bottle_det(d, ix0 + 90 + i * 58, iy0 + ih // 2 + 10, 58)
        d.text((ix0 + 14, iy0 + 14), "静物 · 标签统一↗", fill=INK_M, font=font(13))
    elif n == 12:
        for i in range(ih):
            t = i / max(ih, 1)
            c = tuple(int(BRAND[j] * (1 - t) + 255 * t) for j in range(3))
            d.line([(ix0, iy0 + i), (ix1, iy0 + i)], fill=c)
        draw_bottle_det(d, ix0 + iw // 2, iy0 + ih // 2 - 30, 130)
        f = font(17, True)
        d.text((ix0 + 35, iy1 - 70), "娃哈哈AD钙奶，还是熟悉的味儿", fill=BRAND, font=f)
        d.text((ix0 + 35, iy1 - 45), "给努力的你，补一口童年", fill=INK, font=font(15))

    draw_thirds(d, inner)
    # 景别标注
    d.text((ix1 - 80, iy0 + 8), shot.shot_size.split()[0], fill=(200, 80, 60), font=font(12, True))


def render_diagram_page(shot: Shot) -> Image.Image:
    W, H = 2480, 3508
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.text((60, 45), f"镜 {shot.no:02d}  ·  机位 / 灯光 / 执行细则", fill=INK, font=font(38, True))
    d.text((60, 100), f"{shot.scene}  |  {shot.duration}  |  {shot.location}", fill=INK_M, font=font(22))

    # 机位俯视图区域
    tb = (60, 150, 1180, 900)
    d.rounded_rectangle(tb, radius=6, outline=BORDER, width=2)
    d.text((tb[0] + 15, tb[1] + 10), "机位俯视图（Top View）", fill=BRAND, font=font(20, True))
    cx, cy = (tb[0] + tb[2]) // 2, (tb[1] + tb[3]) // 2
    d.rectangle([tb[0] + 40, tb[1] + 60, tb[2] - 40, tb[3] - 40], outline=PENCIL_F, width=1)

    n = shot.no
    if n in (1, 2, 4, 5, 6, 11):
        draw_desk_det(d, cx - 120, cy - 30, cx + 80, cy + 60)
        draw_lamp_det(d, cx - 80, cy - 100, 40)
        if n == 1:
            draw_person_det(d, cx - 20, cy + 20, 0.9, True, False, "rub_eye")
            draw_camera_icon(d, cx - 150, cy + 80)
            arrow(d, (cx - 135, cy + 75), (cx - 30, cy + 30))
        elif n == 4:
            draw_bottle_det(d, cx + 20, cy, 35)
            draw_camera_icon(d, cx + 120, cy)
            arrow(d, (cx + 105, cy), (cx + 35, cy))
        elif n == 5:
            d.rectangle([cx - 60, cy - 20, cx + 60, cy + 40], outline=PENCIL, width=2)
            draw_camera_icon(d, cx, cy - 80)
            arrow(d, (cx, cy - 65), (cx, cy - 25))
        elif n == 6:
            draw_person_det(d, cx, cy + 10, 0.9, True, False)
            draw_camera_icon(d, cx, cy + 120)
            arrow(d, (cx, cy + 105), (cx, cy + 35))
        elif n == 11:
            for i in range(4):
                draw_bottle_det(d, cx - 60 + i * 35, cy, 30)
            draw_camera_icon(d, cx - 100, cy - 80)
            arrow(d, (cx - 85, cy - 70), (cx - 20, cy - 10))
        else:
            draw_monitor_det(d, cx - 40, cy - 20, 80, 50, ["论文"])
            draw_camera_icon(d, cx, cy - 100)
    elif n == 3:
        d.rectangle([tb[0] + 60, cy - 80, tb[0] + 100, cy + 80], outline=PENCIL, width=2)
        draw_person_det(d, cx - 80, cy, 0.8, False, True, "pass")
        draw_person_det(d, cx + 100, cy + 30, 0.8, True, False)
        draw_camera_icon(d, cx - 50, cy + 100)
        arrow(d, (cx - 40, cy + 90), (cx, cy + 20))
    elif n in (9, 10):
        draw_desk_det(d, cx - 150, cy, cx - 20, cy + 70)
        draw_desk_det(d, cx + 20, cy, cx + 150, cy + 70)
        draw_person_det(d, cx - 80, cy + 30, 0.7, True, False)
        draw_person_det(d, cx + 80, cy + 30, 0.7, True, True)
        if n == 10:
            d.rectangle([tb[0] + 55, cy - 90, tb[0] + 85, cy + 90], outline=CAM, width=2)
            draw_camera_icon(d, tb[0] + 70, cy + 110)
        else:
            draw_camera_icon(d, cx, cy + 130)
            arrow(d, (cx, cy + 115), (cx, cy + 50))
    elif n == 8:
        d.line([(tb[0] + 80, cy + 60), (tb[2] - 80, cy + 60)], fill=PENCIL, width=2)
        for i in range(4):
            d.line([(cx - 60 + i * 35, cy - 80), (cx - 80 + i * 35, cy + 50)], fill=PENCIL, width=2)
        draw_camera_icon(d, cx, cy + 100)
    elif n in (7, 12):
        d.text((cx - 100, cy - 20), "后期制作 · 无实拍机位", fill=INK_M, font=font(18))
        d.text((cx - 120, cy + 20), shot.diagram_desc, fill=INK, font=font(16))

    d.text((tb[0] + 15, tb[3] - 35), shot.diagram_desc, fill=INK_M, font=font(16))

    # 灯光示意图
    lb = (1220, 150, 2340, 900)
    d.rounded_rectangle(lb, radius=6, outline=BORDER, width=2)
    d.text((lb[0] + 15, lb[1] + 10), "灯光 / 设备", fill=BRAND, font=font(20, True))
    ly = lb[1] + 55
    for label, content in [("灯光", shot.lighting), ("摄影参数", shot.camera_tech)]:
        d.text((lb[0] + 20, ly), label, fill=INK, font=font(18, True))
        ly += 30
        for ln in wrap(content, lb[2] - lb[0] - 40, font(16)):
            d.text((lb[0] + 20, ly), ln, fill=INK_M, font=font(16))
            ly += 24
        ly += 15

    # 时间轴
    d.text((60, 930), "镜头内时间轴", fill=BRAND, font=font(22, True))
    d.rounded_rectangle([60, 970, 2340, 1060], radius=4, outline=BORDER, width=2, fill=(255, 255, 252))
    d.text((80, 995), shot.timing, fill=INK, font=font(17))

    # 下方详细区块
    y = 1100
    sections = [
        ("分步执行", shot.steps),
        ("连贯性 / 连戏", shot.continuity),
        ("后期处理", shot.post),
        ("转场至下一镜", shot.transition),
        ("常见错误 ❌", shot.mistakes),
    ]
    col_w = 1100
    for i, (label, content) in enumerate(sections):
        col = i % 2
        row = i // 2
        x = 60 + col * (col_w + 60)
        yy = y + row * 420
        d.text((x, yy), label, fill=BRAND, font=font(20, True))
        yy += 32
        for ln in wrap(content, col_w - 20, font(17)):
            d.text((x, yy), ln, fill=INK, font=font(17))
            yy += 26

    d.rectangle([0, H - 55, W, H], fill=BRAND)
    d.text((60, H - 48), "娃哈哈 AD钙奶 · 完整细化分镜 · 机位与执行页", fill=(255, 255, 255), font=font(20, True))
    d.text((W - 280, H - 48), f"镜 {shot.no:02d} · B页", fill=(255, 255, 255), font=font(20))
    return img


def render_main_page(shot: Shot) -> Image.Image:
    W, H = 2480, 3508
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.text((60, 45), f"镜 {shot.no:02d}  ·  素描分镜 · 主画面", fill=INK, font=font(38, True))
    meta = f"{shot.scene}  |  {shot.shot_size}  |  {shot.angle}  |  {shot.movement}  |  {shot.duration}  |  {shot.location}"
    d.text((60, 100), meta, fill=INK_M, font=font(21))

    fb = (60, 145, 2340, 1465)
    d.rounded_rectangle(fb, radius=6, outline=BORDER, width=3)
    render_main_frame(img, shot, (fb[0] + 8, fb[1] + 8, fb[2] - 8, fb[3] - 8))

    if "缓推" in shot.movement or "推" in shot.movement:
        d.text((80, fb[3] + 10), "↗ 缓推：固定机位实拍 + 后期关键帧缩放102%", fill=RED, font=font(18, True))

    y = 1500
    blocks = [
        ("画面内容", shot.visual),
        ("演员动作（按时间）", shot.actor_action),
        ("声音 / 对白", shot.audio),
        ("道具清单", shot.props),
        ("拍摄要点", shot.note),
    ]
    for label, content in blocks:
        d.text((60, y), label, fill=BRAND, font=font(22, True))
        y += 34
        for ln in wrap(content, 2280, font(18)):
            d.text((60, y), ln, fill=INK, font=font(18))
            y += 27
        y += 8

    d.rectangle([0, H - 55, W, H], fill=BRAND)
    d.text((60, H - 48), "娃哈哈 AD钙奶 · 还是那口熟悉的味儿 · 完整细化版", fill=(255, 255, 255), font=font(20, True))
    d.text((W - 280, H - 48), f"镜 {shot.no:02d} · A页", fill=(255, 255, 255), font=font(20))
    return img


def render_cover() -> Image.Image:
    W, H = 2480, 3508
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    hatch(d, (0, 0, W, H // 2), 14)
    d.text((W // 2 - 500, 180), "娃哈哈 AD钙奶", fill=BRAND, font=font(64, True))
    d.text((W // 2 - 440, 280), "还是那口熟悉的味儿", fill=INK, font=font(44))
    d.text((W // 2 - 520, 360), "广告分镜头脚本 · 完整细化版 · 素描风专业绘制", fill=INK_M, font=font(28))
    draw_bottle_det(d, W // 2, H // 2 - 60, 180)
    specs = [
        "12 镜头 × 双页（主画面 + 机位/灯光/执行细则）= 24 页分镜",
        "期末宿舍场景 · 室友温情 · 时长约 45 秒",
        "含：时间轴 · 摄影参数 · 连贯性 · 常见错误 · 分步执行",
        "依据：《娃哈哈AD钙奶》广告策划（修订版）",
    ]
    yy = H // 2 + 140
    for s in specs:
        d.text((W // 2 - 480, yy), s, fill=INK, font=font(24))
        yy += 48
    d.rectangle([0, H - 60, W, H], fill=BRAND)
    d.text((60, H - 50), "广播电视编导 · 期末广告拍摄 · 质量优先 · 小白可逐步执行", fill=(255, 255, 255), font=font(22))
    return img


def render_index() -> Image.Image:
    W, H = 2480, 3508
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.text((60, 40), "12 镜总览 · 剧情线 & 实拍分组", fill=INK, font=font(36, True))
    d.text((60, 100), "剧情线：疲惫(1-2) → 室友送暖(3-4) → 回忆(5-7) → 呼吸(8) → 默契(9-10) → 产品(11-12)", fill=INK_M, font=font(20))

    y = 160
    for s in SHOTS:
        d.text((60, y), f"镜{s.no:02d}", fill=BRAND, font=font(20, True))
        d.text((140, y), f"{s.shot_size} {s.duration} {s.scene}", fill=INK, font=font(18))
        d.text((140, y + 26), s.visual[:85] + "...", fill=INK_M, font=font(15))
        y += 68

    groups = [
        "A组·桌面特写（同机位）：镜 2 → 4 → 5 → 11",
        "B组·双人（同机位）：镜 3 → 9 → 10",
        "C组·单人：镜 1 → 6",
        "D组·补录/后期：镜 7 · 8 · 12",
    ]
    y += 30
    d.text((60, y), "实拍分组建议", fill=BRAND, font=font(24, True))
    y += 40
    for g in groups:
        d.text((80, y), g, fill=INK, font=font(20))
        y += 36
    return img


def build_checklist(path: Path) -> None:
    lines = ["《还是那口熟悉的味儿》完整细化 · 拍摄日检查表", "=" * 50, ""]
    groups = [("A组", [2, 4, 5, 11]), ("B组", [3, 9, 10]), ("C组", [1, 6]), ("D组", [7, 8, 12])]
    sm = {s.no: s for s in SHOTS}
    for gn, nums in groups:
        lines.append(f"\n【{gn}】")
        for n in nums:
            s = sm[n]
            lines += [
                f"□ 镜{s.no:02d} [{s.duration}] {s.scene}",
                f"   画面: {s.visual[:90]}",
                f"   动作: {s.actor_action[:80]}",
                f"   灯光: {s.lighting[:80]}",
                f"   参数: {s.camera_tech[:80]}",
                f"   步骤: {s.steps}",
                f"   避免: {s.mistakes[:80]}",
                "",
            ]
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    png_a = OUT / "A主画面"
    png_b = OUT / "B机位细则"
    png_a.mkdir(exist_ok=True)
    png_b.mkdir(exist_ok=True)

    all_pages: list[Image.Image] = []
    cover = render_cover()
    index = render_index()
    cover.save(OUT / "00_封面.png", dpi=(300, 300))
    index.save(OUT / "01_总览.png", dpi=(300, 300))
    all_pages.extend([cover, index])

    for shot in SHOTS:
        pa = render_main_page(shot)
        pb = render_diagram_page(shot)
        pa.save(png_a / f"镜{shot.no:02d}A_主画面.png", dpi=(300, 300))
        pb.save(png_b / f"镜{shot.no:02d}B_机位细则.png", dpi=(300, 300))
        all_pages.extend([pa, pb])
        print(f"saved shot {shot.no:02d} A+B")

    pdf = OUT / "娃哈哈AD钙奶-分镜头完整细化版-素描风.pdf"
    rgb = [p.convert("RGB") for p in all_pages]
    rgb[0].save(pdf, "PDF", resolution=300.0, save_all=True, append_images=rgb[1:])
    print("saved", pdf)
    build_checklist(OUT / "拍摄日检查表-完整版.txt")
    print("DONE →", OUT)


if __name__ == "__main__":
    main()
