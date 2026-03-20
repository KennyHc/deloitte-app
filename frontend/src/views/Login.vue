<template>
  <div class="login-page">
    <div class="login-card">
      <div class="login-card__brand">
        <div class="login-card__logo">AI</div>
        <h1 class="login-card__title">Control Panel</h1>
        <p class="login-card__sub">AI Architecture Dashboard</p>
      </div>

      <form class="login-form" @submit.prevent="handleSubmit">
        <BaseInput
          id="email"
          v-model="form.email"
          label="Email"
          type="email"
          placeholder="you@example.com"
          :error="errors.email"
          autocomplete="email"
          required
        />
        <BaseInput
          id="password"
          v-model="form.password"
          label="Password"
          type="password"
          placeholder="••••••••"
          :error="errors.password"
          autocomplete="current-password"
          required
        />

        <p v-if="serverError" class="login-form__error">{{ serverError }}</p>

        <BaseButton type="submit" :loading="loading" style="width: 100%; justify-content: center;">
          Sign in
        </BaseButton>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import BaseInput from '@/components/common/BaseInput.vue'
import BaseButton from '@/components/common/BaseButton.vue'

const auth = useAuthStore()
const router = useRouter()

const form = ref({ email: '', password: '' })
const errors = ref({})
const serverError = ref('')
const loading = ref(false)

async function handleSubmit() {
  errors.value = {}
  serverError.value = ''
  if (!form.value.email) { errors.value.email = 'Required'; return }
  if (!form.value.password) { errors.value.password = 'Required'; return }

  loading.value = true
  try {
    await auth.login(form.value.email, form.value.password)
    router.push('/')
  } catch (e) {
    serverError.value = e.response?.data?.error || 'Login failed. Please try again.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page {
  min-height: 100vh;
  background: var(--color-dark);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.login-card {
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  padding: 40px;
  width: 100%;
  max-width: 400px;
  box-shadow: var(--shadow-md);
}

.login-card__brand {
  display: flex;
  flex-direction: column;
  align-items: center;
  margin-bottom: 32px;
}

.login-card__logo {
  width: 48px;
  height: 48px;
  background: var(--color-primary);
  color: #fff;
  border-radius: var(--radius-md);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  font-weight: 700;
  margin-bottom: 12px;
}

.login-card__title {
  font-size: 20px;
  font-weight: 700;
  color: var(--color-dark);
}

.login-card__sub {
  font-size: 13px;
  color: var(--color-text-muted);
  margin-top: 4px;
}

.login-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.login-form__error {
  color: var(--color-danger);
  font-size: 13px;
  text-align: center;
}
</style>
