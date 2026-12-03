import { Canvas, useFrame, useThree } from '@react-three/fiber'
import { useTexture } from '@react-three/drei'
import { EffectComposer, Bloom, Vignette } from '@react-three/postprocessing'
import { Suspense, useEffect, useMemo, useRef } from 'react'
import * as THREE from 'three'
import { SCENES, SCENE, FLY, SPACING, HOLD, TOTAL, type Scene, type Layer, type Particle } from './scenes'
import { Overlay, updateOverlay } from './Overlay'

const FOV = 40, TAN = Math.tan((FOV / 2) * Math.PI / 180), ASPECT = 9 / 16
const capture = new URLSearchParams(location.search).has('capture')
export const T = { t: capture ? 0 : 0 }
const ease = (x: number) => (x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2)
const clamp = (x: number) => Math.min(1, Math.max(0, x))
const DRIFT = .22
export const startOf = (i: number) => (i === 0 ? 1.8 : FLY)
const zHold = (i: number) => -i * SPACING + HOLD
function camZ(t: number) {
  const i = Math.min(SCENES.length - 1, Math.floor(t / SCENE)), u = t - i * SCENE
  if (i === 0) return u < 1.8 ? THREE.MathUtils.lerp(zHold(0) + 4.5, zHold(0), ease(u / 1.8)) : zHold(0) - DRIFT * (u - 1.8)
  const prevEnd = zHold(i - 1) - DRIFT * (SCENE - startOf(i - 1))
  return u < FLY ? THREE.MathUtils.lerp(prevEnd, zHold(i), ease(u / FLY)) : zHold(i) - DRIFT * (u - FLY)
}
/** 1 while a scene is on screen, fading to 0 as the camera leaves it (and before it is reached). */
function sceneOpacity(i: number, t: number) {
  const s = i * SCENE, next = s + SCENE
  if (t < s - 2 || t > next + FLY) return 0
  if (t >= next) return 1 - clamp((t - next) / (FLY * .7))
  return 1
}
const halfH = (d: number) => d * TAN

/* ---------- shared textures ---------- */
function glowTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d')!
  const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.35, 'rgba(255,255,255,.45)'); r.addColorStop(1, 'rgba(255,255,255,0)')
  g.fillStyle = r; g.fillRect(0, 0, 128, 128); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t
}
function skyTexture(s: Scene) {
  const c = document.createElement('canvas'); c.width = 64; c.height = 512; const g = c.getContext('2d')!
  const lin = g.createLinearGradient(0, 0, 0, 512); const [a, b, d] = s.sky
  lin.addColorStop(0, a); lin.addColorStop(d ? .6 : 1, b); if (d) lin.addColorStop(1, d); g.fillStyle = lin; g.fillRect(0, 0, 64, 512)
  if (s.glow) { const r = g.createRadialGradient(32, 150, 0, 32, 150, 260); r.addColorStop(0, s.glow + (s.dark ? '55' : 'AA')); r.addColorStop(1, s.glow + '00'); g.fillStyle = r; g.fillRect(0, 0, 64, 512) }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t
}
const GLOW = typeof document !== 'undefined' ? glowTexture() : null

/* ---------- a flat illustrated layer ---------- */
function Plane({ tex, w, pos, glow = 1, mats, flipX = false, order = 0 }: { tex: THREE.Texture; w: number; pos: [number, number, number]; glow?: number; mats: THREE.Material[]; flipX?: boolean; order?: number }) {
  const img = tex.image as { width: number; height: number }, h = w * img.height / img.width
  const mat = useMemo(() => { const m = new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, toneMapped: glow === 1 }); m.color.setScalar(glow); mats.push(m); return m }, [tex, glow, mats])
  return <mesh position={pos} scale={[flipX ? -w : w, h, 1]} material={mat} renderOrder={order}><planeGeometry /></mesh>
}
function layerPos(l: Layer, tex: THREE.Texture): [number, number, number] {
  const img = tex.image as { width: number; height: number }, h = l.w * img.height / img.width, z = l.z ?? 0, hh = halfH(HOLD - z - 1)
  const y = l.anchor === 'bottom' ? -hh + h / 2 - .05 : l.anchor === 'top' ? hh - h / 2 + .05 : (l.y ?? 0)
  return [l.x ?? 0, y, z]
}

/* ---------- particles (positions are pure functions of time, so recording is deterministic) ---------- */
function Particles({ kind, mats }: { kind: Particle; mats: THREE.Material[] }) {
  const ref = useRef<THREE.InstancedMesh>(null)
  const conf = {
    petals: { n: 26, cols: ['#F3A83B', '#F07A2B', '#E7A3B5', '#FFFDF3'], size: [.13, .09], add: false },
    marigold: { n: 34, cols: ['#F3A83B', '#F07A2B', '#F9C74F'], size: [.14, .1], add: false },
    confetti: { n: 48, cols: ['#FFD36B', '#FF6FA0', '#9FE3D6', '#B9A2FF'], size: [.06, .13], add: false },
    fireflies: { n: 30, cols: ['#FFE58A'], size: [.16, .16], add: true },
    embers: { n: 30, cols: ['#FFC266', '#FF8A1E'], size: [.08, .08], add: true },
    fireworks: { n: 72, cols: ['#FFD27A', '#FF8FB0', '#9FE3D6'], size: [.1, .1], add: true },
    none: { n: 0, cols: ['#fff'], size: [0, 0], add: false },
  }[kind]
  const seeds = useMemo(() => Array.from({ length: conf.n }, (_, i) => ({ a: Math.random(), b: Math.random(), c: Math.random(), d: Math.random(), i })), [conf.n])
  const mat = useMemo(() => {
    const m = new THREE.MeshBasicMaterial({ transparent: true, depthWrite: false, toneMapped: !conf.add, map: conf.add ? GLOW : null, blending: conf.add ? THREE.AdditiveBlending : THREE.NormalBlending, side: THREE.DoubleSide })
    mats.push(m); return m
  }, [conf.add, mats])
  useEffect(() => { const m = ref.current; if (!m) return; const c = new THREE.Color(); seeds.forEach((s, i) => { c.set(conf.cols[i % conf.cols.length]); if (conf.add) c.multiplyScalar(2.2); m.setColorAt(i, c) }); if (m.instanceColor) m.instanceColor.needsUpdate = true }, [seeds, conf])
  const o = useMemo(() => new THREE.Object3D(), [])
  useFrame(() => {
    const m = ref.current; if (!m) return; const t = T.t
    seeds.forEach((s, i) => {
      let x = 0, y = 0, z = 1 + s.c * 4, sc = 1, rz = 0, rx = 0
      if (kind === 'petals' || kind === 'marigold' || kind === 'confetti') {
        const per = 6 + s.b * 6, p = ((t / per + s.a) % 1); y = 5.4 - p * 10.8; x = (s.d - .5) * 5 + Math.sin(t * .9 + i) * .35; rz = t * (1 + s.b * 2) + i; rx = t * 1.7 + i
      } else if (kind === 'fireflies') {
        x = (s.a - .5) * 5 + Math.sin(t * .6 + i) * .4; y = (s.b - .5) * 7 + Math.cos(t * .5 + i * 2) * .4; sc = .5 + .5 * Math.sin(t * 2.4 + i * 3)
      } else if (kind === 'embers') {
        const p = ((t / (2.2 + s.b * 1.6) + s.a) % 1); x = (s.d - .5) * .9 + Math.sin(t * 2 + i) * .15 * p; y = -3.7 + p * 3.4; z = .6 + s.c * .6; sc = 1 - p
      } else if (kind === 'fireworks') {
        const burst = i % 3, k = Math.floor(i / 3), per = 3.2, p = (((t + burst * 1.1) / per) % 1), ang = k / 24 * Math.PI * 2
        const cx = [-1.1, 1.2, .2][burst], cy = [2.6, 2.1, 3.3][burst], r = ease(clamp(p / .5)) * (.9 + (k % 2) * .25)
        x = cx + Math.cos(ang) * r; y = cy + Math.sin(ang) * r - p * p * .5; z = -1; sc = p < .05 ? 0 : 1 - clamp((p - .45) / .4)
      }
      o.position.set(x, y, z); o.rotation.set(rx, 0, rz); o.scale.set(conf.size[0] * sc, conf.size[1] * sc, 1); o.updateMatrix(); m.setMatrixAt(i, o.matrix)
    })
    m.instanceMatrix.needsUpdate = true
  })
  if (!conf.n) return null
  return <instancedMesh ref={ref} args={[undefined, mat, conf.n]} frustumCulled={false} renderOrder={5}><planeGeometry /></instancedMesh>
}

/* ---------- hanging lanterns (swing; optional light-up timing) ---------- */
function Lantern({ tex, x, top, drop, w, mats, lightAt, i }: { tex: THREE.Texture; x: number; top: number; drop: number; w: number; mats: THREE.Material[]; lightAt?: number; i: number }) {
  const g = useRef<THREE.Group>(null), img = tex.image as { width: number; height: number }, h = w * img.height / img.width
  const mat = useMemo(() => { const m = new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, toneMapped: false }); mats.push(m); return m }, [tex, mats])
  const glow = useMemo(() => { const m = new THREE.MeshBasicMaterial({ map: GLOW, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }); m.color.set('#FFB45A'); mats.push(m); return m }, [mats])
  const chain = useMemo(() => { const m = new THREE.MeshBasicMaterial({ color: '#9A6E2E', transparent: true }); mats.push(m); return m }, [mats])
  const glowMesh = useRef<THREE.Mesh>(null)
  useFrame(() => {
    const t = T.t; if (g.current) g.current.rotation.z = Math.sin(t * 1.7 + i * 1.3) * .05
    const local = t % SCENE, on = lightAt === undefined ? 1 : clamp((local - lightAt) / .35)
    mat.color.setScalar(.45 + on * 1.05); if (glowMesh.current) glowMesh.current.scale.setScalar(Math.max(.0001, w * (2.2 + Math.sin(t * 7 + i) * .08) * on))
  })
  return (
    <group ref={g} position={[x, top, .3]} renderOrder={8}>
      <mesh position={[0, -drop / 2, 0]} scale={[.012, drop, 1]} material={chain} renderOrder={8}><planeGeometry /></mesh>
      <mesh ref={glowMesh} position={[0, -drop - h * .45, -.01]} material={glow} renderOrder={8}><planeGeometry /></mesh>
      <mesh position={[0, -drop - h / 2, 0]} scale={[w, h, 1]} material={mat} renderOrder={9}><planeGeometry /></mesh>
    </group>
  )
}

/* ---------- the red bird that lands by the kalash ---------- */
function Bird({ tex, mats }: { tex: THREE.Texture; mats: THREE.Material[] }) {
  const ref = useRef<THREE.Mesh>(null), img = tex.image as { width: number; height: number }, w = .42, h = w * img.height / img.width
  const mat = useMemo(() => { const m = new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false }); mats.push(m); return m }, [tex, mats])
  const curve = useMemo(() => new THREE.CubicBezierCurve3(new THREE.Vector3(3.2, -.6, 1.4), new THREE.Vector3(1.6, 3.8, 1), new THREE.Vector3(.4, 3.1, .7), new THREE.Vector3(-.5, 3.75, .5)), [])
  useFrame(() => {
    const t = T.t, p = ease(clamp((t - 1.4) / 2.6)), m = ref.current; if (!m) return
    m.position.copy(curve.getPoint(p)); const flying = p < 1
    m.scale.set(w * (flying ? -1 : 1), h * (flying ? .75 + .25 * Math.abs(Math.sin(t * 22)) : 1), 1); m.rotation.z = flying ? Math.sin(t * 3) * .12 : 0
    m.visible = t < SCENE + FLY
  })
  return <mesh ref={ref} material={mat} renderOrder={6}><planeGeometry /></mesh>
}

/* ---------- one scene: sky, gateway, layers, extras, particles ---------- */
const NAMES = ['garden', 'base', 'toran', 'urlis', 'henna', 'lights', 'dhol', 'fire', 'jhula', 'palace', 'kalash', 'jharokha', 'corner', 'pillar', 'bird',
  'lantern-gold', 'lantern-orange', 'lantern-green', 'lantern-pink']
function SceneGroup({ s, i, tx }: { s: Scene; i: number; tx: Record<string, THREE.Texture> }) {
  const group = useRef<THREE.Group>(null), mats = useMemo<THREE.Material[]>(() => [], [])
  const sky = useMemo(() => skyTexture(s), [s])
  const skyMat = useMemo(() => { const m = new THREE.MeshBasicMaterial({ map: sky, transparent: true, depthWrite: false }); mats.push(m); return m }, [sky, mats])
  const base = useRef(new Map<THREE.Material, number>())
  const glowMat = useMemo(() => { const m = new THREE.MeshBasicMaterial({ map: GLOW, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }); m.color.set('#FF9A3A'); mats.push(m); return m }, [mats])
  const fireGlow = useRef<THREE.Mesh>(null)
  useFrame(() => {
    const op = sceneOpacity(i, T.t); if (group.current) group.current.visible = op > 0
    mats.forEach(m => { if (!base.current.has(m)) base.current.set(m, (m as THREE.MeshBasicMaterial).opacity); (m as THREE.MeshBasicMaterial).opacity = base.current.get(m)! * op })
    if (fireGlow.current) { const f = 1 + Math.sin(T.t * 9) * .05 + Math.sin(T.t * 13.7) * .04; fireGlow.current.scale.set(4.2 * f, 3.2 * f, 1) }
  })
  useEffect(() => { group.current?.traverse(o => { if (o.userData.ob === undefined) { o.userData.ob = 1; o.renderOrder += (SCENES.length - i) * 100 } }) }, [i])
  const gd = 7, gh = halfH(gd), gw = gh * ASPECT
  return (
    <group ref={group} position={[0, 0, -i * SPACING]}>
      <mesh position={[0, 0, -8]} scale={[90, 90, 1]} material={skyMat} renderOrder={-10}><planeGeometry /></mesh>
      {s.layers.map((l, k) => <Plane key={k} tex={tx[l.src]} w={l.w} pos={layerPos(l, tx[l.src])} glow={l.glow} mats={mats} order={k} />)}
      {s.id === 'invite' && <Bird tex={tx.bird} mats={mats} />}
      {s.extra === 'lanterns3' && ['gold', 'orange', 'green'].map((c, k) => <Lantern key={k} i={k} tex={tx['lantern-' + c]} x={(k - 1) * 1.05} top={1.55} drop={[.35, .6, .35][k]} w={.62} mats={mats} lightAt={1.7 + k * .55} />)}
      {s.lanterns && s.lanterns.map((c, k) => <Lantern key={k} i={k} tex={tx['lantern-' + c]} x={(k - 2) * 1.05} top={halfH(HOLD - .3) - .2} drop={[.3, .7, .45, .8, .35][k]} w={.42} mats={mats} />)}
      {s.id === 'phere' && <mesh ref={fireGlow} position={[0, -3.4, .5]} material={glowMat} renderOrder={4}><planeGeometry /></mesh>}
      <Particles kind={s.particles} mats={mats} />
      {/* gateway the camera flies through: carved pillars + jasmine corners */}
      <Plane tex={tx.pillar} w={.62} pos={[-gw + .18, 0, gd]} mats={mats} order={20} />
      <Plane tex={tx.pillar} w={.62} pos={[gw - .18, 0, gd]} mats={mats} order={20} flipX />
      <Plane tex={tx.corner} w={1.5} pos={[-gw + .62, gh - .42, gd + .05]} mats={mats} order={21} />
      <Plane tex={tx.corner} w={1.5} pos={[gw - .62, gh - .42, gd + .05]} mats={mats} order={21} flipX />
    </group>
  )
}

function Rig() {
  const { camera, invalidate } = useThree()
  useEffect(() => {
    if (!capture) return
    const w = window as unknown as Record<string, unknown>
    w.__frame = (t: number) => new Promise<void>(res => { T.t = t; invalidate(); requestAnimationFrame(() => requestAnimationFrame(() => res())) })
    w.__total = TOTAL; w.__ready = true
  }, [invalidate])
  useFrame((_, dt) => {
    if (!capture) T.t = (T.t + Math.min(dt, .05)) % (TOTAL + 1)
    const t = Math.min(T.t, TOTAL - .001)
    camera.position.set(Math.sin(t * .35) * .08, Math.sin(t * .27) * .05, camZ(t)); camera.lookAt(0, 0, camZ(t) - 20)
    updateOverlay(T.t)
  }, -1)
  return null
}

function World() {
  const tx = useTexture(Object.fromEntries(NAMES.map(n => [n, `./layers/${n}.svg`]))) as Record<string, THREE.Texture>
  useMemo(() => Object.values(tx).forEach(t => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4 }), [tx])
  return <>{SCENES.map((s, i) => <SceneGroup key={s.id} s={s} i={i} tx={tx} />)}<Rig /></>
}

export default function Film() {
  return (
    <div className="stage">
      <Canvas frameloop={capture ? 'demand' : 'always'} dpr={capture ? 1 : [1, 2]} gl={{ preserveDrawingBuffer: capture, antialias: true }}
        camera={{ fov: FOV, near: .1, far: 120, position: [0, 0, HOLD + 4.5] }}>
        <color attach="background" args={['#FBF6EA']} />
        <Suspense fallback={null}><World /></Suspense>
        <EffectComposer multisampling={capture ? 4 : 0}>
          <Bloom mipmapBlur luminanceThreshold={.92} luminanceSmoothing={.15} intensity={.85} />
          <Vignette offset={.3} darkness={.35} />
        </EffectComposer>
      </Canvas>
      <Overlay />
    </div>
  )
}
