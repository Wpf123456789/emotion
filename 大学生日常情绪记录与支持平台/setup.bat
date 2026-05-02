@echo off
REM 大学生日常情绪记录与支持平台 - 快速启动脚本 (Windows)

echo ================================================
echo 大学生日常情绪记录与支持平台 - 快速启动脚本
echo ================================================
echo.

REM 检查Python版本
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] Python 未安装
    exit /b 1
)
echo [成功] Python 版本检查通过
python --version

REM 检查Node.js版本
node --version >nul 2>&1
if errorlevel 1 (
    echo [错误] Node.js 未安装
    exit /b 1
)
echo [成功] Node.js 版本检查通过
node --version

echo.
echo [步骤1] 设置后端环境...
cd backend

REM 创建虚拟环境
python -m venv venv

REM 激活虚拟环境并安装依赖
call venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt

echo [成功] 后端依赖安装完成

cd ..

echo.
echo [步骤2] 安装前端依赖...
cd frontend
npm install

echo [成功] 前端依赖安装完成

cd ..

echo.
echo [步骤3] 检查配置文件...
if not exist .env (
    echo [警告] .env 文件不存在
    echo 请复制 .env.example 为 .env 并填入你的 OpenAI API Key
) else (
    echo [成功] 配置文件检查通过
)

echo.
echo ================================================
echo 安装完成！
echo.
echo 启动方式：
echo.
echo 后端服务:
echo   cd backend
echo   call venv\Scripts\activate
echo   uvicorn main:app --reload
echo.
echo 前端服务:
echo   cd frontend
echo   npm run dev
echo.
echo 或使用 Docker Compose:
echo   docker-compose up -d
echo.
echo ================================================

pause
