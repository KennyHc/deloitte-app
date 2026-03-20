<template>
  <BaseTable :columns="columns" :rows="keys" :loading="loading" empty-text="No API keys yet.">
    <template #name="{ value }">
      <span class="key-name">{{ value }}</span>
    </template>
    <template #last_used_at="{ value }">
      {{ value ? formatDate(value) : 'Never' }}
    </template>
    <template #created_at="{ value }">
      {{ formatDate(value) }}
    </template>
    <template #actions="{ row }">
      <div @click.stop>
        <BaseButton size="sm" variant="danger" @click="$emit('delete', row)">Revoke</BaseButton>
      </div>
    </template>
  </BaseTable>
</template>

<script setup>
import BaseTable from '@/components/common/BaseTable.vue'
import BaseButton from '@/components/common/BaseButton.vue'

defineProps({
  keys: { type: Array, default: () => [] },
  loading: Boolean,
})
defineEmits(['delete'])

const columns = [
  { key: 'name', label: 'Name' },
  { key: 'last_used_at', label: 'Last Used' },
  { key: 'created_at', label: 'Created' },
  { key: 'actions', label: '' },
]

function formatDate(iso) {
  return new Date(iso).toLocaleDateString()
}
</script>

<style scoped>
.key-name { font-weight: 500; }
</style>
