<template>
  <div>
    <h2 class="text-xl font-medium mb-4">Crear Solicitud</h2>
    <form @submit.prevent="onSubmit" class="grid grid-cols-1 gap-3">
      <input v-model="form.full_name" placeholder="Nombre completo" class="border px-2 py-1 rounded" />
      <input v-model="form.email" placeholder="Email" class="border px-2 py-1 rounded" />
      <input v-model="form.phone" placeholder="Teléfono" class="border px-2 py-1 rounded" />
      <input v-model="form.country" placeholder="País" class="border px-2 py-1 rounded" />
      <input v-model="form.document_type" placeholder="Tipo de documento" class="border px-2 py-1 rounded" />
      <input v-model="form.document_number" placeholder="Número de documento" class="border px-2 py-1 rounded" />
      <input v-model="form.document_url" placeholder="URL imagen (opcional)" class="border px-2 py-1 rounded" />

          <div class="flex gap-2 mt-2">
            <button :disabled="loading" type="submit" :class="[{ 'opacity-60 pointer-events-none': loading }, 'px-3 py-1 bg-green-600 text-white rounded']">{{ loading ? 'Enviando...' : 'Crear' }}</button>
            <router-link to="/" class="px-3 py-1 bg-gray-200 rounded">Cancelar</router-link>
          </div>

      <div v-if="error" class="text-red-600">{{ error }}</div>
      <div v-if="success" class="text-green-600">Solicitud creada con éxito.</div>

    </form>
  </div>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { createRequest } from '../api'

const router = useRouter()
const form = reactive({
  full_name: '',
  email: '',
  phone: '',
  country: '',
  document_type: '',
  document_number: '',
  document_url: ''
})
const error = ref('')
const success = ref(false)
const loading = ref(false)

function validate() {
  if (!form.full_name || !form.email || !form.phone || !form.country || !form.document_type || !form.document_number) {
    error.value = 'Todos los campos obligatorios deben completarse.'
    return false
  }
  // simple email check
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(form.email)) {
    error.value = 'Email no válido.'
    return false
  }
  if (form.phone.length < 6) {
    error.value = 'Teléfono no válido.'
    return false
  }
  error.value = ''
  return true
}

async function onSubmit() {
  if (!validate()) return
  loading.value = true
  try {
    const payload = { ...form }
    await createRequest(payload)
    success.value = true
    setTimeout(() => router.push('/'), 800)
  } catch (err: any) {
    error.value = err?.response?.data?.detail || err?.message || 'Error creando solicitud.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.disabled { opacity: 0.6; pointer-events: none }
</style>
