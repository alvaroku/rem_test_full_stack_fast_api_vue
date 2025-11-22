<template>
  <div>
    <h2 class="text-xl font-medium mb-4">Detalle de Solicitud</h2>
    <div v-if="loading">Cargando...</div>
    <div v-else-if="request">
      <div class="grid grid-cols-2 gap-4">
        <div><strong>Nombre:</strong> {{ request.full_name }}</div>
        <div><strong>Email:</strong> {{ request.email }}</div>
        <div><strong>Teléfono:</strong> {{ request.phone }}</div>
        <div><strong>País:</strong> {{ request.country }}</div>
        <div><strong>Documento:</strong> {{ request.document_type }} - {{ request.document_number }}</div>
        <div><strong>URL:</strong> <a :href="request.document_url" target="_blank" class="text-blue-600">Ver</a></div>
        <div><strong>Estado:</strong> {{ request.status }}</div>
        <div><strong>Creado:</strong> {{ new Date(request.created_at).toLocaleString() }}</div>
        <div><strong>Riesgo:</strong> {{ request.risk_level }} ({{ request.risk_score }})</div>
      </div>

      <div class="mt-4 flex gap-2">
        <button :disabled="updating" @click="confirmChange('approved')" :class="[{ 'opacity-60 pointer-events-none': updating }, 'px-3 py-1 bg-green-600 text-white rounded']">Aprobar</button>
        <button :disabled="updating" @click="confirmChange('rejected')" :class="[{ 'opacity-60 pointer-events-none': updating }, 'px-3 py-1 bg-red-600 text-white rounded']">Rechazar</button>
      </div>
      <div v-if="error" class="text-red-600 mt-3">{{ error }}</div>
    </div>
    <div v-else>No encontrado.</div>
  </div>
</template>

<script setup lang="ts">
import { getRequest, updateStatus } from '@/api'
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'


const route = useRoute()
const request = ref<any>(null)
const loading = ref(true)
const error = ref('')
const updating = ref(false)

async function load() {
  loading.value = true
  try {
    const id = Number(route.params.id)
    request.value = await getRequest(id)
    error.value = ''
  } catch (err: any) {
    request.value = null
    error.value = err?.message || 'Error cargando la solicitud.'
  } finally {
    loading.value = false
  }
}

async function changeStatus(s: string) {
  if (!request.value) return
  updating.value = true
  try {
    const updated = await updateStatus(request.value.id, s)
    request.value = updated
    error.value = ''
  } catch (err: any) {
    error.value = err?.message || 'Error actualizando estado.'
  } finally {
    updating.value = false
  }
}

function confirmChange(s: string) {
  const ok = window.confirm(`¿Confirmas cambiar estado a ${s}?`)
  if (!ok) return
  changeStatus(s)
}

onMounted(load)
</script>
