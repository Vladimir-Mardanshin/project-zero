<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { projects } from '../data/content'
import ContactBanner from '../components/ContactBanner.vue'
const route = useRoute()
const project = computed(() => projects.find(item => item.slug === route.params.slug))
</script>
<template><template v-if="project"><section class="page-heading"><RouterLink class="text-link" to="/projects">← Все проекты</RouterLink><span class="eyebrow">{{ project.type }}</span><h1>{{ project.title }}</h1><p>{{ project.text }}</p><span class="demo-label">Демонстрационный кейс</span></section><section class="section page-content"><div :class="['project-art', 'project-cover', project.color]"><span>{{ project.subtitle }}</span><strong>{{ project.word }}</strong><i>↗</i></div><div class="case-details"><h2>Что входит в проект</h2><ul><li v-for="task in project.tasks" :key="task">{{ task }}</li></ul></div><p class="demo-note">Пример структуры кейса. Реальное описание, изображения и результаты добавим позже.</p></section><ContactBanner /></template></template>
