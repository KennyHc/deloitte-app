<template>
  <aside class="sidebar" :class="{ 'sidebar--collapsed': collapsed }">
    <div class="sidebar__logo">
      <div class="sidebar__logo-icon">
        <BrainCircuit :size="18" />
      </div>
      <span v-if="!collapsed" class="sidebar__logo-text">Control Panel</span>
    </div>

    <nav class="sidebar__nav">
      <RouterLink
        v-for="item in navItems"
        :key="item.name"
        :to="item.to"
        class="sidebar__link"
        active-class="sidebar__link--active"
      >
        <component :is="item.icon" :size="18" class="sidebar__link-icon" />
        <span v-if="!collapsed" class="sidebar__link-label">{{ item.label }}</span>
      </RouterLink>
    </nav>
  </aside>
</template>

<script setup>
import { RouterLink } from 'vue-router'
import { BrainCircuit, LayoutDashboard, Bot, KeyRound, ScrollText } from 'lucide-vue-next'

defineProps({ collapsed: Boolean })

const navItems = [
  { name: 'Dashboard', to: '/',       icon: LayoutDashboard, label: 'Dashboard' },
  { name: 'Agents',    to: '/agents', icon: Bot,             label: 'Agents' },
  { name: 'ApiKeys',   to: '/keys',   icon: KeyRound,        label: 'API Keys' },
  { name: 'Logs',      to: '/logs',   icon: ScrollText,      label: 'Logs' },
]
</script>

<style scoped>
.sidebar {
  position: fixed;
  top: 0;
  left: 0;
  height: 100vh;
  width: var(--sidebar-width);
  background: var(--color-dark);
  color: #fff;
  display: flex;
  flex-direction: column;
  transition: width 0.25s ease;
  z-index: 100;
  overflow: hidden;
}

.sidebar--collapsed { width: 60px; }

.sidebar__logo {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 18px 16px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.sidebar__logo-icon {
  flex-shrink: 0;
  width: 32px;
  height: 32px;
  background: var(--color-primary);
  color: #fff;
  border-radius: var(--radius-sm);
  display: flex;
  align-items: center;
  justify-content: center;
}

.sidebar__logo-text {
  font-weight: 600;
  font-size: 15px;
  white-space: nowrap;
}

.sidebar__nav {
  padding: 12px 8px;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.sidebar__link {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 10px;
  border-radius: var(--radius-sm);
  color: rgba(255, 255, 255, 0.7);
  transition: background 0.15s, color 0.15s;
  white-space: nowrap;
}

.sidebar__link:hover { background: rgba(255, 255, 255, 0.08); color: #fff; }
.sidebar__link--active { background: var(--color-primary); color: #fff; }

.sidebar__link-icon { flex-shrink: 0; }
.sidebar__link-label { font-size: 14px; }
</style>
