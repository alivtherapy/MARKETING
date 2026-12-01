// Records apps/shaadi-film to a 9:16 MP4 (1080x1920, 30 fps), frame by frame (deterministic).
// Usage: (cd apps/shaadi-film && npm run build && npm run preview &) ; node tools/record_shaadi_film.mjs out.mp4
import { createRequire } from 'module'; import { spawn } from 'child_process'
const { chromium } = createRequire(import.meta.url)('playwright')
const out = process.argv[2] || 'shaadi-film.mp4', FPS = 30, TAIL = 1.5
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] })
const p = await b.newPage({ viewport: { width: 540, height: 960 }, deviceScaleFactor: 2 })
await p.goto('http://localhost:4174/?capture=1'); await p.waitForFunction(() => window.__ready, null, { timeout: 60000 }); await p.waitForTimeout(1000)
const total = await p.evaluate(() => window.__total), n = Math.round((total + TAIL) * FPS)
const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'medium', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] })
const t0 = Date.now()
for (let f = 0; f < n; f++) {
  await p.evaluate(t => window.__frame(t), Math.min(f / FPS, total - 0.001))
  ff.stdin.write(await p.screenshot({ type: 'jpeg', quality: 93 }))
  if (f % 150 === 0) console.log(`frame ${f}/${n} ${((Date.now() - t0) / 1000).toFixed(0)}s`)
}
ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('done', out, ((Date.now() - t0) / 1000).toFixed(0) + 's')
