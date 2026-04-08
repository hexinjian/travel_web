/* 个人主页 API */
import request from './request'

// 获取用户个人主页信息
export function getUserProfile() {
  return request({
    url: '/users/profile',
    method: 'get'
  })
}

// 更新用户个人资料
export function updateUserProfile(data) {
  return request({
    url: '/users/' + data.id,
    method: 'put',
    data
  })
}

// 获取用户行程列表
export function getUserTrips() {
  return request({
    url: '/users/trips',
    method: 'get'
  })
}

// 获取用户日记列表
export function getUserDiaries() {
  return request({
    url: '/users/diaries',
    method: 'get'
  })
}

// 获取用户收藏列表
export function getUserFavorites() {
  return request({
    url: '/users/favorites',
    method: 'get'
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
