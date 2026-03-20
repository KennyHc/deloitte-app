<template>
  <div class="layout">
    <AppSidebar :collapsed="sidebarCollapsed" />
    <div class="layout__main" :class="{ 'layout__main--collapsed': sidebarCollapsed }">
      <AppNavbar @toggle-sidebar="sidebarCollapsed = !sidebarCollapsed" />
      <main class="layout__content">
        <RouterView />
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { RouterView } from 'vue-router'
import AppSidebar from './AppSidebar.vue'
import AppNavbar from './AppNavbar.vue'

const sidebarCollapsed = ref(false)
</script>

<style scoped>
.layout {
  display: flex;
  min-height: 100vh;
}

.layout__main {
  flex: 1;
  margin-left: var(--sidebar-width);
  transition: margin-left 0.25s ease;
  min-width: 0;
}

.layout__main--collapsed {
  margin-left: 60px;
}

.layout__content {
  padding: 28px 32px;
  min-height: calc(100vh - var(--navbar-height));
}

@media (max-width: 768px) {
  .layout__main { margin-left: 0; }
}
</style>
