import request from './request'

export function getEnrollments(params) {
  return request({
    url: '/enrollments/',
    method: 'get',
    params
  })
}

export function getEnrollment(id) {
  return request({
    url: `/enrollments/${id}`,
    method: 'get'
  })
}

export function createEnrollment(data) {
  return request({
    url: '/enrollments/',
    method: 'post',
    data
  })
}

export function updateEnrollment(id, data) {
  return request({
    url: `/enrollments/${id}`,
    method: 'put',
    data
  })
}

export function deleteEnrollment(id) {
  return request({
    url: `/enrollments/${id}`,
    method: 'delete'
  })
}

export function uploadHealthDeclaration(id, file) {
  const formData = new FormData()
  formData.append('file', file)
  return request({
    url: `/enrollments/${id}/upload-health-declaration`,
    method: 'post',
    data: formData,
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}
