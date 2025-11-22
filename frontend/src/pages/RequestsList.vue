<template>
  <div>
    <div class="flex justify-between items-center mb-4">
      <h2 class="text-xl font-medium">Solicitudes</h2>
    </div>

    <div class="mb-4 flex gap-2">
      <input v-model="q" placeholder="Buscar por nombre" class="border px-2 py-1 rounded" />
      <select v-model="status" class="border px-2 py-1 rounded">
        <option value="">Todos los estados</option>
        <option value="pending">Pendiente</option>
        <option value="approved">Aprobada</option>
        <option value="rejected">Rechazada</option>
        <option value="requires_information">Requiere información</option>
      </select>
      <button @click="fetch()" class="px-3 py-1 bg-gray-200 rounded">Filtrar</button>
    </div>
    <div v-if="loading" class="mb-4">Cargando...</div>
    <div v-if="error" class="text-red-600 mb-4">{{ error }}</div>

    <table v-if="!loading" class="w-full table-auto">
      <thead>
        <tr class="text-left border-b">
          <th class="py-2">Nombre</th>
          <th>Email</th>
          <th>País</th>
          <th>Estado</th>
          <th>Creado</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="r in requests" :key="r.id" class="border-b hover:bg-gray-50">
          <td class="py-2"><router-link :to="`/requests/${r.id}`" class="text-blue-600">{{ r.full_name }}</router-link></td>
          <td>{{ r.email }}</td>
          <td>{{ r.country }}</td>
          <td>{{ r.status }}</td>
          <td>{{ formatDate(r.created_at) }}</td>
        </tr>
      </tbody>
    </table>

    <div v-if="!loading && requests.length === 0" class="mt-4">No se encontraron solicitudes.</div>

  </div>
</template>

<script setup lang="ts">
import { listRequests } from '@/api'
import { ref } from 'vue'


const requests = ref([] as any[])
const q = ref('')
const status = ref('')
const loading = ref(false)
const error = ref('')

function formatDate(d: string | null | undefined) {
  if (!d) return ''
  return new Date(d).toLocaleString()
}

async function fetch() {
  loading.value = true
  error.value = ''
  try {
    const params: any = {}
    if (q.value) params.name = q.value
    if (status.value) params.status = status.value
    const res = await listRequests(params)
    requests.value = res
  } catch (err: any) {
    error.value = err?.message || 'Error cargando solicitudes.'
    requests.value = []
  } finally {
    loading.value = false
  }
}

fetch()
</script>
