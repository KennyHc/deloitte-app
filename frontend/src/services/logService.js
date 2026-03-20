import http from './http'

export default {
  async list(params = {}) {
    const res = await http.get('/api/logs', { params })
    return res.data.data
  },
  async get(id) {
    const res = await http.get(`/api/logs/${id}`)
    return res.data.data
  },
}
