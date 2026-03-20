import { defineStore } from 'pinia'
import { ref } from 'vue'
import agentService from '@/services/agentService'

export const useAgentsStore = defineStore('agents', () => {
  const agents = ref([])
  const total = ref(0)
  const loading = ref(false)
  const error = ref(null)

  async function fetchAgents(params = {}) {
    loading.value = true
    error.value = null
    try {
      const data = await agentService.list(params)
      agents.value = data.agents
      total.value = data.total
    } catch (e) {
      error.value = e.message
    } finally {
      loading.value = false
    }
  }

  async function createAgent(payload) {
    const data = await agentService.create(payload)
    agents.value.unshift(data.agent)
    total.value += 1
    return data.agent
  }

  async function updateAgent(id, payload) {
    const data = await agentService.update(id, payload)
    const idx = agents.value.findIndex((a) => a.id === id)
    if (idx !== -1) agents.value[idx] = data.agent
    return data.agent
  }

  async function deleteAgent(id) {
    await agentService.remove(id)
    agents.value = agents.value.filter((a) => a.id !== id)
    total.value -= 1
  }

  return { agents, total, loading, error, fetchAgents, createAgent, updateAgent, deleteAgent }
})
