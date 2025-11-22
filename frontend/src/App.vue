<template>
  <div class="min-h-screen bg-gray-100 p-6">
    <header class="max-w-4xl mx-auto mb-6 flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-semibold">Backoffice</h1>
        <p class="text-sm text-gray-600">Prueba</p>
      </div>
      <nav>
        <ul class="flex gap-3">
          <li>
            <router-link to="/" class="px-3 py-1 rounded hover:bg-gray-200" active-class="font-semibold text-blue-600">Solicitudes</router-link>
          </li>
          <li>
            <router-link to="/create" class="px-3 py-1 rounded hover:bg-gray-200" active-class="font-semibold text-blue-600">Nueva solicitud</router-link>
          </li>
        </ul>
      </nav>
    </header>
    <main class="max-w-4xl mx-auto bg-white p-6 rounded shadow">
      <router-view />
    </main>
  </div>
</template>

<script setup lang="ts"></script>
