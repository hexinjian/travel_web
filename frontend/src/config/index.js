export default {
  api: {
    baseURL: '/api',
    timeout: 10000
  },
  jwt: {
    secretKey: 'your-secret-key-change-in-production',
    expiresIn: '7d'
  },
  server: {
    url: 'http://localhost:5001'
  }
}
