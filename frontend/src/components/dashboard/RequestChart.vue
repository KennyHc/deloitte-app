<template>
  <div class="card chart-card">
    <h3 class="section-title">Logs Over Time</h3>
    <Line v-if="loaded" :data="chartData" :options="chartOptions" />
    <div v-else class="state-msg">No data available.</div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { Line } from 'vue-chartjs'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
  Filler,
} from 'chart.js'

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, Title, Tooltip, Legend, Filler)

const props = defineProps({
  logs: { type: Array, default: () => [] },
})

const loaded = computed(() => props.logs.length > 0)

const chartData = computed(() => {
  const buckets = {}
  props.logs.forEach((log) => {
    const hour = new Date(log.created_at).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    buckets[hour] = (buckets[hour] || 0) + 1
  })
  const labels = Object.keys(buckets).slice(-12)
  const data = labels.map((l) => buckets[l])
  return {
    labels,
    datasets: [
      {
        label: 'Log events',
        data,
        borderColor: '#86BC25',
        backgroundColor: 'rgba(134, 188, 37, 0.1)',
        fill: true,
        tension: 0.4,
      },
    ],
  }
})

const chartOptions = {
  responsive: true,
  plugins: { legend: { display: false } },
  scales: { y: { beginAtZero: true, ticks: { stepSize: 1 } } },
}
</script>

<style scoped>
.chart-card { min-height: 220px; }
.section-title { font-size: 15px; font-weight: 600; margin-bottom: 14px; }
.state-msg { color: var(--color-text-muted); font-size: 13px; padding: 40px 0; text-align: center; }
</style>
