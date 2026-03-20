<template>
  <BaseTable
    :columns="columns"
    :rows="logs"
    :loading="loading"
    empty-text="No logs found."
    @row-click="$emit('select', $event)"
  >
    <template #level="{ value }">
      <BaseBadge :variant="levelVariant(value)">{{ value }}</BaseBadge>
    </template>
    <template #message="{ value }">
      <span class="log-message">{{ value }}</span>
    </template>
    <template #created_at="{ value }">
      {{ formatDate(value) }}
    </template>
  </BaseTable>
</template>

<script setup>
import BaseTable from '@/components/common/BaseTable.vue'
import BaseBadge from '@/components/common/BaseBadge.vue'

defineProps({
  logs: { type: Array, default: () => [] },
  loading: Boolean,
})
defineEmits(['select'])

const columns = [
  { key: 'level', label: 'Level' },
  { key: 'message', label: 'Message' },
  { key: 'agent_id', label: 'Agent' },
  { key: 'created_at', label: 'Time' },
]

function levelVariant(level) {
  return { info: 'info', warning: 'warning', error: 'danger' }[level] || 'neutral'
}

function formatDate(iso) {
  return new Date(iso).toLocaleString()
}
</script>

<style scoped>
.log-message {
  display: block;
  max-width: 400px;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}
</style>
