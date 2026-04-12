/* API 请求配置文件 */
import axios from 'axios'

// 创建 axios 实例
const service = axios.create({
  // 基础 URL，会自动添加到所有请求的前面
  baseURL: '/api',
  // 请求超时时间
  timeout: 10000,
  // 请求头
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json'
  }
})

// 请求拦截器
service.interceptors.request.use(
  config => {
    // 在请求发送之前做一些处理
    // 例如：添加 token
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  error => {
    // 请求错误处理
    console.error('请求错误:', error)
    return Promise.reject(error)
  }
)

// 响应拦截器
service.interceptors.response.use(
  response => {
    // 对响应数据做些处理
    return response.data
  },
  error => {
    // 响应错误处理
    console.error('响应错误:', error)
    return Promise.reject(error)
  }
)

// 导出实例
export default service
