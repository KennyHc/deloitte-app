import http from './http'

export default {
  async list() {
    const res = await http.get('/api/keys')
    return res.data.data
  },
  async create(name) {
    const res = await http.post('/api/keys', { name })
    return res.data.data
  },
  async remove(id) {
    const res = await http.delete(`/api/keys/${id}`)
    return res.data.data
  },
}
