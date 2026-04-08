import { createRouter, createWebHistory } from 'vue-router'

// 页面组件导入
import Login from '@/views/Login.vue'
import Register from '@/views/Register.vue'
import Layout from '@/components/Layout.vue'
import Home from '@/views/Home.vue'
import Recommend from '@/views/Recommend.vue'
import RoutePlanning from '@/views/RoutePlanning.vue'
import Diary from '@/views/Diary.vue'
import Companion from '@/views/Companion.vue'
import Profile from '@/views/Profile.vue'

// 路由配置数组
const routes = [
  {
    path: '/login',
    name: 'Login',
    component: Login
  },
  {
    path: '/register',
    name: 'Register',
    component: Register
  },
  {
    path: '/',
    component: Layout, // 使用布局组件作为父路由
    children: [
      {
        path: '', // 默认路由，显示首页
        name: 'Home',
        component: Home
      },
      {
        path: '/recommend', // 旅游推荐页面
        name: 'Recommend',
        component: Recommend
      },
      {
        path: '/planning', // 旅游路线规划页面
        name: 'RoutePlanning',
        component: RoutePlanning
      },
      {
        path: '/diary', // 旅行日记分享页面
        name: 'Diary',
        component: Diary
      },
      {
        path: '/companion', // 旅游同伴招募页面
        name: 'Companion',
        component: Companion
      },
      {
        path: '/profile', // 个人主页
        name: 'Profile',
        component: Profile
      }
    ]
  }
]

// 创建路由实例
const router = createRouter({
  // 使用 HTML5 历史模式
  history: createWebHistory(),
  routes
})

export default router
