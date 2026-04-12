/* 前端配置文件 */
export const config = {
  // 后端 API 地址
  backendUrl: import.meta.env.VITE_BACKEND_URL || 'http://localhost:5001',
  // API 前缀
  apiPrefix: '/api'
}
