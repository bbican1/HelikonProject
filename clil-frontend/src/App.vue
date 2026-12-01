<template>
  <v-app>
    <app-layout v-if="!$route.meta.noLayout" />
    <router-view v-else />
  </v-app>
</template>

<script setup>
import { onMounted, watchEffect } from 'vue'
import { useRoute } from 'vue-router'
import AppLayout from '@/components/Layout/AppLayout.vue'
import { useAuthStore } from '@/stores/auth'
import { translate } from '@/locales'

const route = useRoute()
const authStore = useAuthStore()

watchEffect(() => {
  const title = route.meta.titleKey ? translate(route.meta.titleKey) : 'Helikon'
  document.title = title === 'Helikon' ? title : `${title} | Helikon`
})

onMounted(() => {
  authStore.initialize()
})
</script>

<style>
/* Globale Stile können hier oder in einer separaten CSS-Datei (z.B. assets/main.css) platziert werden */
body {
  font-family: 'Roboto', sans-serif; /* Beispiel: Standard-Schriftart setzen */
}

/* Stil für die Scrollbar (optional) */
::-webkit-scrollbar {
  width: 8px;
  height: 8px;
}
::-webkit-scrollbar-track {
  background: #f1f1f1;
}
::-webkit-scrollbar-thumb {
  background: #bdbdbd;
  border-radius: 4px;
}
::-webkit-scrollbar-thumb:hover {
  background: #888;
}
</style> 