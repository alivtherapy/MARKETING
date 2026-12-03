// Film script: one entry per scene. Timing: every scene lasts SCENE seconds; the camera flies through the
// next gateway during the first FLY seconds. Copy follows the Shaadi LP (no claims; disclaimer on the end card).
export const SCENE = 4.6
export const FLY = 1.2
export const SPACING = 30 // world units between scenes along -z
export const HOLD = 14 // camera distance from a scene's art plane while holding

export type Particle = 'marigold' | 'fireflies' | 'confetti' | 'embers' | 'fireworks' | 'petals' | 'none'
export interface Layer { src: string; w: number; x?: number; y?: number; z?: number; anchor?: 'bottom' | 'top' | 'center'; glow?: number }
export interface Scene {
  id: string; kicker: string; title: string; em?: string; sub?: string
  sky: [string, string, string?]; glow?: string; dark?: boolean
  layers: Layer[]; particles: Particle; lanterns?: string[]; extra?: 'lanterns3' | 'diyas7' | 'cta' | 'logo'
}

export const SCENES: Scene[] = [
  { id: 'invite', kicker: "You're invited", title: 'Months of planning.', em: 'A week of functions.', sub: 'Every photo, every night.',
    sky: ['#FBF6EA', '#F6EAD0'], glow: '#FFE7B8', particles: 'petals',
    layers: [{ src: 'garden', w: 7.2, anchor: 'bottom', z: 0 }, { src: 'kalash', w: .7, y: 3.55, z: .4, anchor: 'center' }] },
  { id: 'lanterns', kicker: 'Your wedding week', title: 'What do you want', em: 'for the big week?',
    sky: ['#FBF6EA', '#F3E4C4'], glow: '#FFE0A8', particles: 'none', extra: 'lanterns3',
    layers: [{ src: 'jharokha', w: 4.6, y: -.6, z: 0, anchor: 'center' }, { src: 'base', w: 7.2, anchor: 'bottom', z: .6 }] },
  { id: 'haldi', kicker: 'Haldi · Glow', title: "Skin that's ready", em: 'before the haldi.', sub: 'We check what your skin runs on first, then add what helps.',
    sky: ['#FFF5D6', '#FDE29A'], glow: '#FFF0B8', particles: 'marigold',
    layers: [{ src: 'toran', w: 7.6, anchor: 'top', z: .8 }, { src: 'urlis', w: 7.2, anchor: 'bottom', z: .4 }] },
  { id: 'mehendi', kicker: 'Mehendi · Energy', title: 'Hours of sitting.', em: 'Then the sangeet.', sub: 'Late nights back to back. We plan around every function.',
    sky: ['#1C2440', '#2B2A52', '#3B2B55'], glow: '#FF9A50', dark: true, particles: 'fireflies', lanterns: ['orange', 'gold', 'pink', 'gold', 'orange'],
    layers: [{ src: 'henna', w: 7.2, anchor: 'bottom', z: .4 }] },
  { id: 'sangeet', kicker: 'Sangeet · Weight management', title: 'Dance all night.', em: 'Feel strong in every outfit.', sub: 'Steady, measured in inches and energy.',
    sky: ['#2A0F35', '#1C0B26'], glow: '#FF6FA0', dark: true, particles: 'confetti',
    layers: [{ src: 'lights', w: 7.6, anchor: 'top', z: .8, glow: 1.6 }, { src: 'dhol', w: 7.2, anchor: 'bottom', z: .4 }] },
  { id: 'phere', kicker: 'Saat phere · Your plan', title: 'Seven steps,', em: 'timed to your date.', sub: 'Last session 5 to 7 days before the first function.',
    sky: ['#6E1424', '#4A0A16', '#3A0912'], glow: '#FFA040', dark: true, particles: 'embers', extra: 'diyas7',
    layers: [{ src: 'fire', w: 7.2, anchor: 'bottom', z: .4, glow: 1.3 }] },
  { id: 'family', kicker: 'The family', title: 'Safe first.', em: 'Bring the whole family.', sub: 'Bride, groom, parents, the bridal party.',
    sky: ['#FBF6EA', '#F3E2C8'], glow: '#FFD9B8', particles: 'petals',
    layers: [{ src: 'jhula', w: 7.2, anchor: 'bottom', z: .4 }] },
  { id: 'reception', kicker: "Who's looking after you", title: 'Doctors first.', em: 'Then the drips.', sub: 'ALIV Regenerative Wellness · Pune · Mumbai',
    sky: ['#123532', '#0D2826'], glow: '#FFE0A0', dark: true, particles: 'fireworks', extra: 'logo',
    layers: [{ src: 'palace', w: 7.2, anchor: 'bottom', z: .4, glow: 1.2 }] },
  { id: 'rsvp', kicker: 'Shubh Vivah · RSVP', title: 'Plan your wedding week', em: "with ALIV's doctors.", sub: 'Glow · Energy · Weight management',
    sky: ['#7A1426', '#4A0A16'], glow: '#F2C200', dark: true, particles: 'petals', extra: 'cta',
    layers: [{ src: 'garden', w: 5.6, anchor: 'bottom', z: .2 }] },
]
export const TOTAL = SCENES.length * SCENE
