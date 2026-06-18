import request from './request'

export function getCamps(params) {
  return request({
    url: '/camps/',
    method: 'get',
    params
  })
}

export function getCamp(id) {
  return request({
    url: `/camps/${id}`,
    method: 'get'
  })
}

export function createCamp(data) {
  return request({
    url: '/camps/',
    method: 'post',
    data
  })
}

export function updateCamp(id, data) {
  return request({
    url: `/camps/${id}`,
    method: 'put',
    data
  })
}

export function deleteCamp(id) {
  return request({
    url: `/camps/${id}`,
    method: 'delete'
  })
}
