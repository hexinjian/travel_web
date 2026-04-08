/* 入口文件 */
import { createApp } from 'vue'
import { createPinia } from 'pinia'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import zhCn from 'element-plus/es/locale/lang/zh-cn'

import App from './App.vue'
import router from './router'
import '@/assets/styles/index.css'

// 创建 Vue 应用实例
const app = createApp(App)

// 使用状态管理
app.use(createPinia())

// 使用路由
app.use(router)

// 使用 Element Plus 组件库
app.use(ElementPlus, {
  locale: zhCn, // 配置中文语言包
})

// 挂载应用到 DOM
app.mount('#app')
