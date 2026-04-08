# 后端API文档

## 基础信息
- **服务器地址**: http://localhost:5001
- **数据格式**: JSON
- **字符编码**: UTF-8

---

## 用户接口 (Users)

### 1. 获取所有用户
- **URL**: `/api/users`
- **方法**: GET
- **响应**:
```json
[
  {
    "id": 1,
    "username": "user1",
    "email": "user@example.com",
    "avatar": "avatar_url",
    "nickname": "昵称",
    "gender": "male",
    "birthday": "2000-01-01",
    "phone": "13800138000",
    "created_at": "2024-01-01 12:00:00"
  }
]
```

### 2. 获取单个用户
- **URL**: `/api/users/{user_id}`
- **方法**: GET
- **响应**: 单个用户对象

### 3. 创建用户
- **URL**: `/api/users`
- **方法**: POST
- **请求体**:
```json
{
  "username": "user1",
  "email": "user@example.com",
  "password_hash": "password123",
  "nickname": "昵称",
  "gender": "male",
  "birthday": "2000-01-01",
  "phone": "13800138000",
  "avatar": "avatar_url"
}
```
- **必填字段**: username, email, password_hash

### 4. 更新用户
- **URL**: `/api/users/{user_id}`
- **方法**: PUT
- **请求体**: 同创建用户(所有字段均可选)

### 5. 删除用户
- **URL**: `/api/users/{user_id}`
- **方法**: DELETE
- **响应**: `{"message": "用户删除成功"}`

### 6. 用户注册
- **URL**: `/api/users/register`
- **方法**: POST
- **请求体**:
```json
{
  "username": "user1",
  "email": "user@example.com",
  "password": "password123",
  "nickname": "昵称",
  "gender": "male",
  "birthday": "2000-01-01",
  "phone": "13800138000",
  "avatar": "avatar_url",
  "location": "位置",
  "bio": "个人简介"
}
```
- **必填字段**: username, email, password
- **响应**:
```json
{
  "code": 200,
  "message": "注册成功",
  "data": {
    "token": "jwt_token_string",
    "user": {
      "id": 1,
      "username": "user1",
      "email": "user@example.com",
      "nickname": "昵称",
      "avatar": "avatar_url",
      "phone": "13800138000",
      "location": "位置",
      "bio": "个人简介"
    }
  }
}
```

### 7. 用户登录
- **URL**: `/api/users/login`
- **方法**: POST
- **请求体**:
```json
{
  "username": "user1",
  "password": "password123"
}
```
- **必填字段**: username, password
- **响应**:
```json
{
  "code": 200,
  "message": "登录成功",
  "data": {
    "token": "jwt_token_string",
    "user": {
      "id": 1,
      "username": "user1",
      "email": "user@example.com",
      "nickname": "昵称",
      "avatar": "avatar_url",
      "phone": "13800138000",
      "location": "位置",
      "bio": "个人简介"
    }
  }
}
```

### 8. 获取用户资料
- **URL**: `/api/users/profile`
- **方法**: GET
- **请求头**: `Authorization: Bearer <token>`
- **响应**:
```json
{
  "code": 200,
  "message": "获取成功",
  "data": {
    "id": 1,
    "username": "user1",
    "email": "user@example.com",
    "avatar": "avatar_url",
    "nickname": "昵称",
    "gender": "male",
    "birthday": "2000-01-01",
    "phone": "13800138000",
    "location": "位置",
    "bio": "个人简介",
    "created_at": "2024-01-01 12:00:00"
  }
}
```

### 9. 获取用户旅行
- **URL**: `/api/users/trips`
- **方法**: GET
- **请求头**: `Authorization: Bearer <token>`
- **响应**:
```json
{
  "code": 200,
  "message": "获取成功",
  "data": [
    {
      "id": 1,
      "destination": "故宫博物院",
      "date": "2024-01-01",
      "days": 1,
      "budget": "未知",
      "companions": 1
    }
  ]
}
```

### 10. 获取用户日记
- **URL**: `/api/users/diaries`
- **方法**: GET
- **请求头**: `Authorization: Bearer <token>`
- **响应**:
```json
{
  "code": 200,
  "message": "获取成功",
  "data": [
    {
      "id": 1,
      "title": "日记标题",
      "content": "日记内容",
      "user_id": 1,
      "place_id": 1,
      "images": "image1.jpg,image2.jpg",
      "video": "video.mp4",
      "publish_status": "published",
      "created_at": "2024-01-01 12:00:00",
      "author": {
        "id": 1,
        "username": "user1",
        "email": "user@example.com"
      }
    }
  ]
}
```

### 11. 获取用户收藏
- **URL**: `/api/users/favorites`
- **方法**: GET
- **请求头**: `Authorization: Bearer <token>`
- **响应**:
```json
{
  "code": 200,
  "message": "获取成功",
  "data": [
    {
      "id": 1,
      "title": "日记标题",
      "image": "place_image.jpg",
      "category": "景点",
      "date": "2024-01-01"
    }
  ]
}
```

---

## 场所接口 (Places)

### 1. 获取所有场所
- **URL**: `/api/places`
- **方法**: GET
- **响应**: 场所数组

### 2. 获取单个场所
- **URL**: `/api/places/{place_id}`
- **方法**: GET
- **响应**: 单个场所对象

### 3. 创建场所
- **URL**: `/api/places`
- **方法**: POST
- **请求体**:
```json
{
  "name": "场所名称",
  "description": "描述",
  "address": "地址",
  "phone": "电话",
  "website": "网站",
  "opening_hours": "营业时间",
  "price": "价格",
  "rating": 4.5,
  "image": "图片URL",
  "latitude": 39.9,
  "longitude": 116.4,
  "category": "分类"
}
```
- **必填字段**: name

### 4. 更新场所
- **URL**: `/api/places/{place_id}`
- **方法**: PUT
- **请求体**: 同创建场所(所有字段均可选)

### 5. 删除场所
- **URL**: `/api/places/{place_id}`
- **方法**: DELETE
- **响应**: `{"message": "场所删除成功"}`

---

## 日记接口 (Diaries)

### 1. 获取所有日记
- **URL**: `/api/diaries`
- **方法**: GET
- **响应**: 日记数组(包含作者信息)

### 2. 获取单个日记
- **URL**: `/api/diaries/{diary_id}`
- **方法**: GET
- **响应**: 单个日记对象

### 3. 创建日记
- **URL**: `/api/diaries`
- **方法**: POST
- **请求体**:
```json
{
  "title": "日记标题",
  "content": "日记内容",
  "user_id": 1,
  "place_id": 1,
  "images": "image1.jpg,image2.jpg",
  "video": "video.mp4",
  "publish_status": "published"
}
```
- **必填字段**: title, content, user_id

### 4. 更新日记
- **URL**: `/api/diaries/{diary_id}`
- **方法**: PUT
- **请求体**: 同创建日记(所有字段均可选)

### 5. 删除日记
- **URL**: `/api/diaries/{diary_id}`
- **方法**: DELETE
- **响应**: `{"message": "日记删除成功"}`

---

## 错误码说明
- `400`: 请求参数错误
- `401`: 未授权（token无效或过期）
- `404`: 资源不存在
- `200`: 请求成功
- `201`: 创建成功

---

## 注意事项
1. 所有日期格式为 `YYYY-MM-DD`
2. 所有时间格式为 `YYYY-MM-DD HH:MM:SS`
3. 图片和视频字段存储文件路径或URL
4. publish_status 可选值: 'draft'(草稿), 'published'(已发布)
5. 需要认证的接口请在请求头中添加: `Authorization: Bearer <token>`
