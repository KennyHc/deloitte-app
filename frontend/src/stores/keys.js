import { defineStore } from 'pinia'
import { ref } from 'vue'
import keyService from '@/services/keyService'

export const useKeysStore = defineStore('keys', () => {
  const keys = ref([])
  const loading = ref(false)
  const error = ref(null)

  async function fetchKeys() {
    loading.value = true
    error.value = null
    try {
      const data = await keyService.list()
      keys.value = data.keys
    } catch (e) {
      error.value = e.message
    } finally {
      loading.value = false
    }
  }

  async function createKey(name) {
    const data = await keyService.create(name)
    keys.value.unshift(data.key)
    return data.key // includes plaintext .key field
  }

  async function deleteKey(id) {
    await keyService.remove(id)
    keys.value = keys.value.filter((k) => k.id !== id)
  }

  return { keys, loading, error, fetchKeys, createKey, deleteKey }
})
