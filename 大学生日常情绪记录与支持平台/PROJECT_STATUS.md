# 大学生日常情绪记录与支持平台

## 项目概述

本项目是一个面向大学生的AI驱动情绪支持平台，旨在帮助学生记录情绪状态、识别压力来源、获得个性化支持建议。

## 核心技术

- **多Agent协作**: 7个专业Agent协同工作
- **长期记忆**: 分层记忆系统追踪用户情绪变化
- **智能分析**: 基于LLM的情绪和压力分析
- **个性化建议**: 根据用户特点生成定制化支持策略

## 当前进度

✅ 第一阶段完成：基础架构搭建
- 项目目录结构
- 后端框架配置（FastAPI + LangChain）
- 数据库模型设计
- Agent基类实现
- 前端React项目初始化

## 下一步计划

1. 完善API路由和服务层
2. 实现完整的Agent协作流程
3. 开发数据可视化组件
4. 添加用户认证系统
5. 集成向量数据库

## 技术栈

- Python 3.11+
- React 18 + TypeScript
- PostgreSQL + Redis
- LangChain/LangGraph
- Docker

## 快速开始

```bash
# 后端
cd backend
pip install -r requirements.txt
uvicorn main:app --reload

# 前端
cd frontend
npm install
npm run dev
```

## 文档

详细的项目文档和实施计划请查看 `.trae/documents/项目实施计划.md`

## 注意事项

⚠️ 本项目需要 OpenAI API Key 或其他 LLM 提供商的支持
⚠️ 请勿将真实的 API Key 提交到代码仓库
