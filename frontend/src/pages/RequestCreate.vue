<template>
  <div class="max-w-2xl mx-auto">
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900">Nueva Solicitud de Verificación</h2>
      <p class="text-gray-600 mt-1">Complete todos los campos para crear una nueva solicitud KYC</p>
    </div>

    <form @submit.prevent="onSubmit" class="space-y-6">
   
      <div class="bg-gray-50 p-4 rounded-lg">
        <h3 class="text-lg font-medium text-gray-900 mb-4">Información Personal</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Nombre Completo *</label>
            <input v-model="form.full_name" type="text" required
              class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
              placeholder="Ej: Juan Pérez García" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Email *</label>
            <input v-model="form.email" type="email" required
              class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
              placeholder="ejemplo@correo.com" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Teléfono *</label>
            <input v-model="form.phone" type="tel" required
              class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
              placeholder="+1234567890" />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">País *</label>
            <select v-model="form.country" required
              class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500">
              <option value="">Seleccionar país</option>
              <option value="Corea">Corea</option>
              <option value="Iran">Iran</option>
              <option value="Iran">Cuba</option>
              <option value="España">España</option>
              <option value="México">México</option>
              <option value="Colombia">Colombia</option>
              <option value="Argentina">Argentina</option>
              <option value="Chile">Chile</option>
              <option value="Perú">Perú</option>
              <option value="Venezuela">Venezuela</option>
              <option value="Estados Unidos">Estados Unidos</option>
              <option value="Otro">Otro</option>
            </select>
          </div>
        </div>
      </div>


      <div class="bg-gray-50 p-4 rounded-lg">
        <h3 class="text-lg font-medium text-gray-900 mb-4">Documentación</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Tipo de Documento *</label>
            <select v-model="form.document_type" required
              class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500">
              <option value="">Seleccionar tipo</option>
              <option value="Pasaporte">Pasaporte</option>
              <option value="Cedula">Cédula</option>
              <option value="Licencia">Licencia de Conducir</option>
            </select>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-1">Número de Documento *</label>
            <input v-model="form.document_number" type="text" required
              class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
              placeholder="12345678" />
          </div>
          <div class="md:col-span-2">
            <label class="block text-sm font-medium text-gray-700 mb-1">URL de Imagen (Opcional)</label>
            <input v-model="form.document_url" type="url"
              class="w-full px-3 py-2 border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500"
              placeholder="https://ejemplo.com/imagen.jpg" />
          </div>
        </div>
      </div>


      <div class="flex justify-end space-x-3 pt-4 border-t">
        <router-link to="/"
          class="inline-flex items-center justify-center px-6 py-2 border border-gray-300 rounded-md shadow-sm bg-white text-gray-700 hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 min-w-[100px]">
          Cancelar
        </router-link>
        <button :disabled="loading" type="submit"
          class="px-6 py-2 bg-blue-600 text-white rounded-md shadow-sm hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 disabled:opacity-50 disabled:cursor-not-allowed min-w-[140px]">
          {{ loading ? 'Creando...' : 'Crear Solicitud' }}
        </button>
      </div>


      <div v-if="error" class="rounded-md bg-red-50 p-4">
        <div class="flex">
          <div class="flex-shrink-0">
            <svg class="h-5 w-5 text-red-400" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd"
                d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z"
                clip-rule="evenodd" />
            </svg>
          </div>
          <div class="ml-3">
            <p class="text-sm text-red-800">{{ error }}</p>
          </div>
        </div>
      </div>

      <div v-if="success" class="rounded-md bg-green-50 p-4">
        <div class="flex">
          <div class="flex-shrink-0">
            <svg class="h-5 w-5 text-green-400" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd"
                d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                clip-rule="evenodd" />
            </svg>
          </div>
          <div class="ml-3">
            <p class="text-sm text-green-800">¡Solicitud creada exitosamente! Redirigiendo...</p>
          </div>
        </div>
      </div>
    </form>
  </div>
</template>

<script setup lang="ts">
import { createRequest } from '@/api'
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'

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
.disabled {
  opacity: 0.6;
  pointer-events: none
}
</style>
