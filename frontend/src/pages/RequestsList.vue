<template>
  <div>
    <div class="flex justify-between items-center mb-4">
      <h2 class="text-xl font-medium">Solicitudes</h2>
    </div>

    <div class="mb-4 flex flex-col sm:flex-row gap-2">
      <input v-model="q" placeholder="Buscar por nombre" class="flex-1 border px-3 py-2 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500" />
      <select v-model="status" class="flex-1 sm:flex-none sm:min-w-[180px] border px-3 py-2 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500">
        <option value="">Todos los estados</option>
        <option value="pending">Pendiente</option>
        <option value="approved">Aprobada</option>
        <option value="rejected">Rechazada</option>
        <option value="requires_information">Requiere información</option>
      </select>
      <button @click="fetch()" class="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 sm:min-w-[100px]">Filtrar</button>
    </div>
    <div v-if="loading" class="mb-4">Cargando...</div>
    <div v-if="error" class="text-red-600 mb-4">{{ error }}</div>

    <!-- Desktop Table -->
    <div v-if="!loading" class="hidden md:block overflow-x-auto">
      <table class="min-w-full divide-y divide-gray-200">
        <thead class="bg-gray-50">
          <tr>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Nombre</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Email</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">País</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Estado</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Riesgo</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Fecha</th>
            <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Acciones</th>
          </tr>
        </thead>
        <tbody class="bg-white divide-y divide-gray-200">
          <tr v-for="r in requests" :key="r.id" class="hover:bg-gray-50">
            <td class="px-6 py-4 whitespace-nowrap">
              <router-link :to="`/requests/${r.id}`" class="text-blue-600 hover:text-blue-800 font-medium">
                {{ r.full_name }}
              </router-link>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ r.email }}</td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ r.country }}</td>
            <td class="px-6 py-4 whitespace-nowrap">
              <span :class="getStatusColor(r.status)" class="inline-flex px-2 py-1 text-xs font-semibold rounded-full">
                {{ getStatusText(r.status) }}
              </span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap">
              <span :class="getRiskColor(r.risk_level)" class="inline-flex px-2 py-1 text-xs font-semibold rounded-full">
                {{ r.risk_level || 'N/A' }} ({{ r.risk_score || 0 }})
              </span>
            </td>
            <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ formatDate(r.created_at) }}</td>
            <td class="px-6 py-4 whitespace-nowrap text-sm font-medium">
              <div class="flex space-x-2">
                <router-link 
                  :to="`/requests/${r.id}`" 
                  class="inline-flex items-center justify-center px-6 py-2 border border-transparent text-sm leading-4 font-medium rounded-md bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 min-w-[80px]"
                  style="color: white !important;"
                >
                  Ver
                </router-link>
                <div class="relative inline-block text-left">
                  <button 
                    @click="toggleDropdown(r.id)" 
                    class="inline-flex items-center px-3 py-1 border border-gray-300 text-xs leading-4 font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
                  >
                    Estado
                  </button>
                  <div 
                    v-if="dropdownOpen === r.id" 
                    class="origin-top-right absolute right-0 mt-2 w-48 rounded-md shadow-lg bg-white ring-1 ring-black ring-opacity-5 z-10"
                  >
                    <div class="py-1">
                      <button 
                        v-if="r.status !== 'approved'"
                        @click="changeStatus(r, 'approved')" 
                        class="block w-full text-left px-4 py-2 text-sm text-gray-700 hover:bg-gray-100"
                      >
                        Aprobar
                      </button>
                      <button 
                        v-if="r.status !== 'rejected'"
                        @click="changeStatus(r, 'rejected')" 
                        class="block w-full text-left px-4 py-2 text-sm text-gray-700 hover:bg-gray-100"
                      >
                        Rechazar
                      </button>
                      <button 
                        v-if="r.status !== 'requires_information'"
                        @click="changeStatus(r, 'requires_information')" 
                        class="block w-full text-left px-4 py-2 text-sm text-gray-700 hover:bg-gray-100"
                      >
                        Solicitar Info
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Mobile Cards -->
    <div v-if="!loading" class="md:hidden space-y-4">
      <div v-for="r in requests" :key="r.id" class="bg-white border border-gray-200 rounded-lg p-4 shadow-sm">
        <div class="flex justify-between items-start mb-2">
          <router-link :to="`/requests/${r.id}`" class="text-lg font-medium text-blue-600 hover:text-blue-800">
            {{ r.full_name }}
          </router-link>
          <span :class="getStatusColor(r.status)" class="inline-flex px-2 py-1 text-xs font-semibold rounded-full">
            {{ getStatusText(r.status) }}
          </span>
        </div>
        <div class="space-y-1 text-sm text-gray-600">
          <div><strong>Email:</strong> {{ r.email }}</div>
          <div><strong>País:</strong> {{ r.country }}</div>
          <div><strong>Riesgo:</strong> 
            <span :class="getRiskColor(r.risk_level)" class="inline-flex px-2 py-1 text-xs font-semibold rounded-full ml-1">
              {{ r.risk_level || 'N/A' }} ({{ r.risk_score || 0 }})
            </span>
          </div>
          <div><strong>Fecha:</strong> {{ formatDate(r.created_at) }}</div>
        </div>
        <div class="mt-3 flex space-x-2">
          <router-link 
            :to="`/requests/${r.id}`" 
            class="inline-flex items-center justify-center px-6 py-2 border border-transparent text-sm leading-4 font-medium rounded-md bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 min-w-[120px]"
            style="color: white !important;"
          >
            Ver Detalle
          </router-link>
          <div class="relative inline-block text-left">
            <button 
              @click="toggleDropdown(r.id)" 
              class="inline-flex items-center px-3 py-1 border border-gray-300 text-xs leading-4 font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500"
            >
              Cambiar Estado
            </button>
            <div 
              v-if="dropdownOpen === r.id" 
              class="origin-top-right absolute right-0 mt-2 w-48 rounded-md shadow-lg bg-white ring-1 ring-black ring-opacity-5 z-10"
            >
              <div class="py-1">
                <button 
                  v-if="r.status !== 'approved'"
                  @click="changeStatus(r, 'approved')" 
                  class="block w-full text-left px-4 py-2 text-sm text-gray-700 hover:bg-gray-100"
                >
                  Aprobar
                </button>
                <button 
                  v-if="r.status !== 'rejected'"
                  @click="changeStatus(r, 'rejected')" 
                  class="block w-full text-left px-4 py-2 text-sm text-gray-700 hover:bg-gray-100"
                >
                  Rechazar
                </button>
                <button 
                  v-if="r.status !== 'requires_information'"
                  @click="changeStatus(r, 'requires_information')" 
                  class="block w-full text-left px-4 py-2 text-sm text-gray-700 hover:bg-gray-100"
                >
                  Solicitar Info
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div v-if="!loading && requests.length === 0" class="mt-4">No se encontraron solicitudes.</div>

  </div>
</template>

<script setup lang="ts">
import { listRequests, updateStatus } from '@/api'
import { ref, onMounted, onUnmounted } from 'vue'


const requests = ref([] as any[])
const q = ref('')
const status = ref('')
const loading = ref(false)
const error = ref('')
const dropdownOpen = ref<number | null>(null)
const updating = ref(false)

function formatDate(d: string | null | undefined) {
  if (!d) return ''
  return new Date(d).toLocaleString()
}

function getStatusColor(status: string) {
  const colors = {
    pending: 'bg-yellow-100 text-yellow-800',
    approved: 'bg-green-100 text-green-800',
    rejected: 'bg-red-100 text-red-800',
    requires_information: 'bg-blue-100 text-blue-800'
  }
  return colors[status as keyof typeof colors] || 'bg-gray-100 text-gray-800'
}

function getStatusText(status: string) {
  const texts = {
    pending: 'Pendiente',
    approved: 'Aprobada',
    rejected: 'Rechazada',
    requires_information: 'Requiere Info'
  }
  return texts[status as keyof typeof texts] || status
}

function getRiskColor(level: string) {
  const colors = {
    bajo: 'bg-green-100 text-green-800',
    medio: 'bg-yellow-100 text-yellow-800',
    alto: 'bg-red-100 text-red-800'
  }
  return colors[level as keyof typeof colors] || 'bg-gray-100 text-gray-800'
}

function toggleDropdown(id: number) {
  dropdownOpen.value = dropdownOpen.value === id ? null : id
}

function closeDropdown() {
  dropdownOpen.value = null
}

async function changeStatus(request: any, newStatus: string) {
  if (updating.value) return
  
  const statusTexts: Record<string, string> = {
    approved: 'Aprobada',
    rejected: 'Rechazada',
    requires_information: 'Requiere Información'
  }
  
  const confirmed = confirm(`¿Confirmas cambiar el estado de "${request.full_name}" a "${statusTexts[newStatus]}"?`)
  if (!confirmed) {
    closeDropdown()
    return
  }
  
  updating.value = true
  try {
    await updateStatus(request.id, newStatus)
    // Update the request in the list
    const index = requests.value.findIndex(r => r.id === request.id)
    if (index !== -1) {
      requests.value[index].status = newStatus
    }
    closeDropdown()
  } catch (err: any) {
    error.value = err?.message || 'Error actualizando estado.'
  } finally {
    updating.value = false
  }
}

function handleClickOutside(event: Event) {
  if (dropdownOpen.value && !(event.target as Element)?.closest('.relative')) {
    closeDropdown()
  }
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

onMounted(() => {
  fetch()
  document.addEventListener('click', handleClickOutside)
})

onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
})
</script>
