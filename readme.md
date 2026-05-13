# 🤖 WorkMate - AI 智能周报生成器

> 把你的零散工作日志一键变成专业周报

## 📌 项目简介

WorkMate 是一个基于大模型（DeepSeek / OpenAI）构建的轻量级智能 Agent，只需输入你的工作日志或关键词（如“修复了登录Bug、参加了评审会”），即可自动生成格式工整、语言专业的周报。

## 🎯 核心功能

- ✅ **自动分类与整理**：将散碎的工作内容归类为开发、会议、文档等模块
- ✅ **结构化输出**：自动生成包含“本周工作完成”、“遇到问题与解决”、“下周工作计划”三个板块的 Markdown 格式周报
- ✅ **对话式交互**：简单直观的 Streamlit Web 界面，无需复杂配置
- ✅ **快速响应**：平均生成时间 < 3 秒，成本极低（每次调用约 ¥0.01）

## 🛠️ 技术栈

| 技术 | 说明 |
|------|------|
| Python 3.8+ | 核心开发语言 |
| Streamlit | 前端界面框架 |
| OpenAI / DeepSeek API | 大模型推理引擎 |
| Prompt Engineering | 结构化输出控制 |

## 🚀 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/你的用户名/ai-weekly-report.git
cd ai-weekly-report