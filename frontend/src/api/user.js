/* 用户 API */
import request from './request'

// 获取用户信息
export function getUserInfo() {
  return request({
    url: '/users/profile',
    method: 'get'
  })
}

// 更新用户信息
export function updateUserInfo(data) {
  return request({
    url: '/users/' + data.id,
    method: 'put',
    data
  })
}

// 修改密码
export function changePassword(data) {
  return request({
    url: '/users/change-password',
    method: 'post',
    data
  })
}

// 上传头像
export function uploadAvatar(data) {
  return request({
    url: '/users/avatar',
    method: 'post',
    data,
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}

// 获取用户旅行统计
export function getUserStats() {
  return request({
    url: '/users/stats',
    method: 'get'
  })
}

// 登录
export function login(data) {
  return request({
    url: '/users/login',
    method: 'post',
    data
  })
}

// 注册
export function register(data) {
  return request({
    url: '/users/register',
    method: 'post',
    data
  })
}

// 登出
export function logout() {
  return request({
    url: '/users/logout',
    method: 'post'
  })
}
