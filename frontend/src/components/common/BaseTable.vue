<template>
  <div class="table-wrap">
    <div v-if="loading" class="table-state">Loading...</div>
    <div v-else-if="!rows.length" class="table-state">{{ emptyText }}</div>
    <table v-else class="table">
      <thead>
        <tr>
          <th v-for="col in columns" :key="col.key">{{ col.label }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(row, i) in rows" :key="i" @click="$emit('row-click', row)">
          <td v-for="col in columns" :key="col.key">
            <slot :name="col.key" :row="row" :value="row[col.key]">
              {{ row[col.key] ?? '—' }}
            </slot>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
defineProps({
  columns: { type: Array, required: true },
  rows: { type: Array, default: () => [] },
  loading: Boolean,
  emptyText: { type: String, default: 'No data found.' },
})
defineEmits(['row-click'])
</script>

<style scoped>
.table-wrap {
  overflow-x: auto;
  border-radius: var(--radius-md);
  border: 1px solid var(--color-border);
}

.table {
  width: 100%;
  border-collapse: collapse;
  background: var(--color-surface);
}

.table th {
  text-align: left;
  padding: 10px 16px;
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--color-text-muted);
  background: var(--color-bg);
  border-bottom: 1px solid var(--color-border);
}

.table td {
  padding: 12px 16px;
  border-bottom: 1px solid var(--color-border);
  color: var(--color-text);
}

.table tr:last-child td { border-bottom: none; }
.table tbody tr:hover { background: var(--color-bg); cursor: pointer; }

.table-state {
  padding: 40px;
  text-align: center;
  color: var(--color-text-muted);
  background: var(--color-surface);
}
</style>
