<template>
  <span class="badge" :class="`badge--${variant}`">
    <slot />
  </span>
</template>

<script setup>
defineProps({
  variant: { type: String, default: 'info' }, // success | warning | danger | info | neutral
})
</script>

<style scoped>
.badge {
  display: inline-flex;
  align-items: center;
  padding: 2px 8px;
  border-radius: 99px;
  font-size: 12px;
  font-weight: 500;
}

.badge--success  { background: #c6f6d5; color: #276749; }
.badge--warning  { background: #fefcbf; color: #744210; }
.badge--danger   { background: #fed7d7; color: #822727; }
.badge--info     { background: #bee3f8; color: #2a4365; }
.badge--neutral  { background: #e2e8f0; color: #4a5568; }
</style>
