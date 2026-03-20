<template>
  <div class="stats-card card">
    <div class="stats-card__header">
      <span class="stats-card__label">{{ label }}</span>
      <div class="stats-card__icon-wrap">
        <component :is="icon" :size="20" />
      </div>
    </div>
    <div class="stats-card__value">{{ value }}</div>
    <div v-if="sub" class="stats-card__sub">{{ sub }}</div>
  </div>
</template>

<script setup>
defineProps({
  label: String,
  value: [String, Number],
  sub: String,
  icon: { type: [Object, Function], default: null },
})
</script>

<style scoped>
.stats-card { display: flex; flex-direction: column; gap: 8px; }

.stats-card__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.stats-card__label { font-size: 13px; color: var(--color-text-muted); font-weight: 500; }

.stats-card__icon-wrap {
  color: var(--color-primary);
  display: flex;
  align-items: center;
}

.stats-card__value { font-size: 28px; font-weight: 700; color: var(--color-dark); }
.stats-card__sub { font-size: 12px; color: var(--color-text-muted); }
</style>
