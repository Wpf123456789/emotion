# 大学生日常情绪记录与支持平台 - 环境配置说明

## ⚙️ 配置步骤

### 1. 复制环境配置模板
```bash
cp .env.example .env
```

### 2. 配置必要的环境变量

#### 2.1 OpenAI API Key（必需）
```env
OPENAI_API_KEY=sk-your-api-key-here
```

获取方式：
1. 访问 [OpenAI Platform](https://platform.openai.com/)
2. 注册/登录账号
3. 在 API Keys 页面创建新的 API Key
4. 建议设置用量限制以控制成本

#### 2.2 数据库配置（开发环境可选）
```env
# PostgreSQL配置
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/emotion_platform

# 生产环境建议使用独立数据库服务
DATABASE_URL=postgresql+asyncpg://username:password@db-host:5432/emotion_platform
```

#### 2.3 Redis配置（开发环境可选）
```env
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0

# 生产环境
REDIS_HOST=redis-host
REDIS_PORT=6379
REDIS_PASSWORD=your-redis-password
```

## 🐳 Docker Compose 环境变量

在使用 Docker Compose 时，可以在 `.env` 文件中配置：

```env
# OpenAI
OPENAI_API_KEY=sk-your-api-key-here

# PostgreSQL
POSTGRES_USER=user
POSTGRES_PASSWORD=password
POSTGRES_DB=emotion_platform

# Redis（可选）
REDIS_PASSWORD=
```

然后在 `docker-compose.yml` 中引用：
```yaml
environment:
  - DATABASE_URL=postgresql+asyncpg://${POSTGRES_USER}:${POSTGRES_PASSWORD}@postgres:5432/${POSTGRES_DB}
  - REDIS_HOST=redis
  - OPENAI_API_KEY=${OPENAI_API_KEY}
```

## 🔐 安全建议

1. **不要提交真实密钥**
   - 将 `.env` 添加到 `.gitignore`
   - 使用环境变量或密钥管理服务

2. **生产环境**
   - 使用强密码
   - 启用 SSL/TLS 加密
   - 定期轮换密钥

3. **成本控制**
   - 设置 OpenAI API 用量限制
   - 监控 Token 使用量
   - 实现缓存策略减少 API 调用

## 🧪 测试配置

创建 `.env.test` 用于测试环境：
```env
OPENAI_API_KEY=sk-test-key
DATABASE_URL=postgresql+asyncpg://test:test@localhost:5432/test_db
REDIS_HOST=localhost
REDIS_PORT=6379
```

## 📝 常用命令

### 查看当前配置
```bash
# Linux/Mac
source .env && echo $OPENAI_API_KEY

# Windows
Get-Content .env | Select-String "OPENAI_API_KEY"
```

### 验证配置
```bash
cd backend
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('API Key:', '✓' if os.getenv('OPENAI_API_KEY') else '✗')"
```

## ❓ 常见问题

### Q: 没有 OpenAI API Key 怎么办？
A: 
- 方案1: 申请 OpenAI API Key（需要国际信用卡）
- 方案2: 使用其他 LLM 提供商（Claude, 本地模型等）
- 方案3: 先开发 UI 和逻辑，API 部分使用 mock 数据

### Q: 数据库连接失败？
A:
1. 检查 PostgreSQL 服务是否运行
2. 验证用户名密码是否正确
3. 确认数据库是否已创建
4. 检查防火墙设置

### Q: Redis 连接失败？
A:
1. 检查 Redis 服务是否运行
2. 验证端口是否正确
3. 确认网络连接
4. 开发环境可以暂时跳过 Redis（功能会受限）

## 📚 更多信息

- [FastAPI 环境变量](https://fastapi.tiangolo.com/advanced/settings/)
- [LangChain API Keys](https://python.langchain.com/docs/get_started/introduction.html)
- [PostgreSQL 配置](https://www.postgresql.org/docs/current/config-setting.html)

## ⚠️ 重要提醒

1. **成本监控**: 日均 6000万 Token 消耗需要密切关注
2. **隐私合规**: 用户情绪数据需遵守相关法律法规
3. **专业边界**: 系统不能替代专业心理咨询

---

最后更新: 2026-05-02
