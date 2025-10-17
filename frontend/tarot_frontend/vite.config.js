import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  server: {
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: true,
        secure: false
      }
    }
  },
  test: {
    environment: "jsdom", // чтобы localStorage был доступен
    globals: true,
    setupFiles: "./tests/setup.js", // можно замокать что-то
  },
})
