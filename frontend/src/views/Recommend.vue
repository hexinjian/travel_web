<template>
  <!-- 旅游推荐页面 -->
  <div class="recommend-container">
    <!-- 页面标题 -->
    <div class="page-header">
      <h2>旅游推荐</h2>
      <p>为您推荐最适合的旅游目的地</p>
    </div>

    <!-- 搜索和筛选区域 -->
    <div class="search-section">
      <el-input
        v-model="searchKeyword"
        placeholder="搜索目的地、景点或关键词"
        clearable
        style="width: 300px"
      >
        <template #prefix>
          <el-icon><Search /></el-icon>
        </template>
      </el-input>

      <el-select
        v-model="selectedCategory"
        placeholder="选择分类"
        style="width: 150px; margin-left: 10px"
      >
        <el-option
          v-for="item in categories"
          :key="item.value"
          :label="item.label"
          :value="item.value"
        />
      </el-select>

      <el-button type="primary" @click="handleSearch" style="margin-left: 10px">
        搜索
      </el-button>
    </div>

    <!-- 推荐内容区域 -->
    <div class="recommend-content">
      <!-- 热门推荐轮播图 -->
      <el-carousel height="300px" class="carousel">
        <el-carousel-item v-for="item in carouselItems" :key="item.id">
          <img :src="item.image" alt="轮播图" class="carousel-image" />
          <div class="carousel-caption">
            <h3>{{ item.title }}</h3>
            <p>{{ item.description }}</p>
          </div>
        </el-carousel-item>
      </el-carousel>

      <!-- 推荐目的地列表 -->
      <div class="recommend-list">
        <h3>热门推荐目的地</h3>
        <el-row :gutter="20">
          <el-col
            v-for="destination in destinations"
            :key="destination.id"
            :span="8"
          >
            <el-card class="destination-card" shadow="hover">
              <img :src="destination.image" alt="目的地" class="card-image" />
              <div class="card-content">
                <h4>{{ destination.name }}</h4>
                <p class="card-description">{{ destination.description }}</p>
                <div class="card-footer">
                  <span class="rating">
                    <el-icon><Star /></el-icon>
                    {{ destination.rating }}
                  </span>
                  <span class="price">{{ destination.price }}</span>
                </div>
                <el-button
                  type="primary"
                  size="small"
                  @click="viewDestination(destination)"
                >
                  查看详情
                </el-button>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </div>

      <!-- 主题推荐 -->
      <div class="theme-recommend">
        <h3>主题推荐</h3>
        <el-row :gutter="20">
          <el-col
            v-for="theme in themes"
            :key="theme.id"
            :span="6"
          >
            <el-card class="theme-card" shadow="hover">
              <div class="theme-icon">
                <el-icon :size="40"><component :is="theme.icon" /></el-icon>
              </div>
              <h4>{{ theme.name }}</h4>
              <p>{{ theme.description }}</p>
            </el-card>
          </el-col>
        </el-row>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { Search, Star } from '@element-plus/icons-vue'

// 搜索关键词
const searchKeyword = ref('')

// 选中的分类
const selectedCategory = ref('')

// 分类选项
const categories = [
  { value: 'all', label: '全部' },
  { value: 'scenic', label: '风景名胜' },
  { value: 'beach', label: '海滨度假' },
  { value: 'mountain', label: '登山徒步' },
  { value: 'city', label: '城市观光' }
]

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

// 目的地数据
const destinations = ref([
  {
    id: 1,
    name: '桂林阳朔',
    description: '漓江两岸的山水风光美不胜收，是摄影爱好者的天堂',
    image: 'https://placehold.co/400x250/409eff/ffffff?text=桂林阳朔',
    rating: 4.8,
    price: '¥599'
  },
  {
    id: 2,
    name: '三亚亚龙湾',
    description: '清澈的海水和细腻的沙滩，是度假放松的理想之地',
    image: 'https://placehold.co/400x250/fec177/ffffff?text=三亚亚龙湾',
    rating: 4.7,
    price: '¥899'
  },
  {
    id: 3,
    name: '拉萨布达拉宫',
    description: '感受藏传佛教文化的神圣与庄严',
    image: 'https://placehold.co/400x250/42b983/ffffff?text=拉萨布达拉宫',
    rating: 4.9,
    price: '¥699'
  },
  {
    id: 4,
    name: '杭州西湖',
    description: '江南水乡的诗意美景，四季皆宜游览',
    image: 'https://placehold.co/400x250/ff7300/ffffff?text=杭州西湖',
    rating: 4.6,
    price: '¥499'
  },
  {
    id: 5,
    name: '张家界国家森林公园',
    description: '世界自然遗产，奇峰异石令人叹为观止',
    image: 'https://placehold.co/400x250/34d399/ffffff?text=张家界',
    rating: 4.8,
    price: '¥559'
  },
  {
    id: 6,
    name: '青岛海滨',
    description: '红瓦绿树、碧海蓝天，充满欧陆风情的海滨城市',
    image: 'https://placehold.co/400x250/63e6be/ffffff?text=青岛海滨',
    rating: 4.5,
    price: '¥459'
  }
])

// 主题推荐数据
const themes = ref([
  {
    id: 1,
    name: '亲子游',
    description: '适合家庭出游的景点和活动',
    icon: 'StarFilled'
  },
  {
    id: 2,
    name: '情侣游',
    description: '浪漫温馨的二人世界目的地',
    icon: 'ChatDotRound'
  },
  {
    id: 3,
    name: '冒险游',
    description: '刺激有趣的户外探险体验',
    icon: 'Trophy'
  },
  {
    id: 4,
    name: '文化游',
    description: '感受历史文化的深度之旅',
    icon: 'Notebook'
  }
])

// 处理搜索
const handleSearch = () => {
  console.log('搜索关键词:', searchKeyword.value)
  console.log('选择分类:', selectedCategory.value)
  // 这里可以添加实际的搜索逻辑
}

// 查看目的地详情
const viewDestination = (destination) => {
  console.log('查看目的地:', destination)
  // 这里可以添加跳转到详情页的逻辑
}
</script>

<style scoped>
/* 页面容器样式 */
.recommend-container {
  padding: 20px;
}

/* 页面标题样式 */
.page-header {
  margin-bottom: 30px;
}

.page-header h2 {
  font-size: 28px;
  color: #303133;
  margin-bottom: 10px;
}

.page-header p {
  color: #909399;
  font-size: 14px;
}

/* 搜索区域样式 */
.search-section {
  display: flex;
  align-items: center;
  margin-bottom: 30px;
}

/* 轮播图样式 */
.carousel {
  margin-bottom: 30px;
  border-radius: 8px;
  overflow: hidden;
}

.carousel-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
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

/* 推荐列表样式 */
.recommend-list,
.theme-recommend {
  margin-bottom: 30px;
}

.recommend-list h3,
.theme-recommend h3 {
  font-size: 20px;
  color: #303133;
  margin-bottom: 20px;
}

/* 目的地卡片样式 */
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

.card-content h4 {
  font-size: 16px;
  color: #303133;
  margin: 0 0 10px 0;
}

.card-description {
  font-size: 14px;
  color: #606266;
  margin: 0 0 15px 0;
  line-height: 1.5;
}

.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.rating {
  color: #ff9f0f;
  font-size: 14px;
}

.price {
  color: #f56c6c;
  font-size: 18px;
  font-weight: bold;
}

/* 主题卡片样式 */
.theme-card {
  text-align: center;
  padding: 30px 20px;
  border-radius: 8px;
  transition: transform 0.3s;
}

.theme-card:hover {
  transform: translateY(-5px);
}

.theme-icon {
  color: #409eff;
  margin-bottom: 15px;
}

.theme-card h4 {
  font-size: 16px;
  color: #303133;
  margin: 0 0 10px 0;
}

.theme-card p {
  font-size: 14px;
  color: #606266;
  margin: 0;
}
</style>
