<template>
  <BaseTable :columns="columns" :rows="agents" :loading="loading" empty-text="No agents registered yet.">
    <template #status="{ value }">
      <BaseBadge :variant="statusVariant(value)">{{ value }}</BaseBadge>
    </template>
    <template #type="{ value }">
      <code class="type-tag">{{ value }}</code>
    </template>
    <template #created_at="{ value }">
      {{ formatDate(value) }}
    </template>
    <template #actions="{ row }">
      <div class="row-actions" @click.stop>
        <BaseButton size="sm" variant="ghost" @click="$emit('toggle', row)">
          {{ row.status === 'active' ? 'Disable' : 'Enable' }}
        </BaseButton>
        <BaseButton size="sm" variant="danger" @click="$emit('delete', row)">Delete</BaseButton>
      </div>
    </template>
  </BaseTable>
</template>

<script setup>
import BaseTable from '@/components/common/BaseTable.vue'
import BaseBadge from '@/components/common/BaseBadge.vue'
import BaseButton from '@/components/common/BaseButton.vue'

defineProps({
  agents: { type: Array, default: () => [] },
  loading: Boolean,
})
defineEmits(['toggle', 'delete'])

const columns = [
  { key: 'name', label: 'Name' },
  { key: 'type', label: 'Type' },
  { key: 'status', label: 'Status' },
  { key: 'created_at', label: 'Created' },
  { key: 'actions', label: '' },
]

function statusVariant(status) {
  return { active: 'success', idle: 'neutral', error: 'danger' }[status] || 'neutral'
}

function formatDate(iso) {
  return new Date(iso).toLocaleDateString()
}
</script>

<style scoped>
.type-tag {
  background: var(--color-bg);
  padding: 2px 6px;
  border-radius: var(--radius-sm);
  font-size: 12px;
  font-family: monospace;
}

.row-actions { display: flex; gap: 6px; }
</style>
