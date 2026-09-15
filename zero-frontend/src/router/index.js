import { createRouter, createWebHistory } from 'vue-router'
import { categories, projects } from '../data/content'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  scrollBehavior(to, from, savedPosition) { return savedPosition || { top: 0 } },
  routes: [
    { path: '/', component: () => import('../views/HomeView.vue'), meta: { title: 'IT-студия полного цикла' } },
    { path: '/services', component: () => import('../views/ServicesView.vue'), meta: { title: 'Все услуги' } },
    { path: '/services/:slug', component: () => import('../views/ServicesView.vue'), meta: { title: 'Услуги' } },
    { path: '/projects', component: () => import('../views/ProjectsView.vue'), meta: { title: 'Наши проекты' } },
    { path: '/projects/:slug', component: () => import('../views/ProjectView.vue'), meta: { title: 'Проект' } },
    { path: '/contact', component: () => import('../views/ContactView.vue'), meta: { title: 'Обсудить проект' } },
    { path: '/:pathMatch(.*)*', component: () => import('../views/NotFoundView.vue'), meta: { title: 'Страница не найдена' } },
  ],
})

router.beforeEach(to => {
  if (to.path.startsWith('/services/') && !categories.some(item => item.slug === to.params.slug)) return '/404'
  if (to.path.startsWith('/projects/') && !projects.some(item => item.slug === to.params.slug)) return '/404'
})
router.afterEach(to => { document.title = `${to.meta.title || 'IT-студия'} — ZERO` })

export default router
