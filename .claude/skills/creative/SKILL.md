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