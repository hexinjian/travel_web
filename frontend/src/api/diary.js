/* 旅行日记 API */
import request from './request'

// 获取日记列表
export function getDiaryList(params) {
  return request({
    url: '/diary/list',
    method: 'get',
    params
  })
}

// 发布日记
export function publishDiary(data) {
  return request({
    url: '/diary/publish',
    method: 'post',
    data
  })
}

// 获取日记详情
export function getDiaryDetail(id) {
  return request({
    url: `/diary/${id}`,
    method: 'get'
  })
}

// 更新日记
export function updateDiary(data) {
  return request({
    url: '/diary/update',
    method: 'put',
    data
  })
}

// 删除日记
export function deleteDiary(id) {
  return request({
    url: `/diary/${id}`,
    method: 'delete'
  })
}

// 点赞日记
export function likeDiary(id) {
  return request({
    url: `/diary/${id}/like`,
    method: 'post'
  })
}

// 评论日记
export function commentDiary(data) {
  return request({
    url: '/diary/comment',
    method: 'post',
    data
  })
}

// 分享日记
export function shareDiary(id) {
  return request({
    url: `/diary/${id}/share`,
    method: 'post'
  })
}

// 获取用户日记统计
export function getDiaryStats() {
  return request({
    url: '/diary/stats',
    method: 'get'
  })
}
