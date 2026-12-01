<template>
  <v-container class="fill-height" fluid>
    <v-row align="center" justify="center">
      <v-col cols="12" sm="8" md="5" lg="4">
        <v-card elevation="8" rounded="lg">
          <v-card-title class="text-center pt-6 pb-2">
            <div class="d-flex align-center justify-center">
              <img src="/helikonlogo.png" alt="Helikon" style="height: 36px; width: 36px; margin-right: 8px;" />
              <span class="text-h5 font-weight-bold text-primary">Helikon</span>
            </div>
            <div class="text-subtitle-1 text-medium-emphasis mt-1">{{ $t('views.register.title') }}</div>
          </v-card-title>

          <v-card-text class="px-6 pb-2">
            <v-alert
              v-if="successMessage"
              type="success"
              variant="tonal"
              density="compact"
              class="mb-4"
            >
              {{ successMessage }}
            </v-alert>

            <v-alert
              v-if="authStore.error"
              type="error"
              variant="tonal"
              density="compact"
              closable
              class="mb-4"
              @click:close="authStore.clearError()"
            >
              {{ authStore.error }}
            </v-alert>

            <v-form v-if="!successMessage" ref="formRef" @submit.prevent="handleRegister" lazy-validation>
              <v-text-field
                v-model="username"
                :label="$t('views.register.username')"
                prepend-inner-icon="mdi-account"
                :rules="[rules.required, rules.minLength(3), rules.maxLength(50)]"
                variant="outlined"
                density="comfortable"
                class="mb-2"
                :disabled="authStore.loading"
              />

              <v-text-field
                v-model="email"
                :label="$t('views.register.email')"
                prepend-inner-icon="mdi-email"
                :rules="[rules.required, rules.email]"
                variant="outlined"
                density="comfortable"
                class="mb-2"
                :disabled="authStore.loading"
              />

              <v-text-field
                v-model="password"
                :label="$t('views.register.password')"
                prepend-inner-icon="mdi-lock"
                :type="showPassword ? 'text' : 'password'"
                :append-inner-icon="showPassword ? 'mdi-eye-off' : 'mdi-eye'"
                @click:append-inner="showPassword = !showPassword"
                :rules="[rules.required, rules.minLength(6)]"
                variant="outlined"
                density="comfortable"
                class="mb-2"
                :disabled="authStore.loading"
              />

              <v-text-field
                v-model="confirmPassword"
                :label="$t('views.register.confirm')"
                prepend-inner-icon="mdi-lock-check"
                :type="showConfirmPassword ? 'text' : 'password'"
                :append-inner-icon="showConfirmPassword ? 'mdi-eye-off' : 'mdi-eye'"
                @click:append-inner="showConfirmPassword = !showConfirmPassword"
                :rules="[rules.required, rules.passwordMatch]"
                variant="outlined"
                density="comfortable"
                class="mb-2"
                :disabled="authStore.loading"
              />

              <v-btn
                type="submit"
                color="primary"
                block
                size="large"
                :loading="authStore.loading"
                class="mt-2"
              >
                {{ $t('views.register.register') }}
              </v-btn>
            </v-form>
          </v-card-text>

          <v-card-actions class="justify-center pb-6">
            <span class="text-body-2 text-medium-emphasis">
              {{ $t('views.register.hasAccount') }}
            </span>
            <v-btn
              variant="text"
              color="primary"
              size="small"
              :to="{ name: 'login' }"
            >
              {{ $t('views.register.signIn') }}
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { translate } from '@/locales'

const authStore = useAuthStore()

const formRef = ref(null)
const username = ref('')
const email = ref('')
const password = ref('')
const confirmPassword = ref('')
const showPassword = ref(false)
const showConfirmPassword = ref(false)
const successMessage = ref('')

const rules = {
  required: v => !!v || translate('common.validation.required'),
  email: v => /.+@.+\..+/.test(v) || translate('common.validation.invalidEmail'),
  minLength: (min) => v => (v && v.length >= min) || translate('common.validation.minLength', { count: min }),
  maxLength: (max) => v => (v && v.length <= max) || translate('common.validation.maxLength', { count: max }),
  passwordMatch: v => v === password.value || translate('common.validation.passwordMismatch')
}

async function handleRegister() {
  const { valid } = await formRef.value.validate()
  if (!valid) return

  const result = await authStore.register(username.value, email.value, password.value)
  if (result.success) {
    successMessage.value = result.message || translate('views.register.approvalMessage')
  }
}
</script>
