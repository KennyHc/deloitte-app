import { defineStore } from 'pinia'
import { ref } from 'vue'
import logService from '@/services/logService'

export const useLogsStore = defineStore('logs', () => {
  const logs = ref([])
  const total = ref(0)
  const loading = ref(false)
  const error = ref(null)

  async function fetchLogs(params = {}) {
    loading.value = true
    error.value = null
    try {
      const data = await logService.list(params)
      logs.value = data.logs
      total.value = data.total
    } catch (e) {
      error.value = e.message
    } finally {
      loading.value = false
    }
  }

  return { logs, total, loading, error, fetchLogs }
})
