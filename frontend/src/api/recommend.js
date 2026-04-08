/* 旅游推荐 API */
import request from './request'

// 获取推荐列表
export function getRecommendList(params) {
  return request({
    url: '/recommend/list',
    method: 'get',
    params
  })
}

// 获取推荐详情
export function getRecommendDetail(id) {
  return request({
    url: `/recommend/${id}`,
    method: 'get'
  })
}

// 搜索推荐
export function searchRecommend(keyword) {
  return request({
    url: '/recommend/search',
    method: 'get',
    params: { keyword }
  })
}

// 获取热门目的地
export function getHotDestinations() {
  return request({
    url: '/recommend/hot',
    method: 'get'
  })
}

// 获取主题推荐
export function getThemeRecommend() {
  return request({
    url: '/recommend/theme',
    method: 'get'
  })
}
