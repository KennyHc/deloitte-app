<template>
  <Teleport to="body">
    <div v-if="log" class="drawer-backdrop" @click.self="$emit('close')">
      <aside class="drawer">
        <div class="drawer__header">
          <h3 class="drawer__title">Log Detail</h3>
          <button class="drawer__close" @click="$emit('close')" aria-label="Close">
            <X :size="16" />
          </button>
        </div>
        <div class="drawer__body">
          <div class="detail-row">
            <span class="detail-label">Level</span>
            <BaseBadge :variant="levelVariant(log.level)">{{ log.level }}</BaseBadge>
          </div>
          <div class="detail-row">
            <span class="detail-label">Time</span>
            <span>{{ formatDate(log.created_at) }}</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Agent ID</span>
            <code>{{ log.agent_id || '—' }}</code>
          </div>
          <div class="detail-section">
            <span class="detail-label">Message</span>
            <p class="detail-text">{{ log.message }}</p>
          </div>
          <div v-if="hasPayload" class="detail-section">
            <span class="detail-label">Payload</span>
            <pre class="detail-json">{{ JSON.stringify(log.payload, null, 2) }}</pre>
          </div>
        </div>
      </aside>
    </div>
  </Teleport>
</template>

<script setup>
import { computed } from 'vue'
import { X } from 'lucide-vue-next'
import BaseBadge from '@/components/common/BaseBadge.vue'

const props = defineProps({ log: Object })
defineEmits(['close'])

const hasPayload = computed(() => props.log?.payload && Object.keys(props.log.payload).length > 0)

function levelVariant(level) {
  return { info: 'info', warning: 'warning', error: 'danger' }[level] || 'neutral'
}

function formatDate(iso) {
  return new Date(iso).toLocaleString()
}
</script>

<style scoped>
.drawer-backdrop {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.3);
  z-index: 150;
}

.drawer {
  position: fixed;
  top: 0;
  right: 0;
  height: 100vh;
  width: 420px;
  background: var(--color-surface);
  box-shadow: -4px 0 20px rgba(0, 0, 0, 0.1);
  display: flex;
  flex-direction: column;
  z-index: 151;
}

.drawer__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 20px;
  border-bottom: 1px solid var(--color-border);
}

.drawer__title { font-size: 16px; font-weight: 600; }

.drawer__close {
  background: none;
  border: none;
  color: var(--color-text-muted);
  padding: 4px;
  display: flex;
  align-items: center;
  border-radius: var(--radius-sm);
  transition: background 0.15s;
}

.drawer__close:hover { background: var(--color-bg); color: var(--color-text); }

.drawer__body {
  padding: 20px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.detail-row { display: flex; align-items: center; gap: 12px; }
.detail-section { display: flex; flex-direction: column; gap: 6px; }
.detail-label { font-size: 12px; font-weight: 600; text-transform: uppercase; color: var(--color-text-muted); min-width: 80px; }
.detail-text { font-size: 14px; color: var(--color-text); }

.detail-json {
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  padding: 12px;
  font-size: 12px;
  font-family: monospace;
  overflow-x: auto;
  white-space: pre-wrap;
}
</style>
