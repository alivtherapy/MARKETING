import type { JobKey } from './data'

/* AI asset files (RunPod run, Dec 2026) live next to the bundle in explorer/assets/.
   The page can override the base (window.CX3D_BASE) or hand in data URLs (window.CX3D_ASSETS, used by the preview). */
export function asset(path: string): string {
  const w = window as unknown as { CX3D_ASSETS?: Record<string, string>; CX3D_BASE?: string }
  return w.CX3D_ASSETS?.[path] ?? (w.CX3D_BASE ?? './explorer/') + path
}

/* Wan 2.2 loop (4 s) + FLUX still used as its poster, per job. */
const FILE: Record<JobKey, string> = {
  energy: 'energy', dna: 'dna', sirt: 'sirtuins', auto: 'autophagy', sen: 'senescence', redox: 'redox', clock: 'clock', inf: 'inflammation',
}
export const loopOf = (k: JobKey) => asset(`assets/loops/${FILE[k]}.mp4`)
export const posterOf = (k: JobKey) => asset(`assets/scenes/${FILE[k]}-900.webp`)
export const LOOP_MS = 4040
