# 创意模式（Creative Mode）

> 与 SDLC 开发模式并行。创意任务不走 PRD/P 阶段。

## 模式切换

| 模式 | 触发 | 行为 |
|------|------|------|
| creative | /creative、创意模式 | 全开放创作 |
| dev | /dev、实现/修复/重构 | 严格 SDLC |
| auto | 默认 | 关键词自动识别 |

识别后 Edit project-state.md 更新 task_mode。

## 创意工作流 C1→C4

| 阶段 | 动作 | 输出 |
|------|------|------|
| C1 | 3 个创意方向 | .claude/creative-brief.md |
| C2 | 创作+生图+脚本 | 可预览文件 |
| C3 | design-review 5维评分 | 改进版 |
| C4 | 交付清单 | 路径+用法 |

## MCP 工具

Pictify: pictify_create_image, pictify_render_pdf, pictify_batch_render
devsigner: design_wizard, generate_page, design_review, color_palette, figma_to_code
mcp-video: 剪辑/合成/字幕
ui-ux-pro-max skill: 所有 UI 强制

## Agent

UI/海报: creative-director → design-review
分镜: storyboard-generator + Pictify
剧本: script-doctor | PPT: ppt-structure | 策略: logic-strategist