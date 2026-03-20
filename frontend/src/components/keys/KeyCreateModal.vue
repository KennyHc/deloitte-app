<template>
  <BaseModal v-model="show" title="Create API Key">
    <div v-if="!createdKey">
      <BaseInput id="key-name" v-model="name" label="Key name" placeholder="e.g. Production LLM Key" :error="nameError" />
    </div>

    <div v-else class="key-reveal">
      <p class="key-reveal__warning">Copy this key now — it will not be shown again.</p>
      <div class="key-reveal__box">
        <code>{{ createdKey }}</code>
        <button class="key-reveal__copy" @click="copyKey" :title="copied ? 'Copied!' : 'Copy to clipboard'">
          <CheckCheck v-if="copied" :size="16" />
          <Copy v-else :size="16" />
        </button>
      </div>
    </div>

    <template #footer>
      <template v-if="!createdKey">
        <BaseButton variant="secondary" @click="show = false">Cancel</BaseButton>
        <BaseButton :loading="loading" @click="handleCreate">Create</BaseButton>
      </template>
      <template v-else>
        <BaseButton @click="handleDone">Done</BaseButton>
      </template>
    </template>
  </BaseModal>
</template>

<script setup>
import { ref, watch } from 'vue'
import { Copy, CheckCheck } from 'lucide-vue-next'
import BaseModal from '@/components/common/BaseModal.vue'
import BaseButton from '@/components/common/BaseButton.vue'
import BaseInput from '@/components/common/BaseInput.vue'

const props = defineProps({ modelValue: Boolean })
const emit = defineEmits(['update:modelValue', 'created'])

const show = ref(props.modelValue)
watch(() => props.modelValue, (v) => (show.value = v))
watch(show, (v) => { emit('update:modelValue', v); if (!v) reset() })

const name = ref('')
const nameError = ref('')
const loading = ref(false)
const createdKey = ref('')
const copied = ref(false)

function handleCreate() {
  nameError.value = ''
  if (!name.value.trim()) { nameError.value = 'Name is required'; return }
  loading.value = true
  emit('created', name.value.trim(), (key) => {
    loading.value = false
    createdKey.value = key
  })
}

function copyKey() {
  navigator.clipboard.writeText(createdKey.value)
  copied.value = true
  setTimeout(() => (copied.value = false), 2000)
}

function handleDone() {
  show.value = false
}

function reset() {
  name.value = ''
  nameError.value = ''
  createdKey.value = ''
  copied.value = false
}
</script>

<style scoped>
.key-reveal__warning {
  color: var(--color-warning);
  font-size: 13px;
  margin-bottom: 12px;
  font-weight: 500;
}

.key-reveal__box {
  display: flex;
  align-items: center;
  gap: 8px;
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-sm);
  padding: 10px 12px;
}

.key-reveal__box code {
  flex: 1;
  font-size: 13px;
  word-break: break-all;
  font-family: monospace;
}

.key-reveal__copy {
  background: none;
  border: none;
  color: var(--color-text-muted);
  flex-shrink: 0;
  display: flex;
  align-items: center;
  padding: 4px;
  border-radius: var(--radius-sm);
  transition: color 0.15s;
}

.key-reveal__copy:hover { color: var(--color-text); }
</style>
