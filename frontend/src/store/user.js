import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useUserStore = defineStore('user', () => {
  const user = ref(null)
  const token = ref(localStorage.getItem('token') || '')

  const isAuthenticated = computed(() => !!token.value && !!user.value)

  const setUsername = (username) => {
    if (user.value) {
      user.value.username = username
    }
  }

  const setUserInfo = (userInfo) => {
    user.value = userInfo
  }

  const setToken = (newToken) => {
    token.value = newToken
    localStorage.setItem('token', newToken)
  }

  const login = (userInfo, newToken) => {
    user.value = userInfo
    token.value = newToken
    localStorage.setItem('token', newToken)
  }

  const logout = () => {
    user.value = null
    token.value = ''
    localStorage.removeItem('token')
    localStorage.removeItem('user')
  }

  const loadUserInfo = () => {
    const storedUser = localStorage.getItem('user')
    if (storedUser) {
      user.value = JSON.parse(storedUser)
    }
  }

  return {
    user,
    token,
    isAuthenticated,
    setUsername,
    setUserInfo,
    setToken,
    login,
    logout,
    loadUserInfo
  }
})
