<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { categories } from '../data/content'
import ServiceCard from '../components/ServiceCard.vue'
import ContactBanner from '../components/ContactBanner.vue'
const route = useRoute()
const category = computed(() => categories.find(item => item.slug === route.params.slug))
</script>
<template><section class="page-heading"><RouterLink class="text-link" :to="category ? '/services' : '/'">← {{ category ? 'Все услуги' : 'Главная' }}</RouterLink><span class="eyebrow">ЭКСПЕРТИЗА ZERO</span><h1>{{ category ? category.title : 'Ваши задачи. Наши решения.' }}</h1><p>{{ category ? category.description : 'Подключаемся на любом этапе: от первой идеи до развития готового продукта.' }}</p></section><section class="section page-content"><template v-if="category"><div class="detail-grid"><article v-for="(service, index) in category.services" :key="service[0]"><span class="eyebrow orange">0{{ index + 1 }}</span><h2>{{ service[0] }}</h2><p>{{ service[1] }}</p><RouterLink class="text-link" :to="{ path: '/contact', query: { service: service[0] } }">Обсудить задачу ↗</RouterLink></article></div><h2 class="process-title">Как мы работаем</h2><div class="process-grid"><div v-for="(step, index) in ['Изучаем задачу', 'Проектируем решение', 'Разрабатываем и проверяем', 'Запускаем и развиваем']" :key="step"><span class="orange">0{{ index + 1 }}</span><h3>{{ step }}</h3></div></div></template><div v-else class="services-grid"><ServiceCard v-for="(item, index) in categories" :key="item.slug" :category="item" :index="index" /></div></section><ContactBanner /></template>
