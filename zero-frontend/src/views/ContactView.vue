<script setup>
import { computed, ref } from 'vue'
import { useRoute } from 'vue-router'
const route = useRoute()
const name = ref('')
const contact = ref('')
const message = ref(route.query.service ? `Интересует услуга: ${route.query.service}. ` : '')
const prepared = ref(false)
const copied = ref(false)
const copyError = ref(false)
const brief = computed(() => `Имя: ${name.value}\nКонтакт: ${contact.value}\nЗадача: ${message.value}`)
async function copy() { try { await navigator.clipboard.writeText(brief.value); copied.value = true; copyError.value = false } catch { copyError.value = true } }
</script>
<template><section class="page-heading"><span class="eyebrow">ДАВАЙТЕ ЗНАКОМИТЬСЯ</span><h1>Начнём с вашей идеи.</h1><p>Несколько слов о задаче — первый шаг к будущему проекту.</p></section><section class="section page-content contact-layout"><aside><h2>Хорошие проекты начинаются с разговора.</h2><p>Расскажите, что хотите создать, для кого и в какие сроки. Если готового технического задания нет — начнём с идеи.</p><div class="notice">Сейчас это прототип: форма подготавливает текст обращения, но не отправляет его. Контакты студии добавим позже.</div></aside><form @submit.prevent="prepared = true; copied = false" @input="prepared = false; copied = false"><label>Как к вам обращаться<input v-model="name" required maxlength="100" autocomplete="name" placeholder="Ваше имя"></label><label>Как с вами связаться<input v-model="contact" required maxlength="150" placeholder="Email, телефон или Telegram"></label><label>Расскажите о проекте<textarea v-model="message" required minlength="10" maxlength="5000" rows="5" placeholder="Что хотите сделать? Какую задачу нужно решить?"></textarea></label><button class="button" type="submit">Подготовить обращение ↗</button><div v-if="prepared" class="notice" role="status"><h3>Текст готов. Обращение не отправлено.</h3><pre>{{ brief }}</pre><button class="text-link" type="button" @click="copy">{{ copied ? 'Скопировано ✓' : 'Скопировать текст ↗' }}</button><p v-if="copyError">Выделите текст выше и скопируйте вручную: автоматическое копирование недоступно.</p></div></form></section></template>
