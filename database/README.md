# 数据库架构概述

## 目录结构

```
database/
├── schema.sql     # 数据库表结构定义
├── data.sql       # 初始数据
├── db.js          # 数据库连接配置
└── README.md      # 数据库架构说明
```

## 数据库表结构

### 1. users表
- **id**: 用户ID，自增主键
- **username**: 用户名，唯一
- **email**: 邮箱，唯一
- **password**: 密码（加密存储）
- **created_at**: 创建时间
- **updated_at**: 更新时间

### 2. projects表
- **id**: 项目ID，自增主键
- **name**: 项目名称
- **description**: 项目描述
- **user_id**: 创建用户ID（外键）
- **status**: 项目状态（active, inactive, completed）
- **created_at**: 创建时间
- **updated_at**: 更新时间

### 3. tasks表
- **id**: 任务ID，自增主键
- **title**: 任务标题
- **description**: 任务描述
- **project_id**: 所属项目ID（外键）
- **status**: 任务状态（todo, in_progress, completed）
- **priority**: 任务优先级（low, medium, high）
- **due_date**: 截止日期
- **created_at**: 创建时间
- **updated_at**: 更新时间

## 使用方法

1. **创建数据库**：首先创建名为 `project_management` 的数据库
2. **执行schema.sql**：运行该文件创建表结构
3. **执行data.sql**：运行该文件插入初始数据
4. **配置db.js**：修改数据库连接参数为实际值

## 技术说明

- **数据库类型**：MySQL
- **字符集**：utf8mb4
- **存储引擎**：InnoDB
- **外键约束**：使用外键确保数据一致性
