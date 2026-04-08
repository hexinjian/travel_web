<template>
  <!-- 布局容器 -->
  <el-container class="layout-container">
    <!-- 侧边栏导航 -->
    <el-aside width="200px" class="layout-aside">
      <div class="logo">旅游推荐系统</div>
      <el-menu
        :default-active="activeMenu"
        router
        class="layout-menu"
      >
        <!-- 菜单项：首页 -->
        <el-menu-item index="/">
          <el-icon><HomeFilled /></el-icon>
          <span>首页</span>
        </el-menu-item>

        <!-- 菜单项：旅游推荐 -->
        <el-menu-item index="/recommend">
          <el-icon><Search /></el-icon>
          <span>旅游推荐</span>
        </el-menu-item>

        <!-- 菜单项：路线规划 -->
        <el-menu-item index="/planning">
          <el-icon><MapLocation /></el-icon>
          <span>路线规划</span>
        </el-menu-item>

        <!-- 菜单项：旅行日记 -->
        <el-menu-item index="/diary">
          <el-icon><Notebook /></el-icon>
          <span>旅行日记</span>
        </el-menu-item>

        <!-- 菜单项：同伴招募 -->
        <el-menu-item index="/companion">
          <el-icon><Avatar /></el-icon>
          <span>同伴招募</span>
        </el-menu-item>

        <!-- 菜单项：个人主页 -->
        <el-menu-item index="/profile">
          <el-icon><User /></el-icon>
          <span>个人主页</span>
        </el-menu-item>
      </el-menu>
    </el-aside>

    <!-- 主内容区域 -->
    <el-container>
      <!-- 顶部栏 -->
      <el-header class="layout-header">
        <div class="header-right">
          <el-dropdown v-if="isAuthenticated" @command="handleCommand">
            <span class="el-dropdown-link">
              <el-icon><User /></el-icon>
              <span>{{ username }}</span>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="profile">个人中心</el-dropdown-item>
                <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
          <el-button v-else type="primary" size="small" @click="goToLogin">
            登录
          </el-button>
        </div>
      </el-header>

      <!-- 页面内容 -->
      <el-main class="layout-main">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store/user'
import {
  HomeFilled,
  Search,
  MapLocation,
  Notebook,
  Avatar,
  User
} from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const router = useRouter()
const userStore = useUserStore()

const isAuthenticated = computed(() => userStore.isAuthenticated)
const username = computed(() => userStore.user?.username || '用户')

const activeMenu = computed(() => {
  return window.location.pathname
})

const handleCommand = (command) => {
  if (command === 'profile') {
    router.push('/profile')
  } else if (command === 'logout') {
    handleLogout()
  }
}

const handleLogout = () => {
  userStore.logout()
  ElMessage.success('已退出登录')
  router.push('/login')
}

const goToLogin = () => {
  router.push('/login')
}
</script>

<style scoped>
/* 布局容器样式 */
.layout-container {
  height: 100vh;
  width: 100%;
}

/* 侧边栏样式 */
.layout-aside {
  background-color: #304156;
  display: flex;
  flex-direction: column;
}

/* Logo 样式 */
.logo {
  color: #fff;
  font-size: 20px;
  font-weight: bold;
  padding: 20px;
  text-align: center;
  border-bottom: 1px solid #4b5d72;
}

/* 菜单样式 */
.layout-menu {
  border-right: none;
  flex: 1;
}

/* 顶部栏样式 */
.layout-header {
  background-color: #fff;
  border-bottom: 1px solid #e6e6e6;
  padding: 0 20px;
  display: flex;
  align-items: center;
  justify-content: flex-end;
}

/* 头部右侧样式 */
.header-right .el-dropdown-link {
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  color: #606266;
}

/* 主内容区域样式 */
.layout-main {
  background-color: #f5f7fa;
  padding: 20px;
  overflow-y: auto;
}
</style>
