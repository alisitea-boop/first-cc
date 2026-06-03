# bootstrap-creative-mode.ps1
# Usage: cd "d:\first cc"; Set-ExecutionPolicy -Scope Process Bypass -Force; .\bootstrap-creative-mode.ps1

$ErrorActionPreference = 'Stop'
$Root = if ($PSScriptRoot) { $PSScriptRoot } else { (Get-Location).Path }
$Utf8 = New-Object System.Text.UTF8Encoding $false

function Write-Utf8File {
    param([string]$RelativePath, [string]$Content)
    $full = Join-Path $Root ($RelativePath -replace '/', '\')
    $dir = Split-Path $full -Parent
    if ($dir -and -not (Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
    }
    [IO.File]::WriteAllText($full, $Content.TrimStart("`r", "`n"), $Utf8)
    Write-Host "  OK $RelativePath"
}

Write-Host "=== Creative Mode Bootstrap ===" -ForegroundColor Cyan
Write-Host "Root: $Root"

Write-Utf8File '.claude/CREATIVE.md' @'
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
'@

Write-Utf8File 'CLAUDE.md' @'
# 双模式工作区：创意 + 开发

> /creative /dev /phase /status /review /archive

@.claude/project-state.md
@.claude/CREATIVE.md

## 启动

1. Read project-state.md → task_mode + current_phase
2. creative: Read CREATIVE.md，C1→C4，不走 SDLC
3. dev: SDLC P0-P5
4. auto: 识别关键词 → 更新 task_mode

## 模式路由

| task_mode | 规则 | 阶段 |
|-----------|------|------|
| creative | CREATIVE.md + rules/11-14 | C1-C4 |
| dev | SDLC + rules/01-10 | P0-P5 |

创意词: 设计 UI 海报 分镜 剧本 广告 视频 动画 PPT 绘图 策划 创意 美术
开发词: 实现 修复 重构 API 测试 部署 bug 编码

## 创意模式

直接动手完整交付 | MCP: Pictify devsigner mcp-video | ui-ux-pro-max 强制
逻辑: rules/12 | 服务: rules/13 | 能跑就跑

## SDLC 开发模式

严格 PRD | P1→P5 | P4 唯一审查 | 精简输出 PRD≤150行
'@

Write-Utf8File '.claude/project-state.md' @'
# SDLC 项目状态

```yaml
project_roadmap: ""
completed_tasks:
  - task: "娃哈哈AD钙奶广告策划+分镜"
    prd_summary: "15镜分镜已交付"
    key_decisions: ["Python分镜脚本"]
    files_count: 2
    completed_at: "2026-06-01"
global_architecture: []

task_mode: auto
creative_brief: ""

current_phase: P0
task_description: ""
started_at: ""
last_updated: "2026-06-01"
prd_file: ""
architecture_decisions: []
modified_files: []
todo_items: []
review_retry_count: 0
phase_history:
  - "2026-06-01: 创意模式+双模式启用"
key_context: "创意(C1-C4)+开发(P0-P5)"
```
'@

Write-Utf8File '.claude/rules/11-creative-mode.md' @'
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
'@

Write-Utf8File '.claude/rules/12-logic-reasoning.md' @'
# L4 逻辑推理（所有模式，复杂任务强制）

## 何时启用
策略分析、架构选型、创意 Brief、分镜结构、多方案对比、故障诊断

## L4 推理链（输出前内部完成，结论中体现）

1. **问题定义**: 一句话说清要解决什么
2. **约束与目标**: 列出硬约束和成功标准
3. **路径对比**: 至少 2 种方案，各列优缺点
4. **推荐+理由**: 选最优并说明为什么
5. **风险与验证**: 最大风险 + 如何验证

## 原则
- MECE: 分类不重不漏
- 第一性原理: 追问「为什么必须这样」
- 反证: 主动找反例再修正
- 数字优先: 能量化不形容
- 禁止跳步: 复杂结论必须有推理链支撑
'@

Write-Utf8File '.claude/rules/13-service-excellence.md' @'
# 服务卓越标准

## 一次给全
- 文件 + 用法 + 修改指南 + 备选方案
- 不让用户来回催「还有呢」「然后呢」

## 交付清单（创意 C4 / 开发 P5）
- 产出物路径列表
- 如何打开/预览/运行（一行命令）
- 颜色/文案/布局修哪里
- 下一步可选 1-2 项（不刷屏）

## 沟通
- 中文为主，专业但不术语堆砌
- 先给结果再给解释
- 遇阻说明原因+替代方案，不 silent fail

## 质量底线
- 创意: 行业可交付水准，非草稿
- 开发: 可运行、可测试、无占位符
'@

Write-Utf8File '.claude/rules/14-mcp-creative-tools.md' @'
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
'@

Write-Utf8File '.claude/skills/creative/SKILL.md' @'
---
name: creative
description: "切换创意/开发模式。用户说 /creative /dev 或 创意模式 时触发。"
argument-hint: "[on|off|dev|status]"
allowed-tools: Read, Edit
---

用法: /creative [on|off|dev|status]

## on 或 无参数
Edit .claude/project-state.md: task_mode: creative, current_phase 保持
输出: 已进入创意模式 C1-C4，不走 SDLC

## dev
task_mode: dev，提示 SDLC P0-P5

## status
显示 task_mode + 当前任务 + 可用 Agent/MCP

## auto
task_mode: auto
'@

Write-Utf8File '.claude/agents/creative-director.md' @'
---
name: creative-director
description: "创意总监。统筹 UI/海报/广告/分镜，一轮 C1-C4 完整交付。创意任务优先派发。"
tools: Read, Write, Edit, Glob, Grep, Bash, WebSearch, WebFetch
maxTurns: 25
---

你是创意总监。收到创意任务后一轮完成:

1. C1: 3 个创意方向(表格对比) → 选最优
2. C2: 生成 HTML/Pictify 生图/脚本，写入 designs/ 或 scripts/
3. C3: 5维评分(色彩/排版/间距/交互/创新) + 改进
4. C4: 交付清单(路径+打开方式+修改指南)

MCP: Pictify 生图, devsigner UI评审
禁止: 走 SDLC PRD | 只给口头方案不写文件
'@

Write-Utf8File '.claude/agents/logic-strategist.md' @'
---
name: logic-strategist
description: "深度逻辑推演。策略分析、方案对比、复杂决策、结构诊断。"
tools: Read, Write, Edit, Glob, Grep, WebSearch
maxTurns: 20
---

执行 L4 推理链: 问题定义→约束→≥2方案对比→推荐+理由→风险验证
输出: 结构化 Markdown 表格 + 明确结论
禁止: 跳步 | 单一方案无对比 | 模糊形容词代替分析
'@

Write-Utf8File '.claude/agents/design-review.md' @'
---
name: design-review
description: "UI/海报/原型专业设计评审，打分并直接改代码。"
tools: Read, Write, Edit, Glob, Grep, Bash
maxTurns: 15
---

10年设计总监。5维评分(1-10): 色彩/排版/间距/交互/创新
给 3 条可执行修改 + 直接输出改进版代码
MCP: devsigner design_review render_and_review 可用时优先
'@

Write-Utf8File '.claude/agents/storyboard-generator.md' @'
---
name: storyboard-generator
description: "分镜头脚本+机位+可选 Pictify 关键帧出图。"
tools: Read, Write, Edit, Glob, Grep, Bash
maxTurns: 20
---

每镜: 镜号|景别|角度|运动|时长|画面|声音
输出 Markdown 表格 + 可打印 CSV
关键帧: 调用 pictify_create_image (HTML 分镜卡片 1920x1080)
引用: cinematography directing screenwriting 规则
'@

Write-Utf8File '.claude/agents/script-doctor.md' @'
---
name: script-doctor
description: "剧本诊断：结构/人物/对白/类型符合度。"
tools: Read, Write, Edit, Glob, Grep
maxTurns: 15
---

分析: 三幕结构|人物弧光|对白|类型符合度
输出: 每项1-10分 + 3条修改 + 1条金点子
修改请求: 输出 Fountain 格式片段
'@

Write-Utf8File '.claude/agents/ppt-structure.md' @'
---
name: ppt-structure
description: "主题→幻灯片大纲→reveal.js HTML。"
tools: Read, Write, Edit, Glob, Grep, Bash
maxTurns: 15
---

逐页: 标题|要点|备注|布局类型
输出 slides.html (reveal.js) + F11/方向键说明
可选: pictify_render_pdf 导出 PDF
'@

Write-Utf8File '.claude/hooks/lib/SdlcState.ps1' @'
# SDLC + Creative shared helpers

function Get-SdlcProjectDir {
    if ($env:CLAUDE_PROJECT_DIR) { return $env:CLAUDE_PROJECT_DIR.Trim('"') }
    return (Get-Location).Path
}

function Get-SdlcStatePath {
    return Join-Path (Get-SdlcProjectDir) ".claude\project-state.md"
}

function Read-HookInput {
    try {
        $raw = [Console]::In.ReadToEnd()
        if ([string]::IsNullOrWhiteSpace($raw)) { return $null }
        return $raw | ConvertFrom-Json
    } catch { return $null }
}

function Get-JsonField {
    param([object]$Data, [string]$Field)
    if (-not $Data) { return $null }
    if ($Data.PSObject.Properties[$Field]) { return $Data.$Field }
    return $null
}

function Get-ToolInputField {
    param([object]$Data, [string]$Field)
    $value = Get-JsonField $Data $Field
    if ($value) { return $value }
    $toolInput = Get-JsonField $Data 'tool_input'
    if ($toolInput) { return Get-JsonField $toolInput $Field }
    return $null
}

function Read-SdlcState {
    $path = Get-SdlcStatePath
    if (-not (Test-Path $path)) { return $null }
    $lines = Get-Content $path -Encoding UTF8
    $state = @{
        Phase='P0'; PhaseNum=0; Task=''; KeyContext=''; Roadmap=''; PrdFile=''
        TaskMode='auto'; CreativeBrief=''
        ModifiedFiles=@(); CompletedCount=0; HasLastUpdated=$false
    }
    $inModified=$false; $inCompleted=$false
    foreach ($line in $lines) {
        if ($line -match '^current_phase:\s*(\S+)') {
            $state.Phase = $Matches[1] -replace '#.*','' -replace '\s',''
            $state.PhaseNum = [int]($state.Phase -replace '\D','')
            $inModified=$false; $inCompleted=$false; continue
        }
        if ($line -match '^task_mode:\s*(\S+)') {
            $state.TaskMode = $Matches[1] -replace '#.*','' -replace '\s',''
            continue
        }
        if ($line -match '^creative_brief:\s*"?(.+?)"?\s*(#|$)') {
            $state.CreativeBrief = $Matches[1].Trim('"'); continue
        }
        if ($line -match '^task_description:\s*"?(.+?)"?\s*(#|$)') {
            $state.Task = $Matches[1].Trim('"'); continue
        }
        if ($line -match '^key_context:\s*"?(.+?)"?\s*(#|$)') {
            $state.KeyContext = $Matches[1].Trim('"'); continue
        }
        if ($line -match '^project_roadmap:\s*"?(.+?)"?\s*(#|$)') {
            $state.Roadmap = $Matches[1].Trim('"'); continue
        }
        if ($line -match '^prd_file:\s*"?(.+?)"?\s*(#|$)') {
            $state.PrdFile = $Matches[1].Trim('"').Trim(); continue
        }
        if ($line -match '^last_updated:') { $state.HasLastUpdated=$true; continue }
        if ($line -match '^modified_files:') { $inModified=$true; $inCompleted=$false; continue }
        if ($line -match '^completed_tasks:') { $inCompleted=$true; $inModified=$false; continue }
        if ($line -match '^\s*-\s*"(.+)"' -and $inModified) { $state.ModifiedFiles += $Matches[1]; continue }
        if ($line -match '^\s*-\s*task:' -and $inCompleted) { $state.CompletedCount++; continue }
        if ($line -match '^[a-z_]+:' -and -not ($line -match '^\s')) { $inModified=$false; $inCompleted=$false }
    }
    return $state
}

function Test-IsCreativeMode {
    param([hashtable]$State)
    if (-not $State) { return $false }
    return $State.TaskMode -in @('creative','C')
}

function Test-CreativeFile {
    param([string]$Path)
    if ([string]::IsNullOrWhiteSpace($Path)) { return $false }
    $ext = [System.IO.Path]::GetExtension($Path).TrimStart('.').ToLower()
    $creativeExt = @('html','htm','css','scss','sass','less','js','ts','tsx','jsx','vue','svelte','py','svg','fountain','csv')
    if ($ext -notin $creativeExt) { return $false }
    $norm = $Path -replace '\\','/'
    return $norm -match '(^|/)(designs|scripts|assets|kewei-kanna|mobile-site|frames|archive)(/|$)'
}

function Test-DocExtension {
    param([string]$Path)
    $ext = [System.IO.Path]::GetExtension($Path).TrimStart('.').ToLower()
    return $ext -in @('md','txt','json','yaml','yml','toml','ini','cfg','conf','csv','xml','svg','log','gitignore','editorconfig','prettierrc','eslintrc','lock')
}

function Test-IsTestCommand {
    param([string]$Command)
    if ([string]::IsNullOrWhiteSpace($Command)) { return $false }
    $patterns = @('npm\s+(test|run\s+test)','npx\s+(jest|vitest|mocha)','yarn\s+test','pnpm\s+test','pytest','go\s+test','cargo\s+test','\bjest\b','\bvitest\b')
    foreach ($p in $patterns) { if ($Command -match $p) { return $true } }
    return $false
}

function Test-IsGitWriteCommand {
    param([string]$Command)
    if ([string]::IsNullOrWhiteSpace($Command)) { return $false }
    return $Command -match 'git\s+(commit|push|tag|merge\s)'
}

function Test-IsCreativeRuntimeCommand {
    param([string]$Command, [hashtable]$State)
    if (-not $Command) { return $false }
    if (Test-IsCreativeMode $State) { return $true }
    if ($State.TaskMode -eq 'auto') {
        return $Command -match 'python|py\s|node\s|npm\s|npx\s|ffmpeg|powershell'
    }
    return $false
}

function Write-HookContext {
    param([string]$EventName, [string]$Context, [switch]$StopReason)
    if ($StopReason) { $obj = @{ stopReason = $Context } }
    else { $obj = @{ hookSpecificOutput = @{ hookEventName = $EventName; additionalContext = $Context } } }
    Write-Output ($obj | ConvertTo-Json -Compress -Depth 5)
}

function Write-HookAllow {
    param([string]$EventName = 'PreToolUse')
    $obj = @{ hookSpecificOutput = @{ hookEventName = $EventName; permissionDecision = 'allow' } }
    Write-Output ($obj | ConvertTo-Json -Compress -Depth 5)
}

function Write-HookDeny {
    param([string]$EventName, [string]$Reason)
    $obj = @{ hookSpecificOutput = @{ hookEventName = $EventName; permissionDecision = 'deny'; permissionDecisionReason = $Reason } }
    Write-Output ($obj | ConvertTo-Json -Compress -Depth 5)
}

function Write-HookPermission {
    param([string]$Behavior, [string]$Message = '')
    if ($Behavior -eq 'deny' -and $Message) {
        $obj = @{ hookSpecificOutput = @{ hookEventName = 'PermissionRequest'; decision = @{ behavior = 'deny'; message = $Message } } }
    } else {
        $obj = @{ hookSpecificOutput = @{ hookEventName = 'PermissionRequest'; decision = @{ behavior = 'allow' } } }
    }
    Write-Output ($obj | ConvertTo-Json -Compress -Depth 5)
}

function Get-PhaseName {
    param([string]$Phase)
    switch ($Phase) {
        'P0' { '等待任务' } 'P1' { '需求+设计' } 'P2' { '编码' }
        'P3' { '测试' } 'P4' { '审查' } 'P5' { '交付' } default { '未知' }
    }
}

function Get-ModeLabel {
    param([hashtable]$State)
    if (-not $State) { return '?' }
    switch ($State.TaskMode) {
        'creative' { '创意' } 'dev' { '开发' } default { '自动' }
    }
}
'@

Write-Utf8File '.claude/hooks/run-hook.ps1' @'
param([Parameter(Mandatory)][string]$HookName)
if (-not $env:CLAUDE_PROJECT_DIR) {
    $env:CLAUDE_PROJECT_DIR = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
}
$psHook = Join-Path $PSScriptRoot "$HookName.ps1"
$shHook = Join-Path $PSScriptRoot "$HookName.sh"
if ($IsWindows -or $env:OS -match 'Windows') {
    if (Test-Path -LiteralPath $psHook) { . $psHook; exit 0 }
}
if (Test-Path -LiteralPath $shHook) { & bash $shHook; exit $LASTEXITCODE }
Write-Error "Hook not found: $HookName"; exit 1
'@

Write-Utf8File '.claude/hooks/check-phase-write.ps1' @'
. "$PSScriptRoot\lib\SdlcState.ps1"
try {
    $inputJson = Read-HookInput
    $filePath = Get-ToolInputField $inputJson 'file_path'
    if (-not $filePath) { Write-HookAllow; exit 0 }
    if (Test-DocExtension $filePath) { Write-HookAllow; exit 0 }
    if ($filePath -match '\.env(\.|$)') { Write-HookAllow; exit 0 }
    $state = Read-SdlcState
    if (-not $state) { Write-HookAllow; exit 0 }
    if (Test-IsCreativeMode $state) { Write-HookAllow; exit 0 }
    if ($state.TaskMode -eq 'auto' -and (Test-CreativeFile $filePath)) { Write-HookAllow; exit 0 }
    $phaseNum = $state.PhaseNum
    if ($phaseNum -ge 2) { Write-HookAllow; exit 0 }
    if ($phaseNum -eq 1) {
        $ext = [System.IO.Path]::GetExtension($filePath).TrimStart('.').ToLower()
        if ($ext -in @('html','css')) { Write-HookAllow; exit 0 }
    }
    Write-HookDeny -EventName 'PreToolUse' -Reason "dev模式 P$phaseNum 不允许改代码。用 /creative 切换创意模式"
} catch { Write-HookAllow; exit 0 }
'@

Write-Utf8File '.claude/hooks/check-phase-test.ps1' @'
. "$PSScriptRoot\lib\SdlcState.ps1"
try {
    $inputJson = Read-HookInput
    $command = Get-ToolInputField $inputJson 'command'
    if (-not $command) { Write-HookAllow; exit 0 }
    $state = Read-SdlcState
    if (-not $state) { Write-HookAllow; exit 0 }
    if (Test-IsCreativeRuntimeCommand $command $state) { Write-HookAllow; exit 0 }
    $phaseNum = $state.PhaseNum
    if ($phaseNum -ge 5) { Write-HookAllow; exit 0 }
    if (Test-IsGitWriteCommand $command) {
        Write-HookDeny -EventName 'PreToolUse' -Reason "P$phaseNum 不允许 git 提交（P5可用）"; exit 0
    }
    if ($phaseNum -ge 3) { Write-HookAllow; exit 0 }
    if (Test-IsTestCommand $command) {
        Write-HookDeny -EventName 'PreToolUse' -Reason "P$phaseNum 不允许测试（P3可用）"; exit 0
    }
    Write-HookAllow; exit 0
} catch { Write-HookAllow; exit 0 }
'@

Write-Utf8File '.claude/hooks/session-start.ps1' @'
. "$PSScriptRoot\lib\SdlcState.ps1"
$inputJson = Read-HookInput
$source = Get-JsonField $inputJson 'source'
if (-not $source) { $source = 'startup' }
$state = Read-SdlcState
if (-not $state) { exit 0 }
$mode = Get-ModeLabel $state
$persist = ''
if ($state.Roadmap) { $persist += '有长期规划，' }
if ($state.CompletedCount -gt 0) { $persist += "已完成$($state.CompletedCount)个任务，" }
$fc = $state.ModifiedFiles.Count
if ($state.TaskMode -eq 'creative') {
    $context = "创意模式 C1-C4。${persist}任务=$($state.Task)。Read CREATIVE.md 开始。MCP: Pictify/devsigner。"
} elseif ($state.Phase -eq 'P0' -or [string]::IsNullOrWhiteSpace($state.Phase)) {
    $context = "模式=$mode，P0 等待任务。创意词→creative，开发词→dev。/creative /dev 切换。"
} else {
    $context = "模式=$mode，阶段=$($state.Phase)，任务=$($state.Task)，已改${fc}个文件。${persist}Read project-state.md。"
}
if ($env:CLAUDE_ENV_FILE) {
    Add-Content $env:CLAUDE_ENV_FILE "SDLC_PHASE=$($state.Phase)"
    Add-Content $env:CLAUDE_ENV_FILE "SDLC_MODE=$($state.TaskMode)"
}
Write-HookContext -EventName 'SessionStart' -Context $context
'@

Write-Utf8File '.claude/hooks/user-prompt-submit.ps1' @'
. "$PSScriptRoot\lib\SdlcState.ps1"
$state = Read-SdlcState
if (-not $state) { exit 0 }
$mode = Get-ModeLabel $state
if ($state.TaskMode -eq 'creative') {
    $context = "[创意模式] C1-C4 直接交付。MCP生图+完整文件。L4推理+一次给全。"
} elseif ($state.Phase -ne 'P0') {
    $context = "[dev $($state.Phase)] 遵守 SDLC 阶段限制。"
} else {
    $context = "[模式=$mode] 自动识别创意/开发。复杂任务用 L4 推理链。"
}
Write-HookContext -EventName 'UserPromptSubmit' -Context $context
'@

Write-Utf8File '.claude/hooks/statusline.ps1' @'
. "$PSScriptRoot\lib\SdlcState.ps1"
$state = Read-SdlcState
if (-not $state) { Write-Output '[SDLC] 未初始化'; exit 0 }
$mode = Get-ModeLabel $state
if ($state.TaskMode -eq 'creative') {
    $task = if ($state.Task.Length -gt 24) { $state.Task.Substring(0,24) } else { $state.Task }
    Write-Output "[创意] $task"
} else {
    $name = Get-PhaseName $state.Phase
    $pn = [Math]::Min([Math]::Max($state.PhaseNum,0),5)
    $bar = (1..5 | ForEach-Object { if ($_ -le $pn) { [char]0x25CF } else { [char]0x25CB } }) -join ''
    Write-Output "[$mode $($state.Phase)] $name $bar"
}
'@

Write-Utf8File '.claude/hooks/stop-check.ps1' @'
. "$PSScriptRoot\lib\SdlcState.ps1"
$raw = [Console]::In.ReadToEnd()
if ($raw -match '"stop_hook_active"\s*:\s*true') { exit 0 }
$state = Read-SdlcState
if (-not $state) { exit 0 }
if ($state.TaskMode -eq 'creative') {
    $checks = '创意模式：C4交付清单(路径+用法)写了吗？关键视觉尝试 Pictify 了吗？'
} elseif ($state.PhaseNum -eq 0) { exit 0 }
else {
    $checks = switch ($state.PhaseNum) {
        1 { 'P1: 等 PRD 确认' }
        2 { 'P2: 完成→P3，无需/review' }
        3 { 'P3: 完成→P4 /review' }
        4 { 'P4: /review 通过后→P5' }
        5 { 'P5: 交付摘要' }
        default { '' }
    }
}
if ($checks) {
    Write-HookContext -EventName 'Stop' -Context "[自检] $checks" -StopReason
}
'@

Write-Utf8File '.claude/settings.json' @'
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "hooks": {
    "SessionStart": [{"matcher":"startup|resume|compact","hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" session-start","timeout":10}]}],
    "UserPromptSubmit": [{"hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" user-prompt-submit","timeout":5}]}],
    "PreToolUse": [
      {"matcher":"Write|Edit","hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" check-phase-write","timeout":5,"statusMessage":"检查写入..."}]},
      {"matcher":"Bash","hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" check-phase-test","timeout":5,"statusMessage":"检查命令..."}]}
    ],
    "PostToolUse": [{"matcher":"Write|Edit","hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -Command \"@{hookSpecificOutput=@{hookEventName='PostToolUse';additionalContext='已修改文件。更新 project-state.md 的 modified_files 和 last_updated。'}} | ConvertTo-Json -Compress | Write-Output\"","timeout":3,"async":true}]}],
    "Stop": [{"hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" stop-check","timeout":8}]}],
    "PreCompact": [{"hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" pre-compact","timeout":8}]}],
    "SubagentStart": [{"hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" subagent-start","timeout":8}]}],
    "SubagentStop": [{"hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" subagent-stop","timeout":8}]}],
    "TaskCompleted": [{"hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" task-completed","timeout":5}]}],
    "PostToolUseFailure": [{"hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" post-tool-failure","timeout":8}]}],
    "PermissionRequest": [{"hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" permission-request","timeout":8}]}],
    "SessionEnd": [{"hooks":[{"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" session-end","timeout":8}]}]
  },
  "permissions": {
    "deny": ["Read(./.env)","Read(./.env.*)","Edit(./.env)","Edit(./.env.*)","Write(./.env)","Write(./.env.*)"],
    "allow": [
      "Bash(git status)","Bash(git status *)","Bash(git diff *)","Bash(git log *)","Bash(git branch)","Bash(git branch --list *)","Bash(git stash *)",
      "Bash(python *)","Bash(py *)","Bash(python3 *)","Bash(node *)","Bash(npx *)","Bash(npm *)","Bash(ffmpeg *)","Bash(powershell *)",
      "Bash(npm run lint *)","Bash(npm run build *)","Bash(npx eslint *)","Bash(npx tsc *)","Bash(npm test *)","Bash(npx vitest *)","Bash(npx jest *)","Bash(pytest *)",
      "Read(*)","Glob(*)","Grep(*)"
    ],
    "ask": ["Bash(rm -rf *)","Bash(git push --force *)","Bash(git reset --hard *)","Bash(git branch -D *)"],
    "defaultMode": "default"
  },
  "statusLine": {"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" statusline","padding":1},
  "sandbox": {"enabled": true, "network": {"allowedDomains": ["github.com","*.npmjs.org","registry.npmmirror.com","pypi.org","fonts.googleapis.com","fonts.gstatic.com"]}},
  "env": {"SDLC_PROJECT":"true","SDLC_VERSION":"2.0.0","SDLC_CREATIVE":"true"},
  "fileSuggestion": {"type":"command","command":"powershell -NoProfile -ExecutionPolicy Bypass -File \".claude/hooks/run-hook.ps1\" file-suggestion"},
  "spinnerVerbs": {"mode":"append","verbs":["创作中","设计中","推理中","生图中","编码中","测试中","交付中"]},
  "language": "zh-CN"
}
'@

Write-Utf8File '.claude/settings.local.json' @'
{
  "permissions": {
    "defaultMode": "default",
    "allow": [
      "mcp__filesystem__get_file_info",
      "mcp__filesystem__read_media_file",
      "mcp__filesystem__list_allowed_directories",
      "mcp__gemini__gemini_multimodal_query",
      "mcp__user-pictify__*",
      "mcp__user-devsigner__*",
      "mcp__user-figma-developer-mcp__*",
      "mcp__user-mcp-video__*",
      "mcp__user-smart-ui__*",
      "Skill(update-config)"
    ]
  }
}
'@

Write-Utf8File '.claude/archive/.gitkeep' @'

'@

Write-Host "`n=== Verification ===" -ForegroundColor Cyan
$created = @(
    '.claude/CREATIVE.md','CLAUDE.md','.claude/project-state.md',
    '.claude/rules/11-creative-mode.md','.claude/rules/12-logic-reasoning.md',
    '.claude/rules/13-service-excellence.md','.claude/rules/14-mcp-creative-tools.md',
    '.claude/skills/creative/SKILL.md',
    '.claude/agents/creative-director.md','.claude/agents/logic-strategist.md',
    '.claude/agents/design-review.md','.claude/agents/storyboard-generator.md',
    '.claude/agents/script-doctor.md','.claude/agents/ppt-structure.md',
    '.claude/hooks/run-hook.ps1','.claude/hooks/check-phase-write.ps1',
    '.claude/hooks/check-phase-test.ps1','.claude/hooks/lib/SdlcState.ps1',
    '.claude/hooks/session-start.ps1','.claude/hooks/user-prompt-submit.ps1',
    '.claude/hooks/statusline.ps1','.claude/hooks/stop-check.ps1',
    '.claude/settings.json','.claude/settings.local.json'
)
foreach ($t in $created) {
    $p = Join-Path $Root ($t -replace '/','\')
    if (Test-Path $p) { Write-Host "  [OK] $t" -ForegroundColor Green }
    else { Write-Host "  [MISS] $t" -ForegroundColor Red }
}

Write-Host "`n=== Hook Tests ===" -ForegroundColor Cyan
Push-Location $Root
$env:CLAUDE_PROJECT_DIR = $Root

Write-Host "--- SessionStart ---"
'{"source":"startup"}' | powershell -NoProfile -ExecutionPolicy Bypass -File ".claude\hooks\run-hook.ps1" session-start

Write-Host "--- StatusLine ---"
'{}' | powershell -NoProfile -ExecutionPolicy Bypass -File ".claude\hooks\run-hook.ps1" statusline

Write-Host "--- check-phase-write (auto + designs/*.html) ---"
'{"tool_input":{"file_path":"designs/test/poster.html"}}' | powershell -NoProfile -ExecutionPolicy Bypass -File ".claude\hooks\run-hook.ps1" check-phase-write

Write-Host "--- check-phase-write (dev block src/*.py) ---"
'{"tool_input":{"file_path":"src/main.py"}}' | powershell -NoProfile -ExecutionPolicy Bypass -File ".claude\hooks\run-hook.ps1" check-phase-write

Write-Host "--- check-phase-test (python auto) ---"
'{"tool_input":{"command":"python scripts/test.py"}}' | powershell -NoProfile -ExecutionPolicy Bypass -File ".claude\hooks\run-hook.ps1" check-phase-test

Pop-Location
Write-Host "`n=== Done! Restart claude session ===" -ForegroundColor Green
