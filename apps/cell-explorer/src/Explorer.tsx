import { useEffect, useMemo, useRef, useState } from 'react'
import { Canvas, useFrame, useThree } from '@react-three/fiber'
import { Html, OrbitControls } from '@react-three/drei'
import { EffectComposer, Bloom, Vignette } from '@react-three/postprocessing'
import * as THREE from 'three'
import { Cell } from './Cell'
import { OnCtx, SCENES } from './Details'
import { HOME, JOBS, type Job, type JobKey } from './data'
import { loopOf, posterOf, LOOP_MS } from './assets'

const playMs = (j: Job) => Math.max(j.cycle * 2000, LOOP_MS * 2)

type Phase = 'idle' | 'in' | 'play' | 'out'
const ZOOM_MS = 1300
const SCALE: Partial<Record<JobKey, number>> = { sen: 1.4, inf: 1.5 }
const LIFT = 0.6 /* scenes sit this far in front of the cell so nothing overlaps them */
const lift = (j: Job) => (j.key === 'clock' ? 0 : LIFT)

/* Moves the camera between the overview and each job; OrbitControls only while idle. */
function Rig({ job, phase }: { job: Job | null; phase: Phase }) {
  const { camera } = useThree()
  const look = useRef(new THREE.Vector3()), goal = useRef(new THREE.Vector3(...HOME)), aim = useRef(new THREE.Vector3())
  useFrame((_, dt) => {
    if (phase === 'idle') return
    const zoomed = job && (phase === 'in' || phase === 'play')
    if (zoomed) { const z = job!.target[2] + lift(job!); aim.current.set(job!.target[0], job!.target[1], z); goal.current.set(job!.target[0], job!.target[1], z + job!.dist) }
    else { aim.current.set(0, 0, 0); goal.current.set(...HOME) }
    const k = 1 - Math.exp(-3.2 * dt)
    camera.position.lerp(goal.current, k); look.current.lerp(aim.current, k); camera.lookAt(look.current)
  })
  return null
}

/* One job's scene, placed at its target, playing only while its phase is "play". */
function Scene({ job, active, start }: { job: Job; active: boolean; start: React.MutableRefObject<number> }) {
  const S = SCENES[job.key], g = useRef<THREE.Group>(null), clock = useThree(s => s.clock)
  const get = useMemo(() => () => { const t = clock.elapsedTime - start.current; return { t, p: (t % job.cycle) / job.cycle } }, [clock, job.cycle, start])
  useFrame((_, dt) => { if (!g.current) return; const s = g.current.scale.x, to = active ? (SCALE[job.key] ?? 1) : 0.001; g.current.scale.setScalar(s + (to - s) * (1 - Math.exp(-6 * dt))); g.current.visible = g.current.scale.x > 0.01 })
  const lens = job.key !== 'clock'
  return (
    <group ref={g} position={[job.target[0], job.target[1], job.target[2] + lift(job)]} scale={0.001}>
      {lens && <mesh position={[0, 0, -0.12]}><circleGeometry args={[job.dist * 1.1, 64]} /><meshBasicMaterial color="#03181A" transparent opacity={0.94} /></mesh>}
      <OnCtx.Provider value={active}><S get={get} /></OnCtx.Provider>
    </group>
  )
}

function Hotspots({ onPick, show }: { onPick: (k: JobKey) => void; show: boolean }) {
  return <>{JOBS.map((j, i) => j.key === 'clock' ? null : (
    <Html key={j.key} position={j.target} center zIndexRange={[20, 0]} style={{ opacity: show ? 1 : 0, pointerEvents: show ? 'auto' : 'none', transition: 'opacity .3s' }}>
      <button type="button" onClick={() => onPick(j.key)} aria-label={`Zoom into ${j.title}`}
        className="tw:relative tw:grid tw:size-7 tw:place-items-center tw:rounded-full tw:border tw:border-[#5FF2DF] tw:bg-[rgba(3,26,28,.6)] tw:text-[11px] tw:font-bold tw:text-[#C2E0DB] tw:cursor-pointer">
        <span className="tw:absolute tw:inset-0 tw:animate-ping tw:rounded-full tw:border tw:border-[#5FF2DF] tw:opacity-40" />{i + 1}
      </button>
    </Html>))}</>
}

export default function Explorer() {
  const [active, setActive] = useState<JobKey | null>(null)
  const [phase, setPhase] = useState<Phase>('idle')
  const [vid, setVid] = useState(false)
  const timers = useRef<number[]>([]), start = useRef(0), clockRef = useRef<THREE.Clock | null>(null)
  const lite = useMemo(() => typeof window !== 'undefined' && (window.innerWidth < 760 || (navigator.hardwareConcurrency ?? 8) <= 4), [])
  const job = JOBS.find(j => j.key === active) ?? null
  const clear = () => { timers.current.forEach(clearTimeout); timers.current = [] }
  useEffect(() => clear, [])

  function pick(k: JobKey) {
    clear(); const j = JOBS.find(x => x.key === k)!
    setActive(k); setPhase('in'); setVid(false)
    timers.current.push(window.setTimeout(() => { start.current = clockRef.current?.elapsedTime ?? 0; setPhase('play') }, ZOOM_MS))
    timers.current.push(window.setTimeout(() => setPhase('out'), ZOOM_MS + playMs(j)))
    timers.current.push(window.setTimeout(() => { setPhase('idle'); setActive(null) }, ZOOM_MS * 2 + playMs(j)))
    try { (window as any).gtag?.('event', 'cell_job', { job: k }); (window as any).fbq?.('trackCustom', 'cell_job', { job: k }) } catch { /* tracking is optional */ }
  }
  function zoomOut() { clear(); setPhase('out'); timers.current.push(window.setTimeout(() => { setPhase('idle'); setActive(null) }, ZOOM_MS)) }

  const n = job ? JOBS.indexOf(job) + 1 : 0
  const hud = phase === 'idle' ? (active ? '' : 'Human cell, cut away to show the inside · drag to look around')
    : phase === 'in' ? 'Zooming in…' : phase === 'play' ? `${job!.title} · illustration, plays twice` : 'Zooming out…'

  return (
    <div className="tw:grid tw:gap-[18px] tw:lg:grid-cols-[1.3fr_1fr] tw:lg:items-center tw:lg:gap-8">
      <div className="glass tw:relative tw:overflow-hidden tw:rounded-[24px] tw:aspect-[640/520] tw:bg-[#020B0C]">
        <Canvas dpr={[1, lite ? 1.25 : 1.75]} camera={{ position: HOME, fov: 45, near: 0.05, far: 60 }} gl={{ antialias: !lite, powerPreference: 'high-performance' }}
          onCreated={s => { clockRef.current = s.clock }}>
          <color attach="background" args={['#020B0C']} />
          <ambientLight intensity={0.35} />
          <hemisphereLight args={['#CFF7F0', '#2A140C', 1.1]} />
          <directionalLight position={[2, 3, 6]} intensity={1.6} color="#FFF3E6" />
          <pointLight position={[3, 4, 6]} intensity={30} color="#BFF5EE" />
          <pointLight position={[-4, -3, 4]} intensity={18} color="#FF8A4C" />
          <Cell lite={lite} />
          {JOBS.map(j => <Scene key={j.key} job={j} active={active === j.key && phase === 'play' && !vid} start={start} />)}
          <Hotspots onPick={pick} show={phase === 'idle'} />
          <Rig job={job} phase={phase} />
          {phase === 'idle' && <OrbitControls enableZoom={false} enablePan={false} minPolarAngle={Math.PI / 2 - 0.45} maxPolarAngle={Math.PI / 2 + 0.45}
            minAzimuthAngle={-0.5} maxAzimuthAngle={0.5} rotateSpeed={0.5} autoRotate autoRotateSpeed={0.35} />}
          <EffectComposer multisampling={0}>
            <Bloom mipmapBlur intensity={lite ? 0.55 : 0.7} luminanceThreshold={0.7} luminanceSmoothing={0.25} />
            <Vignette eskil={false} offset={0.25} darkness={0.85} />
          </EffectComposer>
        </Canvas>
        {job && (phase === 'play' || phase === 'out') && (
          <video key={job.key} src={loopOf(job.key)} poster={posterOf(job.key)} muted playsInline autoPlay loop preload="auto" aria-hidden="true"
            onPlaying={() => setVid(true)} onError={() => setVid(false)}
            className="tw:pointer-events-none tw:absolute tw:inset-0 tw:size-full tw:object-cover tw:transition-opacity tw:duration-700"
            style={{ opacity: vid && phase === 'play' ? 1 : 0 }} />)}
        <div className="cxz-hud tw:pointer-events-none">
          <span>{hud}</span>
          {phase !== 'idle' && <button type="button" className="cxz-out tw:pointer-events-auto" onClick={zoomOut}>Zoom out</button>}
        </div>
      </div>
      <div className="cx-side">
        <div className="cx-tabs" role="group" aria-label="What NAD+ does">
          {JOBS.map((j, i) => (
            <button key={j.key} type="button" onClick={() => pick(j.key)} className={active === j.key ? 'on' : ''}
              style={{ ['--run' as string]: `${(ZOOM_MS * 2 + playMs(j)) / 1000}s` }}>
              <i>{String(i + 1).padStart(2, '0')}</i>{j.title}<span className="pg" />
            </button>))}
        </div>
        <div className="cx-card glass" aria-live="polite">
          {job ? (<>
            <span className="tag-note">{String(n).padStart(2, '0')} / 08</span><h3>{job.title}</h3>
            <p>{job.text} <a className="cite" href="#refs">{job.cite}</a></p>
            <span className="tier t-strong">{job.evidence}</span>
          </>) : (<>
            <span className="tag-note">Tap a job to zoom in</span><h3>One cell, eight jobs</h3>
            <p>The nucleus glows blue, the mitochondria orange. Every one of these structures depends on NAD+. Pick a job, or tap a number on the cell, to see what it does there.</p>
          </>)}
        </div>
      </div>
    </div>
  )
}
