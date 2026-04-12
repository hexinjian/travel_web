/* 旅游同伴招募 API */
import request from './request'

// 获取招募列表
export function getPostList(params) {
  return request({
    url: '/companion/list',
    method: 'get',
    params
  })
}

// 发布招募
export function publishPost(data) {
  return request({
    url: '/companion/publish',
    method: 'post',
    data
  })
}

// 获取招募详情
export function getPostDetail(id) {
  return request({
    url: `/companion/${id}`,
    method: 'get'
  })
}

// 更新招募
export function updatePost(data) {
  return request({
    url: '/companion/update',
    method: 'put',
    data
  })
}

// 删除招募
export function deletePost(id) {
  return request({
    url: `/companion/${id}`,
    method: 'delete'
  })
}

// 申请加入
export function applyPost(id) {
  return request({
    url: `/companion/${id}/apply`,
    method: 'post'
  })
}

// 联系作者
export function contactAuthor(id) {
  return request({
    url: `/companion/${id}/contact`,
    method: 'post'
  })
}

// 获取用户招募统计
export function getPostStats() {
  return request({
    url: '/companion/stats',
    method: 'get'
  })
}
