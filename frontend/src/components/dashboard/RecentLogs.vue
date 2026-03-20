<template>
  <div class="card">
    <h3 class="section-title">Recent Logs</h3>
    <div v-if="loading" class="state-msg">Loading...</div>
    <div v-else-if="!logs.length" class="state-msg">No logs yet.</div>
    <ul v-else class="log-list">
      <li v-for="log in logs" :key="log.id" class="log-item">
        <BaseBadge :variant="levelVariant(log.level)">{{ log.level }}</BaseBadge>
        <span class="log-item__message">{{ log.message }}</span>
        <span class="log-item__time">{{ formatTime(log.created_at) }}</span>
      </li>
    </ul>
  </div>
</template>

<script setup>
import BaseBadge from '@/components/common/BaseBadge.vue'

defineProps({
  logs: { type: Array, default: () => [] },
  loading: Boolean,
})

function levelVariant(level) {
  return { info: 'info', warning: 'warning', error: 'danger' }[level] || 'neutral'
}

function formatTime(iso) {
  return new Date(iso).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
}
</script>

<style scoped>
.section-title { font-size: 15px; font-weight: 600; margin-bottom: 14px; }
.state-msg { color: var(--color-text-muted); font-size: 13px; padding: 12px 0; }

.log-list { list-style: none; display: flex; flex-direction: column; gap: 8px; }

.log-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px 0;
  border-bottom: 1px solid var(--color-border);
}

.log-item:last-child { border-bottom: none; }

.log-item__message {
  flex: 1;
  font-size: 13px;
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}

.log-item__time { font-size: 12px; color: var(--color-text-muted); flex-shrink: 0; }
</style>
