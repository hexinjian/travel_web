/* README 文件 */
# 旅游推荐系统前端项目

这是一个基于 Vue3 + Element Plus 开发的旅游推荐系统前端项目。

## 项目功能

本系统实现了以下核心功能模块：

1. **旅游推荐** - 根据用户偏好推荐旅游目的地
2. **路线规划** - 为用户定制专属的旅行路线
3. **旅行日记** - 用户分享旅行点滴和经验
4. **同伴招募** - 寻找志同道合的旅行伙伴
5. **个人主页** - 管理个人信息和旅行记录

## 技术栈

- **前端框架**: Vue 3
- **UI 组件库**: Element Plus
- **路由管理**: Vue Router
- **状态管理**: Pinia
- **HTTP 请求**: Axios
- **构建工具**: Vite

## 项目结构

```
git_test/
├── src/                      # 源代码目录
│   ├── api/                  # API 接口层
│   │   ├── request.js       # Axios 请求配置
│   │   ├── recommend.js     # 旅游推荐接口
│   │   ├── planning.js      # 路线规划接口
│   │   ├── diary.js         # 旅行日记接口
│   │   ├── companion.js     # 同伴招募接口
│   │   └── user.js          # 用户接口
│   ├── assets/               # 静态资源
│   │   └── styles/          # 样式文件
│   │       ├── global.css   # 全局样式
│   │       ├── theme.css    # 主题配置
│   │       └── index.css    # 样式入口
│   ├── components/           # 公共组件
│   │   └── Layout.vue       # 布局组件
│   ├── router/               # 路由配置
│   │   └── index.js         # 路由定义
│   ├── store/                # 状态管理
│   ├── utils/                # 工具函数
│   │   └── index.js         # 工具函数集合
│   ├── views/                # 页面组件
│   │   ├── Home.vue         # 首页
│   │   ├── Recommend.vue    # 旅游推荐
│   │   ├── RoutePlanning.vue # 路线规划
│   │   ├── Diary.vue        # 旅行日记
│   │   ├── Companion.vue    # 同伴招募
│   │   └── Profile.vue      # 个人主页
│   ├── App.vue               # 应用根组件
│   └── main.js               # 入口文件
├── index.html                # HTML 模板
├── package.json              # 项目配置
└── vite.config.js            # Vite 配置
```

## 安装和运行

### 安装依赖

```bash
npm install
```

### 启动开发服务器

```bash
npm run dev
```

### 构建生产版本

```bash
npm run build
```

### 预览生产版本

```bash
npm run preview
```

## 开发指南

### 代码规范

1. **命名规范**
   - 组件名使用大驼峰命名法 (PascalCase)
   - 变量和函数使用小驼峰命名法 (camelCase)
   - 常量使用全大写下划线分隔 (UPPER_SNAKE_CASE)

2. **注释规范**
   - 所有组件、函数都需要添加注释
   - 复杂逻辑需要添加行内注释
   - API 接口需要说明参数和返回值

3. **文件组织**
   - 按功能模块组织文件
   - 公共组件放在 `components` 目录
   - 页面组件放在 `views` 目录

### API 接口

后端 API 地址: `http://localhost:5000/api`

所有 API 请求都会自动添加 `/api` 前缀。

## 贡献指南

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

## 许可证

MIT License

## 联系方式

如有问题，请联系开发团队。
