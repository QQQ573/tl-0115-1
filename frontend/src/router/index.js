import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/', redirect: '/students' },
  { path: '/students', component: () => import('../views/Students.vue') },
  { path: '/students/:id', component: () => import('../views/StudentDetail.vue') },
  { path: '/camps', component: () => import('../views/Camps.vue') },
  { path: '/enrollments', component: () => import('../views/Enrollments.vue') }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
