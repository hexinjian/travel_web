<template>
  <!-- 首页 -->
  <div class="home-container">
    <!-- 欢迎区域 -->
    <div class="welcome-section">
      <h1>欢迎来到旅游推荐系统</h1>
      <p>发现世界之美，开启您的精彩旅程</p>
      <div class="search-box">
        <el-input
          v-model="searchInput"
          placeholder="搜索目的地、景点或关键词"
          clearable
          size="large"
        >
          <template #prefix>
            <el-icon><Search /></el-icon>
          </template>
          <template #append>
            <el-button :icon="Search" @click="handleSearch" />
          </template>
        </el-input>
      </div>
    </div>

    <!-- 快捷入口 -->
    <div class="quick-links">
      <h2>快捷入口</h2>
      <el-row :gutter="20">
        <el-col :span="6" v-for="link in links" :key="link.id">
          <el-card class="link-card" shadow="hover" @click="navigateTo(link.path)">
            <div class="link-icon">
              <el-icon :size="40" :color="link.color">
                <component :is="link.icon" />
              </el-icon>
            </div>
            <h3>{{ link.title }}</h3>
            <p>{{ link.description }}</p>
          </el-card>
        </el-col>
      </el-row>
    </div>

    <!-- 热门推荐 -->
    <div class="hot-recommend">
      <h2>热门推荐</h2>
      <el-carousel height="300px">
        <el-carousel-item v-for="item in carouselItems" :key="item.id">
          <img :src="item.image" alt="轮播图" class="carousel-image" />
          <div class="carousel-caption">
            <h3>{{ item.title }}</h3>
            <p>{{ item.description }}</p>
          </div>
        </el-carousel-item>
      </el-carousel>
    </div>

    <!-- 推荐目的地 -->
    <div class="recommended-destinations">
      <h2>推荐目的地</h2>
      <el-row :gutter="20">
        <el-col :span="8" v-for="destination in destinations" :key="destination.id">
          <el-card class="destination-card" shadow="hover">
            <img :src="destination.image" alt="目的地" class="card-image" />
            <div class="card-content">
              <h3>{{ destination.name }}</h3>
              <p>{{ destination.description }}</p>
              <div class="card-footer">
                <span class="rating">
                  <el-icon><Star /></el-icon>
                  {{ destination.rating }}
                </span>
                <el-button type="primary" size="small" @click="viewDestination(destination)">
                  查看详情
                </el-button>
              </div>
            </div>
          </el-card>
        </el-col>
      </el-row>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { Search, Star, MapLocation, Avatar } from '@element-plus/icons-vue'
import { useRouter } from 'vue-router'

// 路由实例
const router = useRouter()

// 搜索输入
const searchInput = ref('')

// 快捷链接数据
const links = ref([
  {
    id: 1,
    title: '旅游推荐',
    description: '为您推荐最适合的旅游目的地',
    path: '/recommend',
    icon: 'Search',
    color: '#409eff'
  },
  {
    id: 2,
    title: '路线规划',
    description: '为您定制专属的旅行路线',
    path: '/planning',
    icon: 'MapLocation',
    color: '#f56c6c'
  },
  {
    id: 3,
    title: '旅行日记',
    description: '记录您的旅行点滴',
    path: '/diary',
    icon: 'Notebook',
    color: '#67c23a'
  },
  {
    id: 4,
    title: '同伴招募',
    description: '寻找志同道合的旅伴',
    path: '/companion',
    icon: 'Avatar',
    color: '#e6a23c'
  }
])

// 轮播图数据
const carouselItems = ref([
  {
    id: 1,
    title: '桂林山水甲天下',
    description: '体验山水画卷般的自然美景',
    image: 'https://placehold.co/800x300/409eff/ffffff?text=桂林山水'
  },
  {
    id: 2,
    title: '三亚海滨度假',
    description: '享受阳光沙滩的热带风情',
    image: 'https://placehold.co/800x300/fec177/ffffff?text=三亚海滨'
  },
  {
    id: 3,
    title: '西藏高原之旅',
    description: '感受雪域高原的神秘魅力',
    image: 'https://placehold.co/800x300/42b983/ffffff?text=西藏高原'
  }
])

// 推荐目的地数据
const destinations = ref([
  {
    id: 1,
    name: '桂林阳朔',
    description: '漓江两岸的山水风光美不胜收',
    image: 'https://placehold.co/400x250/409eff/ffffff?text=桂林阳朔',
    rating: 4.8
  },
  {
    id: 2,
    name: '三亚亚龙湾',
    description: '清澈的海水和细腻的沙滩',
    image: 'https://placehold.co/400x250/fec177/ffffff?text=三亚亚龙湾',
    rating: 4.7
  },
  {
    id: 3,
    name: '拉萨布达拉宫',
    description: '感受藏传佛教文化的神圣与庄严',
    image: 'https://placehold.co/400x250/42b983/ffffff?text=拉萨布达拉宫',
    rating: 4.9
  }
])

// 处理搜索
const handleSearch = () => {
  console.log('搜索:', searchInput.value)
}

// 导航到指定页面
const navigateTo = (path) => {
  router.push(path)
}

// 查看目的地
const viewDestination = (destination) => {
  console.log('查看目的地:', destination)
}
</script>

<style scoped>
/* 页面容器样式 */
.home-container {
  padding: 20px;
}

/* 欢迎区域样式 */
.welcome-section {
  text-align: center;
  padding: 60px 20px;
  background: linear-gradient(135deg, #409eff 0%, #67c23a 100%);
  border-radius: 12px;
  margin-bottom: 40px;
  color: white;
}

.welcome-section h1 {
  font-size: 36px;
  margin-bottom: 20px;
}

.welcome-section p {
  font-size: 18px;
  margin-bottom: 30px;
  opacity: 0.9;
}

.search-box {
  max-width: 600px;
  margin: 0 auto;
}

/* 快捷链接样式 */
.quick-links {
  margin-bottom: 40px;
}

.quick-links h2 {
  font-size: 24px;
  color: #303133;
  margin-bottom: 20px;
  text-align: center;
}

.link-card {
  text-align: center;
  padding: 30px 20px;
  border-radius: 8px;
  transition: transform 0.3s;
  cursor: pointer;
}

.link-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.link-icon {
  margin-bottom: 15px;
}

.link-card h3 {
  font-size: 16px;
  color: #303133;
  margin: 10px 0;
}

.link-card p {
  font-size: 14px;
  color: #606266;
  margin: 0;
}

/* 热门推荐样式 */
.hot-recommend {
  margin-bottom: 40px;
}

.hot-recommend h2 {
  font-size: 24px;
  color: #303133;
  margin-bottom: 20px;
}

.carousel-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 8px;
}

.carousel-caption {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  background: linear-gradient(to top, rgba(0, 0, 0, 0.8), transparent);
  padding: 30px;
  color: white;
}

.carousel-caption h3 {
  margin: 0 0 10px 0;
  font-size: 24px;
}

.carousel-caption p {
  margin: 0;
  font-size: 14px;
}

/* 推荐目的地样式 */
.recommended-destinations {
  margin-bottom: 40px;
}

.recommended-destinations h2 {
  font-size: 24px;
  color: #303133;
  margin-bottom: 20px;
}

.destination-card {
  margin-bottom: 20px;
  border-radius: 8px;
  overflow: hidden;
  transition: transform 0.3s;
}

.destination-card:hover {
  transform: translateY(-5px);
}

.card-image {
  width: 100%;
  height: 200px;
  object-fit: cover;
}

.card-content {
  padding: 15px;
}

.card-content h3 {
  font-size: 16px;
  color: #303133;
  margin: 0 0 10px 0;
}

.card-content p {
  font-size: 14px;
  color: #606266;
  margin: 0 0 15px 0;
}

.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.rating {
  color: #ff9f0f;
  font-size: 14px;
}
</style>
