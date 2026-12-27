import './assets/main.css'

import { createApp } from 'vue'
import App from './App.vue'
import router from './router'
import axios from 'axios'

const app = createApp(App)

// Адрес, где запущен FastAPI-сервер.
// Локально (npm run dev) используется 127.0.0.1:8000.
// В Docker адрес задаётся переменной VITE_BACKEND_URL: в dev это
// http://127.0.0.1:8000, в prod это "/" (запросы идут на nginx фронтенда,
// который проксирует /api на backend внутри docker-сети).
const BACKEND_URL = import.meta.env.VITE_BACKEND_URL ?? 'http://127.0.0.1:8000'

app.use(router)
app.mount('#app')
