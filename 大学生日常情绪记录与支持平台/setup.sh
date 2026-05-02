#!/bin/bash

echo "🚀 大学生日常情绪记录与支持平台 - 快速启动脚本"
echo "================================================"

# 检查Python版本
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 未安装"
    exit 1
fi

echo "✅ Python 版本检查通过"
python3 --version

# 检查Node.js版本
if ! command -v node &> /dev/null; then
    echo "❌ Node.js 未安装"
    exit 1
fi

echo "✅ Node.js 版本检查通过"
node --version

# 创建虚拟环境
echo ""
echo "📦 设置后端环境..."
cd backend
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate  # Linux/Mac
# Windows: venv\Scripts\activate

# 安装依赖
pip install --upgrade pip
pip install -r requirements.txt

echo "✅ 后端依赖安装完成"

# 返回根目录
cd ..

# 安装前端依赖
echo ""
echo "📦 安装前端依赖..."
cd frontend
npm install

echo "✅ 前端依赖安装完成"

# 返回根目录
cd ..

# 检查.env文件
if [ ! -f .env ]; then
    echo ""
    echo "⚠️  警告: .env 文件不存在"
    echo "请复制 .env.example 为 .env 并填入你的 OpenAI API Key"
fi

echo ""
echo "================================================"
echo "✅ 安装完成！"
echo ""
echo "启动方式："
echo ""
echo "后端服务:"
echo "  cd backend"
echo "  source venv/bin/activate  # 或 venv\\Scripts\\activate (Windows)"
echo "  uvicorn main:app --reload"
echo ""
echo "前端服务:"
echo "  cd frontend"
echo "  npm run dev"
echo ""
echo "或使用 Docker Compose:"
echo "  docker-compose up -d"
echo ""
echo "================================================"
