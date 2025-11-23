<template>
  <div class="max-w-4xl mx-auto">

    <div class="mb-6 flex items-center justify-between">
      <div>
        <h2 class="text-2xl font-bold text-gray-900">Detalle de Solicitud</h2>
        <p class="text-gray-600 mt-1">ID: {{ $route.params.id }}</p>
      </div>
      <router-link 
        to="/" 
        class="inline-flex items-center justify-center px-6 py-2 border border-gray-300 shadow-sm text-sm leading-4 font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 min-w-[150px]"
      >
        ← Volver al listado
      </router-link>
    </div>


    <div v-if="loading" class="text-center py-12">
      <div class="inline-block animate-spin rounded-full h-8 w-8 border-b-2 border-blue-600"></div>
      <p class="mt-2 text-gray-600">Cargando solicitud...</p>
    </div>


    <div v-else-if="request" class="space-y-6">
  
      <div class="bg-white border border-gray-200 rounded-lg p-6">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-lg font-medium text-gray-900">Estado Actual</h3>
          <span :class="getStatusColor(request.status)" class="inline-flex px-3 py-1 text-sm font-semibold rounded-full">
            {{ getStatusText(request.status) }}
          </span>
        </div>
        
        <div class="flex flex-wrap gap-3">
          <button 
            :disabled="updating || request.status === 'approved'" 
            @click="confirmChange('approved')" 
            class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-green-600 hover:bg-green-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-green-500 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            Aprobar
          </button>
          <button 
            :disabled="updating || request.status === 'rejected'" 
            @click="confirmChange('rejected')" 
            class="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-red-600 hover:bg-red-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-red-500 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            Rechazar
          </button>
          <button 
            :disabled="updating || request.status === 'requires_information'" 
            @click="confirmChange('requires_information')" 
            class="inline-flex items-center px-4 py-2 border border-gray-300 text-sm font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            Solicitar Información
          </button>
        </div>
      </div>


      <div class="bg-white border border-gray-200 rounded-lg p-6">
        <h3 class="text-lg font-medium text-gray-900 mb-4">Información Personal</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="space-y-1">
            <dt class="text-sm font-medium text-gray-500">Nombre Completo</dt>
            <dd class="text-sm text-gray-900">{{ request.full_name }}</dd>
          </div>
          <div class="space-y-1">
            <dt class="text-sm font-medium text-gray-500">Email</dt>
            <dd class="text-sm text-gray-900">{{ request.email }}</dd>
          </div>
          <div class="space-y-1">
            <dt class="text-sm font-medium text-gray-500">Teléfono</dt>
            <dd class="text-sm text-gray-900">{{ request.phone }}</dd>
          </div>
          <div class="space-y-1">
            <dt class="text-sm font-medium text-gray-500">País</dt>
            <dd class="text-sm text-gray-900">{{ request.country }}</dd>
          </div>
        </div>
      </div>

      <div class="bg-white border border-gray-200 rounded-lg p-6">
        <h3 class="text-lg font-medium text-gray-900 mb-4">Documentación</h3>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="space-y-1">
            <dt class="text-sm font-medium text-gray-500">Tipo de Documento</dt>
            <dd class="text-sm text-gray-900">{{ request.document_type }}</dd>
          </div>
          <div class="space-y-1">
            <dt class="text-sm font-medium text-gray-500">Número</dt>
            <dd class="text-sm text-gray-900 font-mono">{{ request.document_number }}</dd>
          </div>
          <div class="md:col-span-2 space-y-1" v-if="request.document_url">
            <dt class="text-sm font-medium text-gray-500">Imagen del Documento</dt>
            <dd>
              <a 
                :href="request.document_url" 
                target="_blank" 
                class="inline-flex items-center text-sm text-blue-600 hover:text-blue-800"
              >
                Ver documento
                <svg class="ml-1 h-4 w-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                </svg>
              </a>
            </dd>
          </div>
        </div>
      </div>

      <div class="bg-white border border-gray-200 rounded-lg p-6">
        <h3 class="text-lg font-medium text-gray-900 mb-4">Evaluación de Riesgo</h3>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div class="space-y-1">
            <dt class="text-sm font-medium text-gray-500">Puntuación</dt>
            <dd class="text-2xl font-bold text-gray-900">{{ request.risk_score || 0 }}</dd>
          </div>
          <div class="space-y-1">
            <dt class="text-sm font-medium text-gray-500">Nivel de Riesgo</dt>
            <dd>
              <span :class="getRiskColor(request.risk_level)" class="inline-flex px-3 py-1 text-sm font-semibold rounded-full">
                {{ request.risk_level || 'N/A' }}
              </span>
            </dd>
          </div>
          <div class="space-y-1">
            <dt class="text-sm font-medium text-gray-500">Fecha de Creación</dt>
            <dd class="text-sm text-gray-900">{{ formatDate(request.created_at) }}</dd>
          </div>
        </div>
      </div>


      <div v-if="error" class="rounded-md bg-red-50 p-4">
        <div class="flex">
          <div class="flex-shrink-0">
            <svg class="h-5 w-5 text-red-400" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd" />
            </svg>
          </div>
          <div class="ml-3">
            <p class="text-sm text-red-800">{{ error }}</p>
          </div>
        </div>
      </div>
    </div>


    <div v-else class="text-center py-12">
      <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
      </svg>
      <h3 class="mt-2 text-sm font-medium text-gray-900">Solicitud no encontrada</h3>
      <p class="mt-1 text-sm text-gray-500">La solicitud que buscas no existe o ha sido eliminada.</p>
    </div>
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
    requires_information: 'Requiere Información'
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

onMounted(load)
</script>
