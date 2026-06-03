# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 仓库性质

本仓库是一个 **Claude Code 双模式工作区**，不含独立应用代码。主体内容为：
- 创意产出物（`designs/`、`assets/`、`frames/`、`scripts/`）
- SDLC 项目状态与规则（`.claude/`）
- 桌面布局工具（`desktop-layout/`）

无 build/lint/test 命令（无 package.json / pyproject.toml）。

---

## 模式路由

| task_mode | 触发关键词 | 工作流 |
|-----------|-----------|--------|
| `creative` | 设计 UI 海报 分镜 剧本 广告 动画 PPT 策划 | C1→C4，不走 PRD |
| `dev` | 实现 修复 重构 API 测试 部署 bug 编码 | P0→P5，严格 PRD |
| `auto` | 默认 | 关键词自动识别后写入 project-state.md |

切换模式后必须 Edit `.claude/project-state.md` 更新 `task_mode`。

---

## 创意工作流 C1→C4

| 阶段 | 动作 |
|------|------|
| C1 | 3 个方向 Brief → `.claude/creative-brief.md` |
| C2 | 创作 + Pictify 生图 + 脚本 |
| C3 | design-review 5维评分 → 改进版 |
| C4 | 交付清单：路径 + 预览命令 + 修改指引 |

UI 任务强制调用 `ui-ux-pro-max` skill；关键视觉优先 Pictify MCP，失败降级为自包含 HTML。

---

## SDLC 开发工作流 P0→P5

P1 有 5 个必须确认的决策点（需求→技术栈→PRD→架构→原型），全部确认后自动推进 P2。
PRD 写入 `.claude/prd.md`（≤150行），锁定后不得擅改。
P4 是**唯一**正式审查关卡（`/review`）。

---

## 关键文件

| 文件 | 用途 |
|------|------|
| `.claude/project-state.md` | 当前模式、阶段、任务描述，每次会话必读 |
| `.claude/prd.md` | 当前任务 PRD（dev 模式） |
| `.claude/CREATIVE.md` | 创意模式详细规则 |
| `.claude/rules/` | 01-14 规则文件（阶段、编码、测试、Git、UI等） |
| `.claude/agents/` | 子 Agent 定义（creative-director、sdlc-coder 等） |
| `.claude/settings.json` | Hooks 配置、权限白名单 |

---

## Hooks 体系

所有 hook 通过 `.claude/hooks/run-hook.ps1` 统一分发（PowerShell）：

| Hook 事件 | 脚本 | 作用 |
|-----------|------|------|
| `SessionStart` | `session-start` | 读取 project-state，注入阶段提醒 |
| `UserPromptSubmit` | `user-prompt-submit` | 每轮注入当前模式/阶段上下文 |
| `PreToolUse Write\|Edit` | `check-phase-write` | 防止错误阶段写文件 |
| `PreToolUse Bash` | `check-phase-test` | 防止错误阶段执行命令 |
| `PreCompact` | `pre-compact` | 压缩前保存状态快照 |
| `SubagentStart/Stop` | `subagent-start/stop` | 子 Agent 注入 PRD + 工具限制 |

---

## Agent 派发规则

- UI/海报：`creative-director` → `design-review`
- 分镜：`storyboard-generator` + Pictify
- 剧本：`script-doctor`
- P2 并行编码：`sdlc-coder`（≥2个独立模块时）
- P3 并行测试：`sdlc-tester`
- P4 并行审查：`sdlc-reviewer`（modified_files ≥5 时）

最多 2 个并行子 Agent；单文件 / <50行直接主 Agent 完成。

---

## MCP 工具

| 工具 | 用途 |
|------|------|
| `pictify_create_image` | HTML → 海报/关键帧图片 |
| `pictify_render_pdf` | 分镜册 PDF |
| `design_wizard` / `generate_page` | devsigner 从零页面 |
| `design_review` | devsigner 评审 + 截图 |

Pictify 根元素必须设固定 `width`/`height`（px）。

---

## 产出物目录约定

| 路径 | 内容 |
|------|------|
| `designs/` | HTML 原型、UI 设计稿 |
| `assets/` | 图片、视频关键帧、角色参考图 |
| `frames/` | 逐帧导出图 |
| `scripts/` | 广告/分镜脚本 |
| `.claude/archive/` | 归档的旧任务（completed_tasks ≥5 时自动归档） |
