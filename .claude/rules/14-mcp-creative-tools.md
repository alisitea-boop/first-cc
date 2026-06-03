# MCP 创意工具集成

## Pictify（生图/PDF）
- pictify_create_image: html+width+height → 海报/OG/社交图
- pictify_render_pdf / pictify_render_multi_page_pdf: 分镜册 PDF
- pictify_batch_render: 批量关键帧
- 根元素必须设固定 width/height px

## devsigner（UI）
- design_wizard / generate_page: 从零页面
- design_review / render_and_review: 评审+截图
- color_palette / generate_style_guide: 设计系统
- figma_to_code / figma_inspect: Figma 工作流
- screenshot_to_code: 截图还原 UI

## mcp-video
- 剪辑、字幕、转码、合成

## 调用顺序
1. 先 HTML 原型 → 2. Pictify 出图 → 3. devsigner 评审 → 4. 迭代