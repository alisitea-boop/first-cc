# 创意模式规则

## 触发
task_mode=creative 或 auto识别为创意任务

## 行为
- 不走 SDLC 五决策点，走 C1→C4
- 输出长度不限，至少 2 方案对比
- 默认直接生成文件，最多问 1 个关键问题
- UI: ui-ux-pro-max + Tailwind CDN 自包含 HTML
- 关键视觉: 优先 Pictify MCP，失败则 HTML 兜底
- 影视: 引用 screenwriting cinematography directing animation 规则
- auto-ui 与 auto-scene-workflow 优先于 ui-design 的「先问三问」

## 写入放行（hooks）
- task_mode=creative: 全开放
- task_mode=auto: html/css/py/js 在 designs/scripts/assets 等路径放行

## 禁止
- 创意任务走 PRD 锁定
- 输出精简限制
- P0 拒绝写 html/css/py/js