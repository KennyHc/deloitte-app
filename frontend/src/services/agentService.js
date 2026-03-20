import http from './http'

export default {
  async list(params = {}) {
    const res = await http.get('/api/agents', { params })
    return res.data.data
  },
  async get(id) {
    const res = await http.get(`/api/agents/${id}`)
    return res.data.data
  },
  async create(payload) {
    const res = await http.post('/api/agents', payload)
    return res.data.data
  },
  async update(id, payload) {
    const res = await http.patch(`/api/agents/${id}`, payload)
    return res.data.data
  },
  async remove(id) {
    const res = await http.delete(`/api/agents/${id}`)
    return res.data.data
  },
}
