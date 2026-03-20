<template>
  <div>
    <h1 class="page-title">Dashboard</h1>

    <div class="grid-4" style="margin-bottom: 24px;">
      <StatsCard label="Total Agents"  :value="stats.total_agents  ?? '—'" :icon="Bot" />
      <StatsCard label="Active Agents" :value="stats.active_agents  ?? '—'" :icon="CircleCheck" />
      <StatsCard label="Total Logs"    :value="stats.total_logs     ?? '—'" :icon="ScrollText" />
      <StatsCard label="Error Rate"    :value="stats.error_rate != null ? stats.error_rate + '%' : '—'" :icon="AlertTriangle" />
    </div>

    <div class="grid-2">
      <RequestChart :logs="logsStore.logs" />
      <RecentLogs :logs="logsStore.logs.slice(0, 10)" :loading="logsStore.loading" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Bot, CircleCheck, ScrollText, AlertTriangle } from 'lucide-vue-next'
import http from '@/services/http'
import { useLogsStore } from '@/stores/logs'
import StatsCard from '@/components/dashboard/StatsCard.vue'
import RequestChart from '@/components/dashboard/RequestChart.vue'
import RecentLogs from '@/components/dashboard/RecentLogs.vue'

const stats = ref({})
const logsStore = useLogsStore()

onMounted(async () => {
  const res = await http.get('/api/stats')
  stats.value = res.data.data.stats
  logsStore.fetchLogs({ per_page: 50 })
})
</script>
