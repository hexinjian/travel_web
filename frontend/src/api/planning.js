/* 路线规划 API */
import request from './request'

// 生成路线
export function generateRoute(data) {
  return request({
    url: '/planning/generate',
    method: 'post',
    data
  })
}

// 保存路线
export function saveRoute(data) {
  return request({
    url: '/planning/save',
    method: 'post',
    data
  })
}

// 获取用户路线列表
export function getRouteList() {
  return request({
    url: '/planning/list',
    method: 'get'
  })
}

// 获取路线详情
export function getRouteDetail(id) {
  return request({
    url: `/planning/${id}`,
    method: 'get'
  })
}

// 删除路线
export function deleteRoute(id) {
  return request({
    url: `/planning/${id}`,
    method: 'delete'
  })
}

// 下载路线 PDF
export function downloadRoutePDF(id) {
  return request({
    url: `/planning/${id}/pdf`,
    method: 'get',
    responseType: 'blob'
  })
}
