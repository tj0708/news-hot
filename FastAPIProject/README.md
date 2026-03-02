# 新闻应用 API

基于 FastAPI 构建的新闻应用后端服务，提供用户认证、新闻浏览、收藏和历史记录等功能。

## 功能特性

- 🔐 用户注册与登录（JWT 认证）
- 📰 新闻分类与列表浏览
- 📖 新闻详情查看（含浏览量统计）
- ⭐ 新闻收藏管理
- 📜 浏览历史记录
- 🔒 基于 Token 的身份验证
- 🌐 CORS 跨域支持
- 🗄️ 异步数据库操作（MySQL + SQLAlchemy）

## 技术栈

- **框架**: FastAPI
- **数据库**: MySQL
- **ORM**: SQLAlchemy (异步)
- **数据库驱动**: aiomysql
- **认证**: JWT Token
- **密码加密**: bcrypt/passlib

## 项目结构

```
FastAPIProject/
├── config/              # 配置文件
│   └── db_config.py    # 数据库配置
├── crud/               # 数据库操作层
│   ├── user.py        # 用户相关操作
│   ├── news.py        # 新闻相关操作
│   ├── favorite.py    # 收藏相关操作
│   └── history.py     # 历史记录操作
├── models/             # 数据库模型
│   ├── user.py
│   ├── news.py
│   ├── favorite.py
│   └── history.py
├── routers/            # 路由层
│   ├── user.py        # 用户路由
│   ├── news.py        # 新闻路由
│   ├── favorite.py    # 收藏路由
│   └── history.py     # 历史路由
├── schemas/            # Pydantic 模型
│   ├── user.py
│   ├── favorite.py
│   └── history.py
├── utils/              # 工具函数
│   ├── auth.py        # 认证相关
│   ├── security.py    # 安全相关
│   ├── responses.py   # 响应格式化
│   ├── exceptions.py  # 自定义异常
│   └── exceptions_handlers.py  # 异常处理器
└── main.py             # 应用入口
```

## 安装与运行

### 环境要求

- Python 3.8+
- MySQL 5.7+

### 安装步骤

1. 克隆项目
```bash
git clone <repository-url>
cd FastAPIProject
```

2. 创建虚拟环境
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

3. 安装依赖
```bash
pip install fastapi uvicorn sqlalchemy aiomysql python-jose passlib python-multipart
```

4. 配置数据库

修改 `config/db_config.py` 中的数据库连接信息：
```python
ASYNC_DATABASE_URL = "mysql+aiomysql://用户名:密码@localhost:3306/数据库名?charset=utf8mb4"
```

5. 创建数据库
```sql
CREATE DATABASE news_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

6. 运行应用
```bash
uvicorn main:app --reload
```

应用将在 `http://localhost:8000` 启动

## API 文档

启动应用后，访问以下地址查看自动生成的 API 文档：

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API 端点

### 用户模块 (`/api/user`)

| 方法 | 端点        | 描述         | 认证 |
| ---- | ----------- | ------------ | ---- |
| POST | `/register` | 用户注册     | ❌    |
| POST | `/login`    | 用户登录     | ❌    |
| GET  | `/info`     | 获取用户信息 | ✅    |
| PUT  | `/update`   | 更新用户信息 | ✅    |
| PUT  | `/password` | 修改密码     | ✅    |

### 新闻模块 (`/api/news`)

| 方法 | 端点          | 描述         | 认证 |
| ---- | ------------- | ------------ | ---- |
| GET  | `/categories` | 获取新闻分类 | ❌    |
| GET  | `/list`       | 获取新闻列表 | ❌    |
| GET  | `/detail`     | 获取新闻详情 | ❌    |

### 收藏模块 (`/api/favorite`)

| 方法   | 端点      | 描述         | 认证 |
| ------ | --------- | ------------ | ---- |
| GET    | `/check`  | 检查是否收藏 | ✅    |
| POST   | `/add`    | 添加收藏     | ✅    |
| DELETE | `/remove` | 取消收藏     | ✅    |
| GET    | `/list`   | 获取收藏列表 | ✅    |
| DELETE | `/clear`  | 清空收藏     | ✅    |

### 历史记录模块 (`/api/history`)

| 方法 | 端点    | 描述         | 认证 |
| ---- | ------- | ------------ | ---- |
| POST | `/add`  | 添加浏览记录 | ✅    |
| GET  | `/list` | 获取浏览历史 | ✅    |

## 认证说明

需要认证的接口需要在请求头中携带 Token：

```
Authorization: Bearer <your-token>
```

注册或登录成功后会返回 Token，请妥善保存。

## 响应格式

成功响应：
```json
{
  "code": 200,
  "message": "success",
  "data": { ... }
}
```

错误响应：
```json
{
  "detail": "错误信息"
}
```

## 开发说明

### 数据库连接池配置

- 连接池大小: 10
- 最大溢出连接: 20

### 异常处理

项目使用全局异常处理器，统一处理各类异常并返回友好的错误信息。

### CORS 配置

默认允许所有来源的跨域请求，生产环境建议修改 `main.py` 中的 CORS 配置。

## 测试

项目包含 `test_main.http` 文件，可使用 HTTP 客户端（如 VS Code 的 REST Client 插件）进行接口测试。

## 许可证

[MIT License](LICENSE)

## 贡献

欢迎提交 Issue 和 Pull Request！

## 联系方式

如有问题，请通过 2262998020@qq.com 联系。
