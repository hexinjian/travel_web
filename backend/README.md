# 旅游推荐系统后端 API 文档

## 项目结构

```
backend/
├── app.py              # Flask 应用主文件
├── config.py           # 配置文件
├── models.py           # 数据库模型定义
├── requirements.txt    # Python 依赖包列表
├── uploads/            # 上传文件存储目录（自动创建）
└── routes/
    ├── users.py        # 用户接口
    ├── places.py       # 场所接口
    └── diaries.py      # 日记接口
```

## 环境准备

### 1. 安装 Python 依赖

在 backend 目录下运行：
```bash
pip install -r requirements.txt
```

### 2. 创建数据库

在 MySQL 中创建数据库：
```sql
CREATE DATABASE travel_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3. 配置数据库连接

编辑 `config.py` 文件，修改数据库连接信息：

```python
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://用户名:密码@localhost:3306/数据库名'
```

例如：
```python
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:123456@localhost:3306/travel_db'
```

### 4. 运行应用

在 backend 目录下运行：
```bash
python app.py
```

应用将在 `http://localhost:5001` 启动

## API 接口说明

### 用户接口 (Users)

#### 1. 获取所有用户
- **URL**: `/api/users`
- **方法**: GET
- **描述**: 获取所有用户列表

**响应示例**:
```json
[
  {
    "id": 1,
    "username": "zhangsan",
    "email": "zhangsan@example.com",
    "avatar": "avatar.jpg",
    "nickname": "张三",
    "gender": "male",
    "birthday": "1990-01-01",
    "phone": "13800138000",
    "created_at": "2024-01-01 10:00:00"
  }
]
```

#### 2. 获取单个用户
- **URL**: `/api/users/<user_id>`
- **方法**: GET
- **描述**: 根据 ID 获取用户详情

**响应示例**:
```json
{
  "id": 1,
  "username": "zhangsan",
  "email": "zhangsan@example.com",
  "avatar": "avatar.jpg",
  "nickname": "张三",
  "gender": "male",
  "birthday": "1990-01-01",
  "phone": "13800138000",
  "created_at": "2024-01-01 10:00:00"
}
```

#### 3. 创建用户
- **URL**: `/api/users`
- **方法**: POST
- **描述**: 注册新用户

**请求体 (JSON)**:
```json
{
  "username": "zhangsan",
  "email": "zhangsan@example.com",
  "password_hash": "123456",
  "nickname": "张三",
  "gender": "male",
  "birthday": "1990-01-01",
  "phone": "13800138000",
  "avatar": "avatar.jpg"
}
```

**必填字段**: `username`, `email`, `password_hash`

**响应示例**:
```json
{
  "id": 1,
  "username": "zhangsan",
  "email": "zhangsan@example.com",
  "avatar": "avatar.jpg",
  "nickname": "张三",
  "gender": "male",
  "birthday": "1990-01-01",
  "phone": "13800138000",
  "created_at": "2024-01-01 10:00:00"
}
```

#### 4. 更新用户
- **URL**: `/api/users/<user_id>`
- **方法**: PUT
- **描述**: 更新用户信息

**请求体 (JSON)**: 
```json
{
  "nickname": "李四",
  "phone": "13900139000",
  "avatar": "new_avatar.jpg"
}
```

**响应示例**: 返回更新后的用户信息

#### 5. 删除用户
- **URL**: `/api/users/<user_id>`
- **方法**: DELETE
- **描述**: 删除用户

**响应示例**:
```json
{
  "message": "用户删除成功"
}
```

---

### 场所接口 (Places)

#### 1. 获取所有场所
- **URL**: `/api/places`
- **方法**: GET
- **描述**: 获取所有场所/景点列表

**响应示例**:
```json
[
  {
    "id": 1,
    "name": "故宫博物院",
    "description": "中国最大的古代宫殿建筑群",
    "address": "北京市东城区景山前街4号",
    "phone": "010-85007421",
    "website": "http://www.dpm.org.cn",
    "opening_hours": "08:30-17:00",
    "price": "旺季60元/淡季40元",
    "rating": 4.8,
    "image": "forbidden_city.jpg",
    "latitude": 39.916,
    "longitude": 116.397,
    "category": "景点",
    "created_at": "2024-01-01 10:00:00"
  }
]
```

#### 2. 获取单个场所
- **URL**: `/api/places/<place_id>`
- **方法**: GET
- **描述**: 根据 ID 获取场所详情

#### 3. 创建场所
- **URL**: `/api/places`
- **方法**: POST
- **描述**: 添加新场所

**请求体 (JSON)**:
```json
{
  "name": "故宫博物院",
  "description": "中国最大的古代宫殿建筑群",
  "address": "北京市东城区景山前街4号",
  "phone": "010-85007421",
  "website": "http://www.dpm.org.cn",
  "opening_hours": "08:30-17:00",
  "price": "旺季60元/淡季40元",
  "rating": 4.8,
  "image": "forbidden_city.jpg",
  "latitude": 39.916,
  "longitude": 116.397,
  "category": "景点"
}
```

**必填字段**: `name`

#### 4. 更新场所
- **URL**: `/api/places/<place_id>`
- **方法**: PUT
- **描述**: 更新场所信息

#### 5. 删除场所
- **URL**: `/api/places/<place_id>`
- **方法**: DELETE
- **描述**: 删除场所

---

### 日记接口 (Diaries)

#### 1. 获取所有日记
- **URL**: `/api/diaries`
- **方法**: GET
- **描述**: 获取所有旅行日记列表

**响应示例**:
```json
[
  {
    "id": 1,
    "title": "故宫一日游",
    "content": "今天天气很好，参观了故宫...",
    "user_id": 1,
    "place_id": 1,
    "images": "img1.jpg,img2.jpg",
    "video": "video1.mp4",
    "publish_status": "published",
    "created_at": "2024-01-01 10:00:00",
    "author": {
      "id": 1,
      "username": "zhangsan",
      "email": "zhangsan@example.com"
    }
  }
]
```

#### 2. 获取单个日记
- **URL**: `/api/diaries/<diary_id>`
- **方法**: GET
- **描述**: 根据 ID 获取日记详情

#### 3. 创建日记
- **URL**: `/api/diaries`
- **方法**: POST
- **描述**: 发布新日记

**请求体 (JSON)**:
```json
{
  "title": "故宫一日游",
  "content": "今天天气很好，参观了故宫...",
  "user_id": 1,
  "place_id": 1,
  "images": "img1.jpg,img2.jpg",
  "video": "video1.mp4",
  "publish_status": "published"
}
```

**必填字段**: `title`, `content`, `user_id`

#### 4. 更新日记
- **URL**: `/api/diaries/<diary_id>`
- **方法**: PUT
- **描述**: 更新日记内容

#### 5. 删除日记
- **URL**: `/api/diaries/<diary_id>`
- **方法**: DELETE
- **描述**: 删除日记

---

## 数据库表结构说明

### users 表（用户表）

| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | Integer | 主键，自增 |
| username | String(50) | 用户名，唯一 |
| email | String(100) | 邮箱，唯一 |
| password_hash | String(200) | 密码哈希值 |
| avatar | String(200) | 头像地址 |
| nickname | String(50) | 昵称 |
| gender | String(10) | 性别 |
| birthday | Date | 生日 |
| phone | String(20) | 手机号 |
| created_at | DateTime | 创建时间 |
| updated_at | DateTime | 更新时间 |

### places 表（场所表）

| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | Integer | 主键，自增 |
| name | String(100) | 场所名称 |
| description | Text | 描述 |
| address | String(200) | 地址 |
| phone | String(20) | 电话 |
| website | String(200) | 网站 |
| opening_hours | String(100) | 开放时间 |
| price | String(50) | 价格 |
| rating | Float | 评分 |
| image | String(200) | 图片地址 |
| latitude | Float | 纬度 |
| longitude | Float | 经度 |
| category | String(50) | 分类 |
| created_at | DateTime | 创建时间 |
| updated_at | DateTime | 更新时间 |

### diaries 表（日记表）

| 字段名 | 类型 | 说明 |
|--------|------|------|
| id | Integer | 主键，自增 |
| title | String(100) | 标题 |
| content | Text | 内容 |
| user_id | Integer | 外键，关联 users.id |
| place_id | Integer | 外键，关联 places.id |
| images | String(500) | 图片地址（多个用逗号分隔） |
| video | String(200) | 视频地址 |
| publish_status | String(20) | 发布状态（draft/published） |
| created_at | DateTime | 创建时间 |
| updated_at | DateTime | 更新时间 |

## 开发说明

### 1. 代码规范
- 使用 Python 3.8+ 版本
- 遵循 PEP 8 代码风格
- 所有接口返回 JSON 格式

### 2. 错误处理
- 400: 请求参数错误
- 404: 资源不存在
- 500: 服务器内部错误

### 3. 数据库迁移
如需修改表结构，可以使用 Flask-Migrate：
```bash
pip install flask-migrate
```

### 4. 文件上传
上传的文件会保存在 `backend/uploads/` 目录下

## 常见问题

### Q: 如何修改端口号？
A: 在 `app.py` 中修改 `app.run(debug=True, port=5000)`

### Q: 如何配置生产环境？
A: 将 `debug=True` 改为 `debug=False`，并使用 WSGI 服务器（如 Gunicorn）

### Q: 如何测试接口？
A: 可以使用 Postman 或 curl 工具测试 API

### Q: 数据库连接失败怎么办？
A: 检查 MySQL 服务是否启动，用户名密码是否正确，数据库是否已创建
