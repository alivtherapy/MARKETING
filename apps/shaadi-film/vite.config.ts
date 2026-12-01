import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'
// Shaadi film: a 3D motion-graphic version of the Shaadi LP (9 scenes, ~41 s). `npm run dev` to watch,
// `node ../../tools/record_shaadi_film.mjs` to record a 9:16 MP4 from `npm run preview`.
export default defineConfig({ plugins: [react()], base: './', build: { target: 'es2020', outDir: 'dist' } })
