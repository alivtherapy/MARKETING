import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { defineConfig } from 'vite'

// `npm run dev` serves a test page; `npm run build` writes one ES module + one CSS file
// straight into the NAD+ landing page folder, loaded lazily by the page.
export default defineConfig(({ command }) => ({
  plugins: [react(), tailwindcss()],
  publicDir: command === 'serve' ? 'public' : false,
  build: {
    outDir: '../../landing-pages/lp-nad/explorer',
    emptyOutDir: false, // explorer/assets holds the RunPod models, stills and loops
    target: 'es2020',
    cssCodeSplit: false,
    rolldownOptions: {
      input: 'src/embed.tsx',
      preserveEntrySignatures: 'exports-only',
      output: { entryFileNames: 'cell-explorer.js', assetFileNames: 'cell-explorer.[ext]', codeSplitting: false },
    },
  },
}))
