<template>
  <div>
    <h1 class="page-title">Logs</h1>

    <div class="filters card" style="margin-bottom: 16px;">
      <select v-model="filters.level" class="filter-select" @change="applyFilters">
        <option value="">All levels</option>
        <option value="info">Info</option>
        <option value="warning">Warning</option>
        <option value="error">Error</option>
      </select>
      <input
        v-model="filters.agent_id"
        class="filter-input"
        placeholder="Filter by Agent ID"
        @keyup.enter="applyFilters"
      />
      <BaseButton variant="secondary" size="sm" @click="applyFilters">Apply</BaseButton>
      <BaseButton variant="ghost" size="sm" @click="clearFilters">Clear</BaseButton>
    </div>

    <LogTable :logs="store.logs" :loading="store.loading" @select="selectedLog = $event" />

    <div v-if="store.total > 0" class="pagination">
      <span class="pagination__info">{{ store.total }} total</span>
      <BaseButton variant="secondary" size="sm" :disabled="page === 1" @click="changePage(page - 1)">Prev</BaseButton>
      <span class="pagination__page">{{ page }}</span>
      <BaseButton variant="secondary" size="sm" :disabled="page >= totalPages" @click="changePage(page + 1)">Next</BaseButton>
    </div>

    <LogDetailDrawer :log="selectedLog" @close="selectedLog = null" />
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useLogsStore } from '@/stores/logs'
import LogTable from '@/components/logs/LogTable.vue'
import LogDetailDrawer from '@/components/logs/LogDetailDrawer.vue'
import BaseButton from '@/components/common/BaseButton.vue'

const store = useLogsStore()
const selectedLog = ref(null)
const page = ref(1)
const perPage = 50
const filters = ref({ level: '', agent_id: '' })

const totalPages = computed(() => Math.ceil(store.total / perPage))

onMounted(() => loadLogs())

function loadLogs() {
  const params = { page: page.value, per_page: perPage }
  if (filters.value.level) params.level = filters.value.level
  if (filters.value.agent_id.trim()) params.agent_id = filters.value.agent_id.trim()
  store.fetchLogs(params)
}

function applyFilters() {
  page.value = 1
  loadLogs()
}

function clearFilters() {
  filters.value = { level: '', agent_id: '' }
  page.value = 1
  loadLogs()
}

function changePage(p) {
  page.value = p
  loadLogs()
}
</script>

<style scoped>
.filters {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
  padding: 12px 16px;
}

.filter-select, .filter-input {
  padding: 7px 12px;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  background: var(--color-surface);
  outline: none;
  font-size: 14px;
}

.filter-select:focus, .filter-input:focus { border-color: var(--color-primary); }
.filter-input { width: 220px; }

.pagination {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 8px;
  margin-top: 14px;
}

.pagination__info { font-size: 13px; color: var(--color-text-muted); margin-right: auto; }
.pagination__page { font-size: 14px; min-width: 28px; text-align: center; }
</style>
