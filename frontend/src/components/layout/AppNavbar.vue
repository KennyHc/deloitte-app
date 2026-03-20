<template>
  <header class="navbar">
    <button class="navbar__toggle" @click="$emit('toggle-sidebar')" aria-label="Toggle sidebar">
      <Menu :size="20" />
    </button>

    <div class="navbar__spacer" />

    <div class="navbar__user">
      <span class="navbar__user-email">{{ auth.user?.email }}</span>
      <button class="navbar__logout" @click="handleLogout">Logout</button>
    </div>
  </header>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { Menu } from 'lucide-vue-next'

defineEmits(['toggle-sidebar'])

const auth = useAuthStore()
const router = useRouter()

function handleLogout() {
  auth.logout()
  router.push('/login')
}
</script>

<style scoped>
.navbar {
  height: var(--navbar-height);
  background: var(--color-surface);
  border-bottom: 1px solid var(--color-border);
  display: flex;
  align-items: center;
  padding: 0 20px;
  gap: 12px;
  position: sticky;
  top: 0;
  z-index: 50;
}

.navbar__toggle {
  background: none;
  border: none;
  color: var(--color-text-muted);
  padding: 6px;
  border-radius: var(--radius-sm);
  display: flex;
  align-items: center;
  transition: background 0.15s;
}

.navbar__toggle:hover { background: var(--color-bg); }

.navbar__spacer { flex: 1; }

.navbar__user {
  display: flex;
  align-items: center;
  gap: 12px;
}

.navbar__user-email {
  font-size: 13px;
  color: var(--color-text-muted);
}

.navbar__logout {
  background: none;
  border: 1px solid var(--color-border);
  color: var(--color-text);
  padding: 6px 14px;
  border-radius: var(--radius-sm);
  font-size: 13px;
  transition: background 0.15s;
}

.navbar__logout:hover { background: var(--color-bg); }
</style>
