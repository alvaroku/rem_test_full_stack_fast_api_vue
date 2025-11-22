import RequestCreate from '@/pages/RequestCreate.vue'
import RequestDetail from '@/pages/RequestDetail.vue'
import RequestsList from '@/pages/RequestsList.vue'
import { createWebHistory } from 'vue-router'
import { createRouter } from 'vue-router'

const routes = [
  { path: '/', name: 'list', component: RequestsList },
  { path: '/create', name: 'create', component: RequestCreate },
  { path: '/requests/:id', name: 'detail', component: RequestDetail },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
