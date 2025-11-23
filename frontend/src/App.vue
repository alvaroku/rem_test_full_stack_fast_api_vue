<template>
  <div class="min-h-screen bg-gray-50">

    <header class="bg-white shadow-sm border-b">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="flex justify-between items-center h-16">
         
          <div class="flex-shrink-0">
            <h1 class="text-2xl font-bold text-gray-900">REM KYC</h1>
            <p class="text-xs text-gray-500">Sistema de Verificación</p>
          </div>
          

          <nav class="hidden md:block">
            <div class="flex space-x-4">
              <router-link 
                to="/" 
                class="px-3 py-2 rounded-md text-sm font-medium transition-colors hover:bg-gray-100" 
                active-class="bg-blue-100 text-blue-700"
              >
                Solicitudes
              </router-link>
              <router-link 
                to="/create" 
                class="px-3 py-2 rounded-md text-sm font-medium transition-colors hover:bg-gray-100" 
                active-class="bg-blue-100 text-blue-700"
              >
                Nueva Solicitud
              </router-link>
            </div>
          </nav>
          

          <div class="md:hidden">
            <button @click="mobileMenuOpen = !mobileMenuOpen" class="p-2 rounded-md hover:bg-gray-100">
              <svg class="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16" />
              </svg>
            </button>
          </div>
        </div>
        
        <div v-show="mobileMenuOpen" class="md:hidden border-t border-gray-200">
          <div class="px-2 pt-2 pb-3 space-y-1">
            <router-link 
              to="/" 
              @click="mobileMenuOpen = false"
              class="block px-3 py-2 rounded-md text-base font-medium hover:bg-gray-100" 
              active-class="bg-blue-100 text-blue-700"
            >
              Solicitudes
            </router-link>
            <router-link 
              to="/create" 
              @click="mobileMenuOpen = false"
              class="block px-3 py-2 rounded-md text-base font-medium hover:bg-gray-100" 
              active-class="bg-blue-100 text-blue-700"
            >
              Nueva Solicitud
            </router-link>
          </div>
        </div>
      </div>
    </header>
    
    <main class="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
      <div class="bg-white rounded-lg shadow-sm p-6">
        <router-view />
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'

const mobileMenuOpen = ref(false)
</script>
