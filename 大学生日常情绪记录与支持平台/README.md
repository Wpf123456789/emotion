# 大学生日常情绪记录与支持平台

一个基于多Agent协作的智能情绪支持平台，帮助大学生记录情绪、识别压力、获得个性化支持建议。

## 项目简介

本项目旨在为大学生提供一个日常情绪陪伴和早期觉察的支持工具。通过长期记录和分析用户的情绪变化，系统能够帮助用户：

- 记录每日情绪状态
- 识别压力来源和触发因素
- 分析情绪变化趋势
- 生成个性化的支持建议
- 进行阶段性复盘和总结

## 技术架构

### 后端技术栈
- **框架**: FastAPI + LangChain/LangGraph
- **数据库**: PostgreSQL + Redis + Chroma
- **AI模型**: OpenAI GPT-4 / Claude

### 前端技术栈
- **框架**: React 18 + TypeScript
- **状态管理**: Zustand
- **路由**: React Router v6
- **图表**: Recharts
- **构建工具**: Vite

### 部署
- **容器化**: Docker + Docker Compose
- **服务器**: 可扩展的云服务器部署

## Agent 架构

本系统包含7个核心Agent：

1. **主控Agent (MainControllerAgent)**: 协调各子Agent工作流程
2. **情绪识别Agent (EmotionRecognizerAgent)**: 分析用户情绪类型和强度
3. **文本分析Agent (TextAnalyzerAgent)**: 理解用户表达内容和语义
4. **压力来源归类Agent (StressClassifierAgent)**: 识别压力类型
5. **支持建议Agent (SuggestionGeneratorAgent)**: 生成个性化建议
6. **复盘Agent (ReviewAgent)**: 进行阶段性总结
7. **提醒Agent (ReminderAgent)**: 定时关怀提醒

## 快速开始

### 环境要求
- Python 3.11+
- Node.js 18+
- Docker & Docker Compose
- OpenAI API Key

### 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd emotion-support-platform
```

2. **配置环境变量**
```bash
cp .env.example .env
# 编辑 .env 文件，填入你的 API Key
```

3. **启动后端服务**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

4. **启动前端服务**
```bash
cd frontend
npm install
npm run dev
```

5. **使用 Docker Compose（推荐）**
```bash
docker-compose up -d
```

## 项目结构

```
emotion-support-platform/
├── backend/
│   ├── agents/              # Agent 实现
│   ├── core/                # 核心模块（记忆、上下文、提示词）
│   ├── models/              # 数据模型
│   ├── api/                 # API 路由
│   ├── services/            # 业务服务
│   ├── database/            # 数据库配置
│   └── main.py              # 应用入口
├── frontend/
│   ├── src/
│   │   ├── components/      # UI 组件
│   │   ├── pages/           # 页面
│   │   ├── services/        # API 调用
│   │   ├── stores/          # 状态管理
│   │   └── styles/          # 样式
│   └── package.json
├── docker-compose.yml
└── README.md
```

## 核心功能

### 情绪记录
- 快速记录当日情绪
- 详细记录模式和场景
- 关联事件标记

### 智能分析
- 实时情绪识别
- 压力来源分类
- 趋势可视化

### 个性化建议
- 即时情绪调节技巧
- 压力应对策略
- 可执行的小目标

### 定期复盘
- 周/月总结报告
- 进步追踪
- 持续改进建议

## 数据安全

- 所有数据采用加密存储
- 支持本地隐私模式
- 用户数据完全自主控制

## 注意事项

⚠️ **重要提示**: 本平台不能替代专业的心理咨询或治疗。如果你正在经历严重的情绪困扰，请及时寻求专业的心理健康帮助。

## 许可证

MIT License

## 联系方式

如有问题或建议，请通过 Issues 反馈。
