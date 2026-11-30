import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// base relativa ('./'): el mismo build funciona en el dominio propio (https://pct.si593.com/)
// y en la URL de GitHub Pages (/Personal-Code-Trainer/). La app no usa rutas del servidor
// (la navegación es por estado y #hash), así que no hace falta fijar el nombre del repo.
export default defineConfig({
  plugins: [react()],
  base: './',
})
