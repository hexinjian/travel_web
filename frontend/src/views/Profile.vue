<template>
  <!-- 个人主页 -->
  <div class="profile-container">
    <!-- 页面标题 -->
    <div class="page-header">
      <h2>个人主页</h2>
      <p>管理您的个人信息和旅行记录</p>
    </div>

    <!-- 加载状态 -->
    <div v-if="loading" class="loading-container">
      <div class="loading-text">加载中...</div>
    </div>

    <!-- 用户信息卡片 -->
    <el-card v-else class="user-card" shadow="hover">
      <div v-if="user" class="user-info">
        <img :src="user.avatar" alt="头像" class="user-avatar" />
        <div class="user-basic-info">
          <h3 class="user-name">{{ user.name }}</h3>
          <div class="user-level">
            <el-icon><Trophy /></el-icon>
            <span>等级: {{ user.level }}</span>
          </div>
        </div>
        <div class="user-stats">
          <div class="stat-item">
            <span class="stat-value">{{ user.trips }}</span>
            <span class="stat-label">行程</span>
          </div>
          <div class="stat-item">
            <span class="stat-value">{{ user.diaries }}</span>
            <span class="stat-label">日记</span>
          </div>
          <div class="stat-item">
            <span class="stat-value">{{ user.followers }}</span>
            <span class="stat-label">粉丝</span>
          </div>
          <div class="stat-item">
            <span class="stat-value">{{ user.following }}</span>
            <span class="stat-label">关注</span>
          </div>
        </div>
      </div>

      <!-- 用户详情 -->
      <div v-if="user" class="user-details">
        <div class="detail-item">
          <el-icon><Message /></el-icon>
          <span>{{ user.email }}</span>
        </div>
        <div class="detail-item">
          <el-icon><Phone /></el-icon>
          <span>{{ user.phone }}</span>
        </div>
        <div class="detail-item">
          <el-icon><Location /></el-icon>
          <span>{{ user.location }}</span>
        </div>
        <div class="detail-item">
          <el-icon><Calendar /></el-icon>
          <span>注册时间: {{ user.registerDate }}</span>
        </div>
      </div>

      <!-- 个人简介 -->
      <div v-if="user" class="user-bio">
        <h4>个人简介</h4>
        <p>{{ user.bio }}</p>
      </div>

      <!-- 操作按钮 -->
      <div v-if="user" class="action-buttons">
        <el-button type="primary" @click="editProfile">编辑资料</el-button>
        <el-button @click="showChangePasswordDialog = true">
          <el-icon><Lock /></el-icon>
          修改密码
        </el-button>
        <el-button @click="showUploadAvatarDialog = true">
          <el-icon><Upload /></el-icon>
          修改头像
        </el-button>
      </div>
    </el-card>

    <!-- 用户内容标签页 -->
    <el-card class="user-content" shadow="hover">
      <el-tabs v-model="activeTab">
        <!-- 行程标签页 -->
        <el-tab-pane name="trips">
          <template #label>
            <span>
              <el-icon><MapLocation /></el-icon>
              我的行程
            </span>
          </template>
          <div v-if="user" class="trips-list">
            <div 
              v-for="trip in user.tripsList" 
              :key="trip.id"
              class="trip-item"
            >
              <div class="trip-header">
                <div class="trip-title">{{ trip.destination }}</div>
                <div class="trip-date">{{ trip.date }}</div>
              </div>
              <div class="trip-meta">
                <span>{{ trip.days }}天</span>
                <span>{{ trip.budget }}</span>
                <span>{{ trip.companions }}人同行</span>
              </div>
              <div class="trip-actions">
                <el-button type="primary" size="small" @click="viewTrip(trip.id)">查看</el-button>
                <el-button size="small" @click="editTrip(trip.id)">编辑</el-button>
                <el-button type="danger" size="small" @click="deleteTrip(trip.id)">删除</el-button>
              </div>
            </div>
          </div>
        </el-tab-pane>

        <!-- 日记标签页 -->
        <el-tab-pane name="diaries">
          <template #label>
            <span>
              <el-icon><Notebook /></el-icon>
              我的日记
            </span>
          </template>
          <div v-if="user" class="diaries-list">
            <div 
              v-for="diary in user.diariesList" 
              :key="diary.id"
              class="diary-item"
            >
              <div class="diary-header">
                <div class="diary-title">{{ diary.title }}</div>
                <div class="diary-date">{{ diary.date }}</div>
              </div>
              <div class="diary-content">
                <p>{{ diary.summary }}</p>
                <div class="diary-stats">
                  <span>
                    <el-icon><Star /></el-icon>
                    {{ diary.likes }}
                  </span>
                  <span>
                    <el-icon><ChatLineRound /></el-icon>
                    {{ diary.comments }}
                  </span>
                </div>
              </div>
              <div class="diary-footer">
                <el-button type="primary" size="small" @click="viewDiary(diary.id)">查看全文</el-button>
                <el-button size="small" @click="editDiary(diary.id)">编辑</el-button>
                <el-button type="danger" size="small" @click="deleteDiary(diary.id)">删除</el-button>
              </div>
            </div>
          </div>
        </el-tab-pane>

        <!-- 收藏标签页 -->
        <el-tab-pane name="favorites">
          <template #label>
            <span>
              <el-icon><Star /></el-icon>
              我的收藏
            </span>
          </template>
          <div v-if="user" class="favorites-list">
            <div 
              v-for="item in user.favoritesList" 
              :key="item.id"
              class="favorite-item"
            >
              <img :src="item.image" alt="收藏" class="favorite-image" />
              <div class="favorite-info">
                <div class="favorite-title">{{ item.title }}</div>
                <div class="favorite-meta">
                  <span>{{ item.category }}</span>
                  <span>{{ item.date }}</span>
                </div>
              </div>
              <el-button type="danger" size="small" @click="removeFavorite(item.id)">取消收藏</el-button>
            </div>
          </div>
        </el-tab-pane>
      </el-tabs>
    </el-card>

    <!-- 编辑资料对话框 -->
    <el-dialog
      v-model="showEditDialog"
      title="编辑资料"
      width="500px"
    >
      <el-form v-if="user" :model="editForm" label-width="100px">
        <el-form-item label="用户名">
          <el-input v-model="editForm.name" />
        </el-form-item>
        <el-form-item label="邮箱">
          <el-input v-model="editForm.email" />
        </el-form-item>
        <el-form-item label="电话">
          <el-input v-model="editForm.phone" />
        </el-form-item>
        <el-form-item label="所在地">
          <el-input v-model="editForm.location" />
        </el-form-item>
        <el-form-item label="个人简介">
          <el-input
            v-model="editForm.bio"
            type="textarea"
            :rows="4"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showEditDialog = false">取消</el-button>
        <el-button v-if="user" type="primary" @click="saveProfile">保存</el-button>
      </template>
    </el-dialog>

    <!-- 修改密码对话框 -->
    <el-dialog
      v-model="showChangePasswordDialog"
      title="修改密码"
      width="400px"
    >
      <el-form :model="passwordForm" label-width="80px">
        <el-form-item label="原密码">
          <el-input
            v-model="passwordForm.oldPassword"
            type="password"
            show-password
          />
        </el-form-item>
        <el-form-item label="新密码">
          <el-input
            v-model="passwordForm.newPassword"
            type="password"
            show-password
          />
        </el-form-item>
        <el-form-item label="确认密码">
          <el-input
            v-model="passwordForm.confirmPassword"
            type="password"
            show-password
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showChangePasswordDialog = false">取消</el-button>
        <el-button type="primary" @click="handlePasswordSubmit">确定</el-button>
      </template>
    </el-dialog>

    <!-- 修改头像对话框 -->
    <el-dialog
      v-model="showUploadAvatarDialog"
      title="修改头像"
      width="400px"
    >
      <div class="avatar-upload-container">
        <div class="avatar-preview" @click="fileInput?.click()" style="cursor: pointer">
          <img 
            v-if="user?.avatar" 
            :src="user.avatar" 
            alt="头像预览" 
            class="preview-avatar"
          />
          <div v-else class="avatar-placeholder">
            <el-icon><User /></el-icon>
            <span>点击选择头像</span>
          </div>
        </div>
        <input
          type="file"
          accept="image/*"
          @change="handleAvatarSelect"
          style="display: none"
          ref="fileInput"
        />
        <el-button type="primary" size="small" @click="fileInput?.click()">
          <el-icon><Plus /></el-icon>
          选择头像
        </el-button>
        <div v-if="avatarFile" class="file-info">
          <span>{{ avatarFile.name }}</span>
        </div>
      </div>
      <template #footer>
        <el-button @click="showUploadAvatarDialog = false">取消</el-button>
        <el-button type="primary" @click="handleAvatarUpload" :disabled="!avatarFile">上传</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import {
  Trophy,
  Message,
  Phone,
  Location,
  Calendar,
  Star,
  ChatLineRound,
  MapLocation,
  Notebook,
  Upload,
  Lock,
  User,
  Plus
} from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getUserProfile, updateUserProfile, getUserTrips, getUserDiaries, getUserFavorites, uploadAvatar } from '@/api/profile'
import { getUserInfo } from '@/api/user'
import { config } from '@/config'

const router = useRouter()

const activeTab = ref('trips')
const user = ref(null)
const loading = ref(true)
const showEditDialog = ref(false)
const showChangePasswordDialog = ref(false)
const showUploadAvatarDialog = ref(false)
const editForm = reactive({
  name: '',
  email: '',
  phone: '',
  location: '',
  bio: ''
})
const passwordForm = reactive({
  oldPassword: '',
  newPassword: '',
  confirmPassword: ''
})
const avatarFile = ref(null)
const fileInput = ref(null)

const loadUserProfile = async () => {
  try {
    loading.value = true
    const profileResponse = await getUserProfile()
    
    if (profileResponse.code === 200) {
      const profileData = profileResponse.data
      
      const userInfoResponse = await getUserInfo()
      if (userInfoResponse.code === 200) {
        const userData = userInfoResponse.data
        
        user.value = {
          id: profileData.id || userData.id,
          name: profileData.username || userData.username || '',
          avatar: profileData.avatar || userData.avatar || 'https://placehold.co/100x100/409eff/ffffff?text=旅',
          level: 5,
          email: profileData.email || userData.email || '',
          phone: profileData.phone || userData.phone || '',
          location: profileData.location || userData.location || '',
          registerDate: profileData.created_at || userData.created_at || '',
          bio: profileData.bio || userData.bio || '',
          trips: profileData.tripsCount || 0,
          diaries: profileData.diariesCount || 0,
          followers: profileData.followersCount || 0,
          following: profileData.followingCount || 0,
          tripsList: [],
          diariesList: [],
          favoritesList: []
        }
        
        console.log('用户头像 URL:', user.value.avatar)
        
        if (user.value.avatar && !user.value.avatar.startsWith('http')) {
          user.value.avatar = config.backendUrl + user.value.avatar
        }
        
        console.log('修复后的头像 URL:', user.value.avatar)
        
        const tripsResponse = await getUserTrips()
        if (tripsResponse.code === 200) {
          user.value.tripsList = tripsResponse.data || []
          user.value.trips = user.value.tripsList.length
        }
        
        const diariesResponse = await getUserDiaries()
        if (diariesResponse.code === 200) {
          user.value.diariesList = diariesResponse.data || []
          user.value.diaries = user.value.diariesList.length
        }
        
        const favoritesResponse = await getUserFavorites()
        if (favoritesResponse.code === 200) {
          user.value.favoritesList = favoritesResponse.data || []
        }
      }
    }
  } catch (error) {
    console.error('加载用户资料失败:', error)
    ElMessage.error('加载用户资料失败')
  } finally {
    loading.value = false
  }
}

const editProfile = () => {
  if (!user.value) return
  editForm.name = user.value.name
  editForm.email = user.value.email
  editForm.phone = user.value.phone
  editForm.location = user.value.location
  editForm.bio = user.value.bio
  showEditDialog.value = true
}

const saveProfile = async () => {
  if (!user.value) return
  try {
    await updateUserProfile({
      id: user.value.id,
      username: editForm.name,
      email: editForm.email,
      phone: editForm.phone,
      location: editForm.location,
      bio: editForm.bio
    })
    user.value.name = editForm.name
    user.value.email = editForm.email
    user.value.phone = editForm.phone
    user.value.location = editForm.location
    user.value.bio = editForm.bio
    showEditDialog.value = false
    ElMessage.success('资料保存成功')
    await loadUserProfile()
  } catch (error) {
    ElMessage.error('保存失败')
  }
}

const changePassword = () => {
  showChangePasswordDialog.value = true
}

const handlePasswordSubmit = async () => {
  if (!passwordForm.oldPassword || !passwordForm.newPassword || !passwordForm.confirmPassword) {
    ElMessage.warning('请填写所有密码字段')
    return
  }
  
  if (passwordForm.newPassword !== passwordForm.confirmPassword) {
    ElMessage.warning('两次输入的新密码不一致')
    return
  }
  
  try {
    const { changePassword: apiChangePassword } = await import('@/api/profile')
    await apiChangePassword({
      old_password: passwordForm.oldPassword,
      new_password: passwordForm.newPassword
    })
    showChangePasswordDialog.value = false
    passwordForm.oldPassword = ''
    passwordForm.newPassword = ''
    passwordForm.confirmPassword = ''
    ElMessage.success('密码修改成功')
  } catch (error) {
    ElMessage.error(error.response?.data?.message || '密码修改失败')
  }
}

const handleAvatarSelect = (event) => {
  const file = event.target.files[0]
  if (file) {
    avatarFile.value = file
    const reader = new FileReader()
    reader.onload = (e) => {
      if (user.value) {
        user.value.avatar = e.target.result
      }
    }
    reader.readAsDataURL(file)
  }
}

const handleAvatarUpload = async () => {
  if (!avatarFile.value) {
    ElMessage.warning('请先选择头像文件')
    return
  }
  
  try {
    const formData = new FormData()
    formData.append('avatar', avatarFile.value)
    
    const response = await uploadAvatar(formData)
    
    if (response.code === 200 && response.data?.avatar) {
      if (user.value) {
        user.value.avatar = response.data.avatar
      }
    }
    
    showUploadAvatarDialog.value = false
    avatarFile.value = null
    fileInput.value.value = ''
    ElMessage.success('头像上传成功')
    await loadUserProfile()
  } catch (error) {
    ElMessage.error(error.response?.data?.message || '头像上传失败')
  }
}

const viewTrip = (id) => {
  console.log('查看行程:', id)
}

const editTrip = (id) => {
  console.log('编辑行程:', id)
}

const deleteTrip = (id) => {
  ElMessageBox.confirm('确定要删除这个行程吗？', '提示', {
    type: 'warning'
  }).then(() => {
    user.value.tripsList = user.value.tripsList.filter(t => t.id !== id)
    user.value.trips--
    ElMessage.success('删除成功')
  }).catch(() => {})
}

const viewDiary = (id) => {
  console.log('查看日记:', id)
}

const editDiary = (id) => {
  console.log('编辑日记:', id)
}

const deleteDiary = (id) => {
  ElMessageBox.confirm('确定要删除这篇日记吗？', '提示', {
    type: 'warning'
  }).then(() => {
    user.value.diariesList = user.value.diariesList.filter(d => d.id !== id)
    user.value.diaries--
    ElMessage.success('删除成功')
  }).catch(() => {})
}

const removeFavorite = (id) => {
  ElMessageBox.confirm('确定要取消收藏吗？', '提示', {
    type: 'warning'
  }).then(() => {
    user.value.favoritesList = user.value.favoritesList.filter(f => f.id !== id)
    ElMessage.success('已取消收藏')
  }).catch(() => {})
}

onMounted(() => {
  loadUserProfile()
})
</script>

<style scoped>
/* 页面容器样式 */
.profile-container {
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

/* 用户卡片样式 */
.user-card {
  margin-bottom: 20px;
}

/* 用户信息样式 */
.user-info {
  display: flex;
  align-items: center;
  gap: 20px;
  padding-bottom: 20px;
}

/* 用户基本信息样式 */
.user-basic-info {
  flex: 1;
}

.user-name {
  font-size: 20px;
  font-weight: 600;
  color: #303133;
  margin: 0 0 8px 0;
}

.user-level {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 14px;
  color: #606266;
}

/* 用户统计数据样式 */
.user-stats {
  display: flex;
  gap: 20px;
  padding: 15px 0;
  border-top: 1px solid #ebeef5;
  border-bottom: 1px solid #ebeef5;
}

.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.stat-value {
  font-size: 20px;
  font-weight: 600;
  color: #409eff;
}

.stat-label {
  font-size: 13px;
  color: #909399;
}

/* 用户详情样式 */
.user-details {
  display: flex;
  flex-direction: column;
  gap: 12px;
  padding: 15px 0;
  border-bottom: 1px solid #ebeef5;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 14px;
  color: #606266;
}

/* 用户简介样式 */
.user-bio {
  padding: 15px 0;
  border-bottom: 1px solid #ebeef5;
}

.user-bio h4 {
  font-size: 16px;
  color: #303133;
  margin: 0 0 8px 0;
}

.user-bio p {
  font-size: 14px;
  color: #606266;
  margin: 0;
  line-height: 1.6;
}

/* 操作按钮样式 */
.action-buttons {
  display: flex;
  gap: 10px;
  padding-top: 15px;
}

/* 用户内容卡片样式 */
.user-content {
  margin-bottom: 20px;
}

/* 标签页内容样式 */
.trips-list,
.diaries-list,
.favorites-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

/* 行程项样式 */
.trip-item {
  padding: 15px;
  border: 1px solid #ebeef5;
  border-radius: 8px;
  transition: all 0.3s;
}

.trip-item:hover {
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}

.trip-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 12px;
}

.trip-title {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
}

.trip-date {
  font-size: 13px;
  color: #909399;
}

.trip-meta {
  display: flex;
  gap: 15px;
  font-size: 13px;
  color: #606266;
  margin-bottom: 12px;
}

.trip-actions {
  display: flex;
  gap: 8px;
}

/* 日记项样式 */
.diary-item {
  padding: 15px;
  border: 1px solid #ebeef5;
  border-radius: 8px;
  transition: all 0.3s;
}

.diary-item:hover {
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}

.diary-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 10px;
}

.diary-title {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
}

.diary-date {
  font-size: 13px;
  color: #909399;
}

.diary-content {
  font-size: 14px;
  color: #606266;
  line-height: 1.6;
  margin-bottom: 12px;
}

.diary-content p {
  margin: 0 0 10px 0;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.diary-stats {
  display: flex;
  gap: 15px;
  font-size: 13px;
  color: #909399;
}

.diary-footer {
  display: flex;
  justify-content: flex-end;
  gap: 8px;
}

/* 收藏项样式 */
.favorite-item {
  display: flex;
  gap: 15px;
  padding: 15px;
  border: 1px solid #ebeef5;
  border-radius: 8px;
  transition: all 0.3s;
}

.favorite-item:hover {
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
}

.favorite-image {
  width: 100px;
  height: 75px;
  object-fit: cover;
  border-radius: 6px;
}

.favorite-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.favorite-title {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
  margin-bottom: 6px;
}

.favorite-meta {
  display: flex;
  gap: 15px;
  font-size: 13px;
  color: #909399;
}

/* 对话框样式 */
:deep(.el-dialog) {
  border-radius: 8px;
}

:deep(.el-dialog__header) {
  padding: 20px 20px 10px;
}

:deep(.el-dialog__body) {
  padding: 20px;
}

:deep(.el-dialog__footer) {
  padding: 10px 20px 20px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .user-info {
    flex-direction: column;
    text-align: center;
  }

  .user-stats {
    flex-wrap: wrap;
    justify-content: space-around;
  }

  .trip-header,
  .diary-header {
    flex-direction: column;
    gap: 8px;
  }

  .trip-meta,
  .diary-stats {
    flex-wrap: wrap;
  }

  .favorite-item {
    flex-direction: column;
  }

  .favorite-image {
    width: 100%;
    height: 200px;
  }
}

/* 加载容器样式 */
.loading-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 500px;
}

.loading-text {
  font-size: 18px;
  color: #909399;
}

/* 头像上传容器样式 */
.avatar-upload-container {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 20px;
  padding: 20px 0;
}

.avatar-preview {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  overflow: hidden;
  border: 2px solid #e4e7ed;
}

.preview-avatar {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.avatar-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  background-color: #f5f7fa;
  color: #909399;
}

.avatar-placeholder .el-icon {
  font-size: 40px;
  margin-bottom: 8px;
}

.file-info {
  font-size: 14px;
  color: #606266;
}

.avatar-preview:hover {
  border-color: #409eff;
}

/* 头像样式 */
.user-avatar {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  object-fit: cover;
  border: 3px solid #409eff;
}
</style>