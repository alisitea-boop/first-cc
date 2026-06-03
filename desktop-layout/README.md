# 桌面布局方案

根据「壁纸顶部为常用软件槽位」设计的分区布局。

## 恢复改动前

```powershell
powershell -ExecutionPolicy Bypass -File "d:\first cc\desktop-layout\Restore-DesktopLayout.ps1"
```

会开启「自动排列图标」、重启资源管理器，并把曾移走的文档放回桌面。（当时未备份每个图标坐标，无法精确还原到改之前的每一个位置。）

## 三步应用

1. **预览**：双击 `layout-preview.html`，拖入你的壁纸，对照分区
2. **准备**：桌面右键 → 查看 → **取消**「自动排列图标」
3. **应用**：
   ```powershell
   powershell -ExecutionPolicy Bypass -File "d:\first cc\desktop-layout\Apply-DesktopLayout.ps1"
   ```

## 分区说明

| 区域 | 位置 | 内容 |
|------|------|------|
| **顶部中间** | 横排居中、显眼 | 微信、QQ、Cursor、Spotify、Chrome |
| **桌面最左侧** | 单列自上而下 | 剪映、Adobe、Canva、Office、Edge、Telegram、抖音 |
| **桌面最右侧** | 单列自上而下 | 游戏、网盘、远程、康娜链接等 |

大文件 `全球百位著名导演0.2.docx` 会移到 `文档\Desktop-Archive\`。

## 自定义

编辑 `layout.json` 里的 `assignments` 可改每个分区放哪些快捷方式。

若壁纸不是 1920×1080，可微调 `xStart`、`xStep`、`y` 数值。

## 壁纸文件

当前系统登记的壁纸路径已丢失，请在预览页拖入实际壁纸核对顶部槽位是否对齐。
