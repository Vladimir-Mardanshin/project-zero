<script setup>
import { ref, watch } from 'vue'
import { useRoute } from 'vue-router'
const route = useRoute()
const open = ref(false)
watch(() => route.fullPath, () => { open.value = false })
</script>

<template>
  <header><RouterLink to="/" class="logo" aria-label="ZERO — главная">zero<span>.</span></RouterLink><button class="menu" @click="open = !open" :aria-expanded="open" aria-controls="nav">{{ open ? 'Закрыть ✕' : 'Меню ☰' }}</button><nav id="nav" :class="{ open }"><RouterLink to="/" exact-active-class="active">Главная</RouterLink><RouterLink to="/services" active-class="active">Все услуги</RouterLink><RouterLink to="/projects" active-class="active">Наши проекты</RouterLink></nav><RouterLink class="header-link" to="/contact">Обсудить проект ↗</RouterLink></header>
  <main id="main"><RouterView /></main>
  <footer><div class="footer-top"><RouterLink to="/" class="logo">zero<span>.</span></RouterLink><p>Технологии, которые двигают<br>ваш бизнес вперёд.</p><RouterLink to="/contact">Давайте знакомиться ↗</RouterLink></div><div class="footer-bottom"><span>© {{ new Date().getFullYear() }} ZERO. IT-студия</span><span>Прототип · контент демонстрационный</span><a href="#main">Наверх ↑</a></div></footer>
</template>

<style scoped></style>
