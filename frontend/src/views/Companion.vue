<template>
  <!-- 旅游同伴招募页面 -->
  <div class="companion-container">
    <!-- 页面标题 -->
    <div class="page-header">
      <h2>旅游同伴招募</h2>
      <p>寻找志同道合的旅伴，一起出发吧！</p>
    </div>

    <!-- 发布招募信息按钮 -->
    <div class="action-bar">
      <el-button type="primary" @click="showPublishDialog = true">
        <el-icon><Plus /></el-icon>
        发布招募信息
      </el-button>
    </div>

    <!-- 筛选区域 -->
    <div class="filter-section">
      <el-input
        v-model="searchKeyword"
        placeholder="搜索目的地、用户名或关键词"
        clearable
        style="width: 300px"
      >
        <template #prefix>
          <el-icon><Search /></el-icon>
        </template>
      </el-input>

      <el-select
        v-model="selectedDestination"
        placeholder="选择目的地"
        style="width: 150px; margin-left: 10px"
      >
        <el-option
          v-for="item in destinations"
          :key="item.value"
          :label="item.label"
          :value="item.value"
        />
      </el-select>

      <el-select
        v-model="selectedTime"
        placeholder="选择出行时间"
        style="width: 150px; margin-left: 10px"
      >
        <el-option label="本周" value="week" />
        <el-option label="本月" value="month" />
        <el-option label="本季度" value="quarter" />
      </el-select>

      <el-button type="primary" @click="handleSearch" style="margin-left: 10px">
        搜索
      </el-button>
    </div>

    <!-- 招募列表 -->
    <div class="companion-list">
      <!-- 每条招募信息 -->
      <el-card 
        v-for="post in posts" 
        :key="post.id" 
        class="companion-card"
        shadow="hover"
      >
        <!-- 头部信息 -->
        <div class="card-header">
          <div class="user-info">
            <el-avatar :src="post.avatar" size="50" />
            <div class="user-details">
              <span class="username">{{ post.username }}</span>
              <span class="user-level">
                <el-icon><Trophy /></el-icon>
                等级{{ post.level }}
              </span>
            </div>
          </div>
          <div class="post-meta">
            <span class="post-date">{{ post.date }}</span>
            <el-tag 
              v-if="post.isVerified" 
              type="success" 
              size="small"
            >
              已认证
            </el-tag>
          </div>
        </div>

        <!-- 招募内容 -->
        <div class="card-content">
          <div class="travel-info">
            <div class="info-item">
              <el-icon><Location /></el-icon>
              <span>{{ post.destination }}</span>
            </div>
            <div class="info-item">
              <el-icon><Calendar /></el-icon>
              <span>{{ post.travelDate }}</span>
            </div>
            <div class="info-item">
              <el-icon><Calendar /></el-icon>
              <span>{{ post.days }}天</span>
            </div>
            <div class="info-item">
              <el-icon><Money /></el-icon>
              <span>预算 ¥{{ post.budget }}</span>
            </div>
          </div>

          <h3 class="post-title">{{ post.title }}</h3>
          <p class="post-description">{{ post.description }}</p>

          <div class="post-tags">
            <el-tag 
              v-for="tag in post.tags" 
              :key="tag" 
              size="small"
              type="info"
            >
              {{ tag }}
            </el-tag>
          </div>
        </div>

        <!-- 底部操作 -->
        <div class="card-footer">
          <div class="participant-info">
            <el-avatar-group :size="30">
              <el-avatar v-for="user in post.participants" :key="user.id" :src="user.avatar" />
            </el-avatar-group>
            <span class="participant-count">
              {{ post.participantCount }}人已报名
            </span>
          </div>

          <div class="post-actions">
            <el-button 
              type="primary" 
              size="small" 
              @click="applyPost(post.id)"
            >
              申请加入
            </el-button>
            <el-button 
              type="info" 
              size="small" 
              @click="contactAuthor(post.id)"
            >
              联系作者
            </el-button>
          </div>
        </div>
      </el-card>
    </div>

    <!-- 分页 -->
    <div class="pagination">
      <el-pagination
        v-model:current-page="currentPage"
        :page-size="10"
        :total="totalPosts"
        layout="prev, pager, next"
        @current-change="handlePageChange"
      />
    </div>

    <!-- 发布招募弹窗 -->
    <el-dialog
      v-model="showPublishDialog"
      title="发布招募信息"
      width="600px"
      @close="resetForm"
    >
      <el-form :model="publishForm" :rules="publishRules" ref="publishFormRef">
        <el-form-item label="招募标题" prop="title">
          <el-input 
            v-model="publishForm.title" 
            placeholder="例如：寻找3月桂林之旅的旅伴"
          />
        </el-form-item>

        <el-form-item label="目的地" prop="destination">
          <el-input v-model="publishForm.destination" placeholder="请输入旅行目的地" />
        </el-form-item>

        <el-form-item label="出行时间" prop="travelDate">
          <el-date-picker
            v-model="publishForm.travelDate"
            type="daterange"
            range-separator="至"
            start-placeholder="出发日期"
            end-placeholder="返回日期"
            value-format="YYYY-MM-DD"
          />
        </el-form-item>

        <el-form-item label="旅行天数" prop="days">
          <el-input-number
            v-model="publishForm.days"
            :min="1"
            :max="100"
          />
        </el-form-item>

        <el-form-item label="预算范围" prop="budget">
          <el-input v-model="publishForm.budget" placeholder="例如：3000-5000" />
        </el-form-item>

        <el-form-item label="招募人数" prop="requiredCount">
          <el-input-number
            v-model="publishForm.requiredCount"
            :min="1"
            :max="20"
          />
        </el-form-item>

        <el-form-item label="性别要求" prop="gender">
          <el-radio-group v-model="publishForm.gender">
            <el-radio value="any">不限</el-radio>
            <el-radio value="female">限女生</el-radio>
            <el-radio value="male">限男生</el-radio>
          </el-radio-group>
        </el-form-item>

        <el-form-item label="旅行标签" prop="tags">
          <el-tag
            v-for="tag in publishForm.tags"
            :key="tag"
            closable
            @close="removeTag(tag)"
            type="info"
            size="small"
            style="margin-right: 8px"
          >
            {{ tag }}
          </el-tag>
          <el-input
            v-if="tagInputVisible"
            ref="tagInputRef"
            v-model="tagInputValue"
            @keyup.enter="handleTagInputConfirm"
            @blur="handleTagInputConfirm"
          />
          <el-button
            v-else
            size="small"
            @click="showTagInput"
          >
            + 添加标签
          </el-button>
        </el-form-item>

        <el-form-item label="详细描述" prop="description">
          <el-input
            v-model="publishForm.description"
            type="textarea"
            :rows="6"
            placeholder="请详细介绍您的旅行计划、要求、费用分摊方式等"
          />
        </el-form-item>
      </el-form>

      <template #footer>
        <el-button @click="showPublishDialog = false">取消</el-button>
        <el-button type="primary" @click="submitPublish">发布</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import {
  Plus,
  Search,
  Location,
  Calendar,
  Money,
  Trophy
} from '@element-plus/icons-vue'

// 是否显示发布对话框
const showPublishDialog = ref(false)

// 搜索关键词
const searchKeyword = ref('')

// 选中的目的地
const selectedDestination = ref('')

// 选中的时间
const selectedTime = ref('')

// 目的地选项
const destinations = [
  { value: 'all', label: '全部目的地' },
  { value: 'guilin', label: '桂林' },
  { value: 'sanya', label: '三亚' },
  { value: 'lhasa', label: '拉萨' },
  { value: 'hangzhou', label: '杭州' }
]

// 招募列表数据
const posts = ref([
  {
    id: 1,
    username: '旅行达人小张',
    avatar: 'https://placehold.co/100x100/409eff/ffffff?text=张',
    level: 5,
    isVerified: true,
    date: '2024-03-15',
    destination: '桂林',
    travelDate: '2024-04-01 ~ 2024-04-07',
    days: 7,
    budget: '2500-3500',
    title: '寻找4月桂林山水之旅的旅伴',
    description: '计划4月初前往桂林旅游，想找2-3位志同道合的旅伴一起探索漓江、阳朔等地。行程轻松休闲，适合摄影爱好者。',
    tags: ['桂林', '山水', '摄影', '休闲'],
    participants: [
      { id: 1, avatar: 'https://placehold.co/50x50/fec177/ffffff?text=李' },
      { id: 2, avatar: 'https://placehold.co/50x50/42b983/ffffff?text=王' }
    ],
    participantCount: 2,
    requiredCount: 2,
    gender: 'any'
  },
  {
    id: 2,
    username: '阳光女孩小李',
    avatar: 'https://placehold.co/100x100/fec177/ffffff?text=李',
    level: 3,
    isVerified: true,
    date: '2024-03-18',
    destination: '三亚',
    travelDate: '2024-04-15 ~ 2024-04-20',
    days: 5,
    budget: '4000-5000',
    title: '寻找4月三亚海滩度假的姐妹',
    description: '想找几位女生一起前往三亚度假，享受阳光沙滩。主要活动包括海滩游泳、潜水、品尝海鲜等。预算包含住宿和餐饮。',
    tags: ['三亚', '海滩', '女生', '度假'],
    participants: [
      { id: 1, avatar: 'https://placehold.co/50x50/ff7300/ffffff?text=陈' }
    ],
    participantCount: 1,
    requiredCount: 3,
    gender: 'female'
  },
  {
    id: 3,
    username: '摄影爱好者老王',
    avatar: 'https://placehold.co/100x100/42b983/ffffff?text=王',
    level: 4,
    isVerified: true,
    date: '2024-03-10',
    destination: '拉萨',
    travelDate: '2024-05-01 ~ 2024-05-10',
    days: 10,
    budget: '6000-8000',
    title: '寻找5月西藏摄影之旅的伙伴',
    description: '计划5月初前往西藏进行摄影创作，主要拍摄布达拉宫、纳木错、羊卓雍措等景点。需要有高原旅行经验的伙伴。',
    tags: ['西藏', '摄影', '高原', '创作'],
    participants: [],
    participantCount: 0,
    requiredCount: 4,
    gender: 'any'
  }
])

// 总招募数
const totalPosts = ref(50)

// 当前页码
const currentPage = ref(1)

// 发布表单引用
const publishFormRef = ref(null)

// 标签输入引用
const tagInputRef = ref(null)

// 发布表单数据
const publishForm = reactive({
  title: '',
  destination: '',
  travelDate: [],
  days: 7,
  budget: '',
  requiredCount: 2,
  gender: 'any',
  tags: [],
  description: ''
})

// 发布表单验证规则
const publishRules = {
  title: [{ required: true, message: '请输入招募标题', trigger: 'blur' }],
  destination: [{ required: true, message: '请输入旅行目的地', trigger: 'blur' }],
  travelDate: [{ required: true, message: '请选择出行时间', trigger: 'change' }],
  description: [{ required: true, message: '请输入详细描述', trigger: 'blur' }]
}

// 标签输入相关
const tagInputVisible = ref(false)
const tagInputValue = ref('')

// 显示标签输入框
const showTagInput = () => {
  tagInputVisible.value = true
  nextTick(() => {
    tagInputRef.value.focus()
  })
}

// 确认添加标签
const handleTagInputConfirm = () => {
  if (tagInputValue.value) {
    publishForm.tags.push(tagInputValue.value)
    tagInputValue.value = ''
  }
  tagInputVisible.value = false
}

// 移除标签
const removeTag = (tag) => {
  const index = publishForm.tags.indexOf(tag)
  if (index > -1) {
    publishForm.tags.splice(index, 1)
  }
}

// 重置发布表单
const resetForm = () => {
  publishForm.title = ''
  publishForm.destination = ''
  publishForm.travelDate = []
  publishForm.days = 7
  publishForm.budget = ''
  publishForm.requiredCount = 2
  publishForm.gender = 'any'
  publishForm.tags = []
  publishForm.description = ''
}

// 提交发布
const submitPublish = () => {
  publishFormRef.value.validate((valid) => {
    if (valid) {
      console.log('发布数据:', publishForm)
      showPublishDialog.value = false
      // 这里可以添加发布到服务器的逻辑
    }
  })
}

// 搜索
const handleSearch = () => {
  console.log('搜索关键词:', searchKeyword.value)
  console.log('选择目的地:', selectedDestination.value)
  console.log('选择时间:', selectedTime.value)
}

// 申请加入
const applyPost = (id) => {
  console.log('申请加入招募:', id)
  // 这里可以添加申请逻辑
}

// 联系作者
const contactAuthor = (id) => {
  console.log('联系作者:', id)
  // 这里可以添加联系作者的逻辑
}

// 处理分页
const handlePageChange = (page) => {
  console.log('切换到第', page, '页')
  // 这里可以添加分页逻辑
}
</script>

<style scoped>
/* 页面容器样式 */
.companion-container {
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

/* 操作栏样式 */
.action-bar {
  margin-bottom: 30px;
}

/* 筛选区域样式 */
.filter-section {
  display: flex;
  align-items: center;
  margin-bottom: 30px;
  padding: 20px;
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}

/* 招募列表样式 */
.companion-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* 招募卡片样式 */
.companion-card {
  border-radius: 8px;
  overflow: hidden;
  transition: transform 0.3s;
}

.companion-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

/* 卡片头部样式 */
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 20px;
  background: #f5f7fa;
  border-bottom: 1px solid #eee;
}

/* 用户信息样式 */
.user-info {
  display: flex;
  align-items: center;
  gap: 10px;
}

.user-details {
  display: flex;
  flex-direction: column;
}

.username {
  font-weight: bold;
  color: #303133;
  font-size: 14px;
}

.user-level {
  color: #ff9f0f;
  font-size: 12px;
  display: flex;
  align-items: center;
  gap: 3px;
}

/* 发布元信息样式 */
.post-meta {
  display: flex;
  align-items: center;
  gap: 10px;
}

.post-date {
  color: #909399;
  font-size: 12px;
}

/* 卡片内容样式 */
.card-content {
  padding: 20px;
}

/* 旅行信息样式 */
.travel-info {
  display: flex;
  gap: 20px;
  margin-bottom: 15px;
  padding: 15px;
  background: #fafafa;
  border-radius: 8px;
}

.info-item {
  display: flex;
  align-items: center;
  gap: 5px;
  color: #606266;
  font-size: 14px;
}

.post-title {
  font-size: 18px;
  color: #303133;
  margin: 0 0 10px 0;
  font-weight: bold;
}

.post-description {
  color: #606266;
  line-height: 1.6;
  margin-bottom: 15px;
}

.post-tags {
  margin-bottom: 15px;
}

/* 卡片底部样式 */
.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 20px;
  background: #fafafa;
  border-top: 1px solid #eee;
}

/* 参与者信息样式 */
.participant-info {
  display: flex;
  align-items: center;
  gap: 10px;
}

.participant-count {
  color: #606266;
  font-size: 14px;
}

/* 分页样式 */
.pagination {
  display: flex;
  justify-content: center;
  margin-top: 30px;
}
</style>
