import { createApp } from 'vue'
import { createPinia } from 'pinia'
import App from './App.vue'
import router from './router' // <- подключаем роутер

const app = createApp(App)

app.use(createPinia())
app.use(router) // <- используем роутер
app.mount('#app')
