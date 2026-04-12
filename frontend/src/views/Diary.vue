<template>
  <!-- 旅行日记分享页面 -->
  <div class="diary-container">
    <!-- 页面标题 -->
    <div class="page-header">
      <h2>旅行日记</h2>
      <p>记录您的旅行点滴，分享美好回忆</p>
    </div>

    <!-- 发布按钮 -->
    <div class="publish-section">
      <el-button type="primary" @click="showPublishDialog = true">
        <el-icon><Plus /></el-icon>
        发布日记
      </el-button>
    </div>

    <!-- 日记列表 -->
    <div class="diary-list">
      <div 
        v-for="diary in diaries" 
        :key="diary.id"
        class="diary-card"
      >
        <!-- 日记头像和信息 -->
        <div class="diary-header">
          <img :src="diary.avatar" alt="头像" class="avatar" />
          <div class="user-info">
            <span class="username">{{ diary.username }}</span>
            <span class="date">{{ diary.date }}</span>
          </div>
        </div>

        <!-- 日记内容 -->
        <div class="diary-content">
          <h3 class="title">{{ diary.title }}</h3>
          <p class="summary">{{ diary.summary }}</p>
          
          <!-- 图片展示 -->
          <div class="images" v-if="diary.images.length">
            <img 
              v-for="(image, index) in diary.images" 
              :key="index"
              :src="image"
              alt="图片"
              class="diary-image"
            />
          </div>

          <!-- 标签 -->
          <div class="tags">
            <el-tag 
              v-for="tag in diary.tags" 
              :key="tag"
              size="small"
              type="info"
            >
              {{ tag }}
            </el-tag>
          </div>

          <!-- 互动信息 -->
          <div class="interaction">
            <div class="stats">
              <span>
                <el-icon><StarFilled /></el-icon>
                {{ diary.likes }}
              </span>
              <span>
                <el-icon><ChatLineRound /></el-icon>
                {{ diary.comments }}
              </span>
              <span>
                <el-icon><Calendar /></el-icon>
                {{ diary.days }}天
              </span>
            </div>
            <div class="actions">
              <el-button type="text" @click="likeDiary(diary)">
                <el-icon><StarFilled /></el-icon>
                点赞
              </el-button>
              <el-button type="text" @click="commentDiary(diary)">
                <el-icon><ChatDotRound /></el-icon>
                评论
              </el-button>
              <el-button type="text" @click="shareDiary(diary)">
                <el-icon><Share /></el-icon>
                分享
              </el-button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 发布日记对话框 -->
    <el-dialog
      v-model="showPublishDialog"
      title="发布旅行日记"
      width="600px"
    >
      <el-form :model="form" label-width="100px">
        <el-form-item label="标题">
          <el-input v-model="form.title" placeholder="请输入标题" />
        </el-form-item>

        <el-form-item label="目的地">
          <el-input v-model="form.destination" placeholder="请输入目的地" />
        </el-form-item>

        <el-form-item label="行程天数">
          <el-input-number v-model="form.days" :min="1" :max="30" />
        </el-form-item>

        <el-form-item label="预算">
          <el-input v-model="form.budget" placeholder="请输入预算" />
        </el-form-item>

        <el-form-item label="日记内容">
          <el-input
            v-model="form.content"
            type="textarea"
            :rows="6"
            placeholder="请输入日记内容"
          />
        </el-form-item>

        <el-form-item label="标签">
          <el-tag
            v-for="tag in form.tags"
            :key="tag"
            closable
            @close="removeTag(tag)"
            type="info"
            size="small"
            style="margin-right: 10px"
          >
            {{ tag }}
          </el-tag>
          <el-input
            v-if="tagInputVisible"
            v-model="tagInput"
            ref="tagInputRef"
            class="tag-input"
            size="small"
            @keyup.enter="addTag"
            @blur="addTag"
          />
          <el-button
            v-else
            size="small"
            type="primary"
            @click="showTagInput"
          >
            + 添加标签
          </el-button>
        </el-form-item>
      </el-form>

      <template #footer>
        <el-button @click="showPublishDialog = false">取消</el-button>
        <el-button type="primary" @click="publishDiary">发布</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, nextTick } from 'vue'
import {
  Plus,
  StarFilled,
  ChatLineRound,
  Share,
  Calendar,
  Money,
  Location,
  ChatDotRound
} from '@element-plus/icons-vue'

// 是否显示发布对话框
const showPublishDialog = ref(false)

// 日记列表数据
const diaries = ref([
  {
    id: 1,
    username: '旅行爱好者小王',
    avatar: 'https://placehold.co/100x100/409eff/ffffff?text=王',
    date: '2024-03-15',
    title: '桂林山水甲天下',
    summary: '这次桂林之旅让我深深体会到了"桂林山水甲天下"的美誉实至名归。漓江的水清澈见底，象鼻山的奇特造型令人叹为观止...',
    tags: ['桂林', '山水', '自然风光', '摄影'],
    images: [
      'https://placehold.co/600x400/409eff/ffffff?text=漓江风光',
      'https://placehold.co/600x400/fec177/ffffff?text=象鼻山'
    ],
    likes: 128,
    comments: 24,
    days: 7,
    budget: '¥3500'
  },
  {
    id: 2,
    username: '摄影达人小李',
    avatar: 'https://placehold.co/100x100/fec177/ffffff?text=李',
    date: '2024-03-10',
    title: '三亚海滨度假',
    summary: '阳光、沙滩、海浪，三亚真的是度假的好地方。海风轻拂，海水清澈，让人流连忘返...',
    tags: ['三亚', '海滨', '度假', '摄影'],
    images: [
      'https://placehold.co/600x400/fec177/ffffff?text=亚龙湾',
      'https://placehold.co/600x400/42b983/ffffff?text=海棠湾'
    ],
    likes: 256,
    comments: 48,
    days: 5,
    budget: '¥4000'
  },
  {
    id: 3,
    username: '文化探索者小张',
    avatar: 'https://placehold.co/100x100/67c23a/ffffff?text=张',
    date: '2024-03-05',
    title: '拉萨文化之旅',
    summary: '布达拉宫的庄严、大昭寺的宁静、八廓街的热闹，拉萨的文化氛围让人沉浸其中，心灵得到净化...',
    tags: ['拉萨', '文化', '宗教', '高原'],
    images: [
      'https://placehold.co/600x400/42b983/ffffff?text=布达拉宫',
      'https://placehold.co/600x400/fec177/ffffff?text=大昭寺'
    ],
    likes: 192,
    comments: 36,
    days: 6,
    budget: '¥3000'
  }
])

// 发布表单数据
const form = reactive({
  title: '',
  destination: '',
  days: 7,
  budget: '',
  content: '',
  tags: []
})

// 标签输入相关
const tagInput = ref('')
const tagInputRef = ref(null)
const tagInputVisible = ref(false)

// 添加标签
const addTag = () => {
  if (tagInput.value) {
    form.tags.push(tagInput.value)
    tagInput.value = ''
    tagInputVisible.value = false
  }
}

// 移除标签
const removeTag = (tag) => {
  form.tags = form.tags.filter(t => t !== tag)
}

// 显示标签输入框
const showTagInput = () => {
  tagInputVisible.value = true
  nextTick(() => {
    tagInputRef.value.focus()
  })
}

// 点赞日记
const likeDiary = (diary) => {
  console.log('点赞:', diary.id)
  // 这里可以添加点赞逻辑
}

// 评论日记
const commentDiary = (diary) => {
  console.log('评论:', diary.id)
  // 这里可以添加评论逻辑
}

// 分享日记
const shareDiary = (diary) => {
  console.log('分享:', diary.id)
  // 这里可以添加分享逻辑
}

// 发布日记
const publishDiary = () => {
  if (!form.title || !form.content) {
    ElMessage.warning('标题和内容不能为空')
    return
  }

  const newDiary = {
    id: diaries.value.length + 1,
    username: '旅行爱好者',
    avatar: 'https://placehold.co/100x100/409eff/ffffff?text=旅',
    date: new Date().toLocaleDateString('zh-CN'),
    title: form.title,
    summary: form.content.substring(0, 100) + '...',
    tags: form.tags,
    images: [],
    likes: 0,
    comments: 0,
    days: form.days,
    budget: form.budget
  }

  diaries.value.unshift(newDiary)
  showPublishDialog.value = false

  // 重置表单
  form.title = ''
  form.destination = ''
  form.days = 7
  form.budget = ''
  form.content = ''
  form.tags = []

  ElMessage.success('日记发布成功')
}
</script>

<style scoped>
/* 页面容器样式 */
.diary-container {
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

/* 发布区域样式 */
.publish-section {
  margin-bottom: 30px;
}

/* 日记列表样式 */
.diary-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 日记卡片样式 */
.diary-card {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s;
}

.diary-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.15);
}

/* 日记头部样式 */
.diary-header {
  display: flex;
  align-items: center;
  margin-bottom: 20px;
}

.avatar {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  margin-right: 15px;
}

.user-info {
  display: flex;
  flex-direction: column;
}

.username {
  font-weight: bold;
  color: #303133;
  font-size: 16px;
}

.date {
  color: #909399;
  font-size: 14px;
}

/* 日记内容样式 */
.diary-content {
  margin-bottom: 20px;
}

.title {
  font-size: 20px;
  color: #303133;
  margin: 0 0 10px 0;
  font-weight: bold;
}

.summary {
  color: #606266;
  line-height: 1.6;
  margin: 0 0 15px 0;
}

/* 图片展示样式 */
.images {
  display: flex;
  gap: 10px;
  margin-bottom: 15px;
}

.diary-image {
  width: 150px;
  height: 100px;
  object-fit: cover;
  border-radius: 8px;
}

/* 标签样式 */
.tags {
  margin-bottom: 15px;
}

/* 互动信息样式 */
.interaction {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 15px;
  border-top: 1px solid #eee;
}

.stats {
  display: flex;
  gap: 20px;
}

.stats span {
  display: flex;
  align-items: center;
  gap: 5px;
  color: #606266;
  font-size: 14px;
}

.actions {
  display: flex;
  gap: 10px;
}

/* 标签输入样式 */
.tag-input {
  width: 80px;
  margin-right: 10px;
}
</style>
