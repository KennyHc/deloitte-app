<template>
  <BaseModal v-model="show" title="Register Agent">
    <form class="form" @submit.prevent="handleSubmit">
      <BaseInput id="agent-name" v-model="form.name" label="Name" placeholder="e.g. GPT-4 Summarizer" :error="errors.name" required />
      <div class="field">
        <label for="agent-type" class="field__label">Type</label>
        <select id="agent-type" v-model="form.type" class="field__select" required>
          <option value="">Select type</option>
          <option v-for="t in types" :key="t" :value="t">{{ t }}</option>
        </select>
        <span v-if="errors.type" class="field__error">{{ errors.type }}</span>
      </div>
      <BaseInput
        id="agent-config"
        v-model="configRaw"
        label="Config (JSON)"
        placeholder='{"model": "gpt-4"}'
        :error="errors.config"
      />
    </form>
    <template #footer>
      <BaseButton variant="secondary" @click="show = false">Cancel</BaseButton>
      <BaseButton :loading="loading" @click="handleSubmit">Register</BaseButton>
    </template>
  </BaseModal>
</template>

<script setup>
import { ref, watch } from 'vue'
import BaseModal from '@/components/common/BaseModal.vue'
import BaseButton from '@/components/common/BaseButton.vue'
import BaseInput from '@/components/common/BaseInput.vue'

const props = defineProps({ modelValue: Boolean })
const emit = defineEmits(['update:modelValue', 'submit'])

const show = ref(props.modelValue)
watch(() => props.modelValue, (v) => (show.value = v))
watch(show, (v) => emit('update:modelValue', v))

const types = ['llm', 'embedding', 'classifier', 'retriever', 'reranker', 'custom']
const form = ref({ name: '', type: '' })
const configRaw = ref('')
const errors = ref({})
const loading = ref(false)

function handleSubmit() {
  errors.value = {}
  if (!form.value.name.trim()) { errors.value.name = 'Name is required'; return }
  if (!form.value.type) { errors.value.type = 'Type is required'; return }

  let config = {}
  if (configRaw.value.trim()) {
    try { config = JSON.parse(configRaw.value) }
    catch { errors.value.config = 'Must be valid JSON'; return }
  }

  loading.value = true
  emit('submit', { ...form.value, config }, () => {
    loading.value = false
    show.value = false
    form.value = { name: '', type: '' }
    configRaw.value = ''
  })
}
</script>

<style scoped>
.form { display: flex; flex-direction: column; gap: 14px; }

.field { display: flex; flex-direction: column; gap: 4px; }
.field__label { font-size: 13px; font-weight: 500; }
.field__select {
  padding: 8px 12px;
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  background: var(--color-surface);
  outline: none;
}
.field__select:focus { border-color: var(--color-primary); }
.field__error { font-size: 12px; color: var(--color-danger); }
</style>
