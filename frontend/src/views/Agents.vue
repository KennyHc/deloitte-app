<template>
  <div>
    <div class="page-header">
      <h1 class="page-title" style="margin-bottom: 0;">Agents</h1>
      <BaseButton @click="showForm = true">+ Register Agent</BaseButton>
    </div>

    <AgentTable
      :agents="store.agents"
      :loading="store.loading"
      @toggle="handleToggle"
      @delete="handleDelete"
    />

    <AgentForm v-model="showForm" @submit="handleCreate" />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useAgentsStore } from '@/stores/agents'
import AgentTable from '@/components/agents/AgentTable.vue'
import AgentForm from '@/components/agents/AgentForm.vue'
import BaseButton from '@/components/common/BaseButton.vue'

const store = useAgentsStore()
const showForm = ref(false)

onMounted(() => store.fetchAgents())

function handleCreate(payload, done) {
  store.createAgent(payload).then(() => done()).catch(() => done())
}

function handleToggle(agent) {
  const next = agent.status === 'active' ? 'idle' : 'active'
  store.updateAgent(agent.id, { status: next })
}

function handleDelete(agent) {
  if (confirm(`Delete agent "${agent.name}"?`)) {
    store.deleteAgent(agent.id)
  }
}
</script>

<style scoped>
.page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24px;
}
</style>
