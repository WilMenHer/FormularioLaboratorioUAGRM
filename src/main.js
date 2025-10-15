import { createApp } from 'vue'
import './style.css'
import App from './App.vue'
import router from './router'
import { createPinia } from 'pinia'
import PrimeVue from 'primevue/config'
import 'primeflex/primeflex.css'
import 'primeicons/primeicons.css'
import Aura from '@primevue/themes/aura'
import ToastService from 'primevue/toastservice'
import Toast from 'primevue/toast'

const pinia = createPinia()

const app = createApp(App)

app.use(router)
app.use(pinia)
app.use(PrimeVue, {
  theme: {
    preset: Aura,
    options: {
      prefix: 'p',
      darkModeSelector: '.my-dark-theme',
      cssLayer: false,
    },
    colors: {
      primary: {
        50: '{teal.50}',
        100: '{teal.100}',
        200: '{teal.200}',
        300: '{teal.300}',
        400: '{teal.400}',
        500: '{teal.500}',
        600: '{teal.600}',
        700: '{teal.700}',
        800: '{teal.800}',
        900: '{teal.900}',
      },
      surface: {
        0: '{stone.0}',
        50: '{stone.50}',
        100: '{stone.100}',
        200: '{stone.200}',
        300: '{stone.300}',
        400: '{stone.400}',
        500: '{stone.500}',
        600: '{stone.600}',
        700: '{stone.700}',
        800: '{stone.800}',
        900: '{stone.900}',
      },
    },
  },
})

app.use(ToastService)

app.component('Toast', Toast)

app.mount('#app')
