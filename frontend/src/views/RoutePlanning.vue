<template>
  <!-- 旅游路线规划页面 -->
  <div class="planning-container">
    <!-- 页面标题 -->
    <div class="page-header">
      <h2>旅游路线规划</h2>
      <p>为您定制专属的旅行路线</p>
    </div>

    <!-- 规划表单区域 -->
    <div class="planning-form">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="120px">
        <!-- 出行信息 -->
        <el-form-item label="出行时间" prop="travelDate">
          <el-date-picker
            v-model="form.travelDate"
            type="daterange"
            range-separator="至"
            start-placeholder="出发日期"
            end-placeholder="返回日期"
            value-format="YYYY-MM-DD"
          />
        </el-form-item>

        <el-form-item label="出行天数" prop="days">
          <el-slider
            v-model="form.days"
            :min="1"
            :max="30"
            :marks="{ 7: '7天', 14: '14天', 21: '21天' }"
          />
          <span class="days-value">{{ form.days }}天</span>
        </el-form-item>

        <!-- 人数和预算 -->
        <el-form-item label="出行人数" prop="people">
          <el-input-number
            v-model="form.people"
            :min="1"
            :max="100"
            :step="1"
          />
        </el-form-item>

        <el-form-item label="人均预算" prop="budget">
          <el-select
            v-model="form.budget"
            placeholder="请选择预算范围"
            style="width: 100%"
          >
            <el-option label="¥1000以内" value="1000" />
            <el-option label="¥1000-3000" value="3000" />
            <el-option label="¥3000-5000" value="5000" />
            <el-option label="¥5000-8000" value="8000" />
            <el-option label="¥8000以上" value="10000" />
          </el-select>
        </el-form-item>

        <!-- 兴趣偏好 -->
        <el-form-item label="兴趣偏好" prop="interests">
          <el-checkbox-group v-model="form.interests">
            <el-checkbox value="scenic">风景名胜</el-checkbox>
            <el-checkbox value="beach">海滨度假</el-checkbox>
            <el-checkbox value="culture">文化体验</el-checkbox>
            <el-checkbox value="food">美食探索</el-checkbox>
            <el-checkbox value="adventure">冒险体验</el-checkbox>
            <el-checkbox value="shopping">购物休闲</el-checkbox>
          </el-checkbox-group>
        </el-form-item>

        <!-- 出行方式 -->
        <el-form-item label="出行方式" prop="transport">
          <el-radio-group v-model="form.transport">
            <el-radio value="plane">飞机</el-radio>
            <el-radio value="train">高铁/火车</el-radio>
            <el-radio value="car">自驾</el-radio>
            <el-radio value="bus">大巴</el-radio>
          </el-radio-group>
        </el-form-item>

        <!-- 行程特色 -->
        <el-form-item label="行程特色" prop="style">
          <el-select
            v-model="form.style"
            multiple
            placeholder="请选择行程特色"
            style="width: 100%"
          >
            <el-option label="轻松休闲" value="relax" />
            <el-option label="深度体验" value="deep" />
            <el-option label="快速打卡" value="quick" />
            <el-option label="摄影之旅" value="photo" />
            <el-option label="亲子互动" value="family" />
          </el-select>
        </el-form-item>

        <!-- 提交按钮 -->
        <el-form-item>
          <el-button type="primary" @click="submitForm">生成路线</el-button>
          <el-button @click="resetForm">重置表单</el-button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 生成的路线展示 -->
    <div v-if="showResult" class="result-section">
      <h3>为您生成的旅行路线</h3>
      
      <!-- 路线概览 -->
      <el-card class="route-overview" shadow="hover">
        <div class="overview-header">
          <div class="overview-title">
            <h4>{{ resultRoute.title }}</h4>
            <span class="overview-meta">
              {{ resultRoute.days }}天{{ resultRoute.nights }}夜 | 
              {{ resultRoute.people }}人 | 
              预算: {{ resultRoute.budget }}
            </span>
          </div>
        </div>
        
        <!-- 每日行程 -->
        <div class="daily-itinerary">
          <div 
            v-for="(day, index) in resultRoute.itinerary" 
            :key="index"
            class="day-item"
          >
            <div class="day-header">
              <span class="day-number">D{{ index + 1 }}</span>
              <span class="day-title">{{ day.title }}</span>
            </div>
            
            <div class="day-content">
              <div class="time-segment" v-for="(segment, segIndex) in day.segments" :key="segIndex">
                <span class="time">{{ segment.time }}</span>
                <div class="segment-content">
                  <el-icon><Location /></el-icon>
                  <span>{{ segment.location }}</span>
                  <p class="segment-desc">{{ segment.description }}</p>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 预算明细 -->
        <div class="budget-details">
          <h4>预算明细</h4>
          <el-table :data="resultRoute.budgetItems" stripe style="width: 100%">
            <el-table-column prop="item" label="项目" width="150" />
            <el-table-column prop="cost" label="费用" width="120">
              <template #default="{ row }">
                <span>¥{{ row.cost }}</span>
              </template>
            </el-table-column>
            <el-table-column prop="description" label="说明" />
          </el-table>
          <div class="total-cost">
            <span>总预算:</span>
            <span class="total">¥{{ resultRoute.totalCost }}</span>
          </div>
        </div>

        <!-- 行前准备 -->
        <div class="preparation">
          <h4>行前准备</h4>
          <el-checkbox-group v-model="resultRoute.preparation">
            <el-checkbox 
              v-for="item in resultRoute.preparation" 
              :key="item" 
              :label="item" 
              disabled
            >
              {{ item }}
            </el-checkbox>
          </el-checkbox-group>
        </div>
      </el-card>

      <!-- 操作按钮 -->
      <div class="action-buttons">
        <el-button type="primary" @click="saveRoute">保存路线</el-button>
        <el-button type="success" @click="downloadRoute">下载PDF</el-button>
        <el-button @click="shareRoute">分享路线</el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { Location } from '@element-plus/icons-vue'

// 表单引用
const formRef = ref(null)

// 表单数据
const form = reactive({
  travelDate: [],
  days: 7,
  people: 2,
  budget: 3000,
  interests: [],
  transport: 'train',
  style: []
})

// 表单验证规则
const rules = {
  travelDate: [{ required: true, message: '请选择出行时间', trigger: 'change' }],
  people: [{ required: true, message: '请选择出行人数', trigger: 'change' }]
}

// 是否显示结果
const showResult = ref(false)

// 生成的路线数据
const resultRoute = ref({
  title: '桂林山水文化之旅',
  days: 7,
  nights: 6,
  people: 2,
  budget: '¥3000-5000',
  itinerary: [
    {
      title: '抵达桂林',
      segments: [
        {
          time: '08:00-10:00',
          location: '抵达桂林两江国际机场',
          description: '接机后前往酒店办理入住，稍作休息'
        },
        {
          time: '12:00-13:30',
          location: '正阳步行街',
          description: '品尝桂林特色小吃，如桂林米粉、田螺酿等'
        },
        {
          time: '14:30-17:30',
          location: '象鼻山公园',
          description: '游览桂林市徽象鼻山，欣赏漓江美景'
        },
        {
          time: '19:00-21:00',
          location: '两江四湖夜游',
          description: '乘船夜游两江四湖，欣赏桂林夜景'
        }
      ]
    },
    {
      title: '阳朔风光',
      segments: [
        {
          time: '08:00-09:30',
          location: '桂林→阳朔',
          description: '乘坐大巴前往阳朔，沿途欣赏漓江风光'
        },
        {
          time: '10:30-12:00',
          location: '遇龙河漂流',
          description: '体验遇龙河人工竹筏漂流，感受山水田园风光'
        },
        {
          time: '14:00-17:00',
          location: '十里画廊',
          description: '骑行十里画廊，欣赏沿途田园风光'
        },
        {
          time: '19:00-21:00',
          location: '西街',
          description: '逛阳朔西街，体验异国情调'
        }
      ]
    },
    {
      title: '龙脊梯田',
      segments: [
        {
          time: '08:00-10:00',
          location: '阳朔→龙脊梯田',
          description: '前往龙脊梯田，途经金坑大寨'
        },
        {
          time: '10:30-15:00',
          location: '金坑大寨',
          description: '登高俯瞰壮观的梯田景观，拍摄日出'
        },
        {
          time: '16:00-18:00',
          location: '平安寨',
          description: '参观壮族村寨，了解当地民俗文化'
        }
      ]
    }
  ],
  budgetItems: [
    { item: '交通费', cost: 1200, description: '往返机票/高铁票' },
    { item: '住宿费', cost: 1500, description: '6晚酒店住宿' },
    { item: '餐饮费', cost: 800, description: '每日三餐及特色美食' },
    { item: '门票费', cost: 600, description: '各景点门票' },
    { item: '其他费用', cost: 400, description: '购物、纪念品等' }
  ],
  totalCost: 4500,
  preparation: ['身份证/护照', '防晒用品', '舒适鞋子', '雨具', '常用药品']
})

// 提交表单
const submitForm = () => {
  formRef.value.validate((valid) => {
    if (valid) {
      showResult.value = true
      console.log('表单数据:', form)
    } else {
      console.log('表单验证失败')
    }
  })
}

// 重置表单
const resetForm = () => {
  formRef.value.resetFields()
  showResult.value = false
}

// 保存路线
const saveRoute = () => {
  console.log('保存路线:', resultRoute.value)
  // 这里可以添加保存到数据库的逻辑
}

// 下载路线
const downloadRoute = () => {
  console.log('下载路线PDF')
  // 这里可以添加下载PDF的逻辑
}

// 分享路线
const shareRoute = () => {
  console.log('分享路线')
  // 这里可以添加分享功能的逻辑
}
</script>

<style scoped>
/* 页面容器样式 */
.planning-container {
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

/* 表单区域样式 */
.planning-form {
  background: white;
  padding: 30px;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
  margin-bottom: 30px;
}

/* 天数值样式 */
.days-value {
  display: block;
  text-align: center;
  margin-top: 10px;
  color: #409eff;
  font-weight: bold;
}

/* 结果区域样式 */
.result-section {
  animation: fadeIn 0.5s;
}

.result-section h3 {
  font-size: 20px;
  color: #303133;
  margin-bottom: 20px;
}

/* 路线概览样式 */
.route-overview {
  margin-bottom: 20px;
}

.overview-header {
  border-bottom: 1px solid #eee;
  padding-bottom: 20px;
  margin-bottom: 20px;
}

.overview-title h4 {
  font-size: 18px;
  color: #303133;
  margin: 0 0 10px 0;
}

.overview-meta {
  color: #909399;
  font-size: 14px;
}

/* 每日行程样式 */
.daily-itinerary {
  margin-bottom: 20px;
}

.day-item {
  margin-bottom: 20px;
  border: 1px solid #eee;
  border-radius: 8px;
  overflow: hidden;
}

.day-header {
  background: #f5f7fa;
  padding: 15px 20px;
  display: flex;
  align-items: center;
  border-bottom: 1px solid #eee;
}

.day-number {
  background: #409eff;
  color: white;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  margin-right: 15px;
}

.day-title {
  font-size: 16px;
  color: #303133;
  font-weight: bold;
}

/* 时间段样式 */
.time-segment {
  display: flex;
  padding: 15px 20px;
  border-bottom: 1px solid #eee;
}

.time {
  min-width: 100px;
  color: #909399;
  font-weight: bold;
  padding-right: 20px;
}

.segment-content {
  flex: 1;
  display: flex;
  align-items: flex-start;
  gap: 10px;
}

.segment-content el-icon {
  color: #409eff;
  margin-top: 5px;
}

.segment-content span {
  color: #303133;
  font-weight: bold;
}

.segment-desc {
  color: #606266;
  margin-top: 5px;
  font-size: 14px;
}

/* 预算明细样式 */
.budget-details {
  margin-top: 20px;
  padding-top: 20px;
  border-top: 1px solid #eee;
}

.budget-details h4 {
  font-size: 16px;
  color: #303133;
  margin-bottom: 15px;
}

.total-cost {
  text-align: right;
  margin-top: 15px;
  font-size: 18px;
  font-weight: bold;
}

.total-cost span:first-child {
  color: #606266;
}

.total {
  color: #f56c6c;
  font-size: 24px;
  margin-left: 10px;
}

/* 行前准备样式 */
.preparation {
  margin-top: 20px;
  padding-top: 20px;
  border-top: 1px solid #eee;
}

.preparation h4 {
  font-size: 16px;
  color: #303133;
  margin-bottom: 15px;
}

/* 操作按钮样式 */
.action-buttons {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

/* 动画效果 */
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
