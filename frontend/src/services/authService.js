import http from './http'

export default {
  async login(email, password) {
    const res = await http.post('/auth/login', { email, password })
    return res.data.data
  },
  async register(email, password) {
    const res = await http.post('/auth/register', { email, password })
    return res.data.data
  },
  async me() {
    const res = await http.get('/auth/me')
    return res.data.data
  },
}
