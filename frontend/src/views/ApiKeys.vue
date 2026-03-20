<template>
  <div>
    <div class="page-header">
      <h1 class="page-title" style="margin-bottom: 0;">API Keys</h1>
      <BaseButton @click="showCreate = true">+ New Key</BaseButton>
    </div>

    <KeyTable :keys="store.keys" :loading="store.loading" @delete="handleDelete" />

    <KeyCreateModal v-model="showCreate" @created="handleCreated" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useKeysStore } from '@/stores/keys'
import KeyTable from '@/components/keys/KeyTable.vue'
import KeyCreateModal from '@/components/keys/KeyCreateModal.vue'
import BaseButton from '@/components/common/BaseButton.vue'

const store = useKeysStore()
const showCreate = ref(false)

onMounted(() => store.fetchKeys())

function handleCreated(name, done) {
  store.createKey(name).then((key) => done(key.key)).catch(() => done(''))
}

function handleDelete(key) {
  if (confirm(`Revoke key "${key.name}"?`)) {
    store.deleteKey(key.id)
  }
}
</script>

<style scoped>
.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}
</style>
