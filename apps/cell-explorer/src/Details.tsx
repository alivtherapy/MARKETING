import { createContext, useContext, useMemo, useRef, type ReactNode } from 'react'
import { useFrame } from '@react-three/fiber'
import { Html } from '@react-three/drei'
import * as THREE from 'three'
import { COL, Rim } from './Cell'
import type { JobKey } from './data'

/* Every scene gets p = 0..1 through its current cycle. Scenes are built ~1 unit wide around their target. */
type Ctx = { p: number; t: number }
type SceneFn = (props: { get: () => Ctx }) => ReactNode

const ease = (x: number) => x * x * (3 - 2 * x)
const seg = (p: number, a: number, b: number) => ease(Math.min(1, Math.max(0, (p - a) / (b - a))))
const cyan = new THREE.Color(COL.teal), orange = new THREE.Color(COL.orange)

export const OnCtx = createContext(false)
function Label({ at, children }: { at: [number, number, number]; children: ReactNode }) {
  const on = useContext(OnCtx)
  return (
    <Html position={at} center zIndexRange={[10, 0]} style={{ pointerEvents: 'none', opacity: on ? 1 : 0, transition: 'opacity .4s' }}>
      <span className="tw:whitespace-nowrap tw:rounded-full tw:bg-[rgba(3,26,28,.75)] tw:px-2 tw:py-[2px] tw:text-[11px] tw:text-[#C2E0DB] tw:ring-1 tw:ring-[rgba(95,242,223,.3)]">{children}</span>
    </Html>
  )
}
const Glow = ({ color, i = 2.4 }: { color: string; i?: number }) => <meshStandardMaterial color={color} emissive={color} emissiveIntensity={i} toneMapped={false} />

/* Anything animated reads p each frame via this tiny hook. */
function useAnim(get: () => Ctx, fn: (c: Ctx) => void) { useFrame(() => fn(get())) }

/* 1. Energy: electron transport chain + ATP synthase */
const Energy: SceneFn = ({ get }) => {
  const nadh = useRef<THREE.Mesh>(null), e = useRef<THREE.Group>(null), h = useRef<THREE.Group>(null), rot = useRef<THREE.Group>(null), atp = useRef<THREE.Group>(null)
  useAnim(get, ({ p, t }) => {
    if (nadh.current) { const k = seg(p, 0, 0.3), back = seg(p, 0.35, 0.6); nadh.current.position.set(-0.75 + 0.3 * k - 0.2 * back, 0.45 - 0.33 * k + 0.4 * back, 0.05);
      (nadh.current.material as THREE.MeshStandardMaterial).emissive.copy(p < 0.32 ? orange : cyan); (nadh.current.material as THREE.MeshStandardMaterial).color.copy(p < 0.32 ? orange : cyan) }
    e.current?.children.forEach((c, i) => { const k = seg(p, 0.3 + i * 0.05, 0.75 + i * 0.05); c.position.set(-0.45 + 0.65 * k, 0.07, 0.1); c.visible = k > 0 && k < 1 })
    h.current?.children.forEach((c, i) => { const k = seg(p, 0.35 + i * 0.1, 0.65 + i * 0.1); c.position.set(-0.45 + i * 0.33, -0.05 + 0.4 * k, 0.12); c.visible = k > 0 && k < 1 })
    if (rot.current) rot.current.rotation.y = t * 6
    atp.current?.children.forEach((c, i) => { const k = seg(p, 0.65 + i * 0.08, 0.95); c.position.set(0.5 + 0.15 * k, -0.25 - 0.25 * k, 0.1); c.visible = k > 0 && k < 1; c.scale.setScalar(0.5 + k) })
  })
  return (
    <group>
      <mesh><boxGeometry args={[1.6, 0.1, 0.35]} /><meshStandardMaterial color="#7A2A14" emissive="#C2471F" emissiveIntensity={0.6} transparent opacity={0.85} /></mesh>
      {[-0.45, -0.12, 0.2].map((x, i) => <mesh key={i} position={[x, 0, 0]}><capsuleGeometry args={[0.07, 0.12, 6, 12]} /><Glow color="#17766B" i={0.8} /></mesh>)}
      <group position={[0.5, 0, 0]}><mesh><cylinderGeometry args={[0.03, 0.03, 0.35, 12]} /><Glow color="#FFB27A" i={1} /></mesh>
        <group ref={rot} position={[0, 0.16, 0]}><mesh rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[0.09, 0.025, 10, 24]} /><Glow color={COL.orange} /></mesh></group>
        <mesh position={[0, -0.18, 0]}><sphereGeometry args={[0.06, 16, 12]} /><Glow color="#FFB27A" i={1.2} /></mesh></group>
      <mesh ref={nadh}><sphereGeometry args={[0.045, 16, 12]} /><Glow color={COL.orange} /></mesh>
      <group ref={e}>{[0, 1, 2].map(i => <mesh key={i}><sphereGeometry args={[0.018, 8, 6]} /><Glow color="#FFE27A" i={4} /></mesh>)}</group>
      <group ref={h}>{[0, 1, 2].map(i => <mesh key={i}><sphereGeometry args={[0.02, 8, 6]} /><Glow color="#E6FFFA" i={2} /></mesh>)}</group>
      <group ref={atp}>{[0, 1, 2].map(i => <mesh key={i}><sphereGeometry args={[0.03, 12, 8]} /><Glow color="#FFB27A" i={3} /></mesh>)}</group>
      <Label at={[-0.45, -0.17, 0]}>Complex I</Label><Label at={[0.5, 0.33, 0]}>ATP synthase</Label><Label at={[-0.75, 0.55, 0]}>NADH → NAD+</Label><Label at={[0.7, -0.45, 0]}>ATP</Label>
    </group>
  )
}

function helix(phase: number, x0: number, x1: number) {
  const pts: THREE.Vector3[] = []
  for (let i = 0; i <= 60; i++) { const x = x0 + (x1 - x0) * (i / 60); pts.push(new THREE.Vector3(x, Math.sin(x * 11 + phase) * 0.09, Math.cos(x * 11 + phase) * 0.09)) }
  return new THREE.CatmullRomCurve3(pts)
}

/* 2. DNA repair: PARP1 at a break, PAR chains, repair proteins */
const DNA: SceneFn = ({ get }) => {
  const a1 = useMemo(() => helix(0, -0.7, -0.05), []), a2 = useMemo(() => helix(0, 0.05, 0.7), []), b = useMemo(() => helix(Math.PI, -0.7, 0.7), []), gap = useMemo(() => helix(0, -0.06, 0.06), [])
  const seal = useRef<THREE.Mesh>(null), par = useRef<THREE.Group>(null), nads = useRef<THREE.Group>(null), rep = useRef<THREE.Mesh>(null)
  useAnim(get, ({ p }) => {
    if (seal.current) seal.current.visible = p > 0.8
    if (par.current) { const g = seg(p, 0.1, 0.5) * (1 - seg(p, 0.85, 1)); par.current.scale.set(1, Math.max(0.001, g), 1) }
    nads.current?.children.forEach((c, i) => { const k = seg(p, 0.05 + i * 0.08, 0.35 + i * 0.08), a = (i / 4) * Math.PI * 2; c.position.set(Math.cos(a) * 0.5 * (1 - k), -0.35 + Math.sin(a) * 0.15 * (1 - k), 0.1); c.scale.setScalar(Math.max(0.001, 1 - k * 0.9)) })
    if (rep.current) { const k = seg(p, 0.45, 0.75); rep.current.position.set(0.55 - 0.45 * k, -0.25 + 0.1 * k, 0.12) }
  })
  return (
    <group>
      <mesh><tubeGeometry args={[a1, 80, 0.018, 8]} /><Glow color={COL.teal} i={1.6} /></mesh>
      <mesh><tubeGeometry args={[a2, 80, 0.018, 8]} /><Glow color={COL.teal} i={1.6} /></mesh>
      <mesh ref={seal}><tubeGeometry args={[gap, 10, 0.018, 8]} /><Glow color="#FFFFFF" i={2} /></mesh>
      <mesh><tubeGeometry args={[b, 120, 0.018, 8]} /><Glow color="#8FC4BD" i={0.9} /></mesh>
      <mesh position={[0, -0.05, 0.05]} scale={[1.3, 1, 1]}><sphereGeometry args={[0.07, 24, 16]} /><Glow color={COL.orange} i={1.8} /></mesh>
      <group ref={par} position={[0, -0.1, 0.05]}>
        {[[0, -0.15, 0, 0.15], [-0.07, -0.27, 0.5, 0.12], [0.07, -0.27, -0.5, 0.12], [-0.13, -0.36, 0.3, 0.08], [0.13, -0.36, -0.3, 0.08]].map(([x, y, r, l], i) =>
          <mesh key={i} position={[x, y, 0]} rotation={[0, 0, r]}><cylinderGeometry args={[0.008, 0.008, l, 6]} /><Glow color="#FFB27A" i={2.6} /></mesh>)}
      </group>
      <group ref={nads}>{[0, 1, 2, 3].map(i => <mesh key={i}><sphereGeometry args={[0.028, 12, 8]} /><Glow color={COL.teal} i={3} /></mesh>)}</group>
      <mesh ref={rep}><capsuleGeometry args={[0.035, 0.08, 6, 10]} /><Glow color="#17766B" i={1.2} /></mesh>
      <Label at={[0, 0.17, 0]}>break</Label><Label at={[0, 0.06, 0.15]}>PARP1</Label><Label at={[0.45, -0.42, 0]}>repair proteins</Label><Label at={[-0.45, -0.45, 0]}>NAD+ used to build chains</Label>
    </group>
  )
}

/* 3. Sirtuins: SIRT1 removes acetyl tags from histones */
const Sirt: SceneFn = ({ get }) => {
  const xs = [-0.5, -0.17, 0.17, 0.5], enz = useRef<THREE.Mesh>(null), tags = useRef<THREE.Group>(null)
  const link = useMemo(() => new THREE.CatmullRomCurve3(xs.flatMap((x, i) => [new THREE.Vector3(x - 0.16, i % 2 ? 0.05 : -0.05, 0), new THREE.Vector3(x + 0.16, i % 2 ? -0.05 : 0.05, 0)])), [])
  useAnim(get, ({ p }) => {
    const ex = -0.7 + 1.4 * p
    if (enz.current) enz.current.position.set(ex, 0.18, 0.08)
    tags.current?.children.forEach((c, i) => { const k = seg(p, (xs[i] + 0.7) / 1.4 - 0.02, (xs[i] + 0.7) / 1.4 + 0.08); c.position.set(xs[i], 0.13 + 0.25 * k, 0); c.visible = k < 0.98 })
  })
  return (
    <group>
      <mesh><tubeGeometry args={[link, 80, 0.012, 8]} /><Glow color={COL.teal} i={1.2} /></mesh>
      {xs.map((x, i) => <mesh key={i} position={[x, 0, 0]}><sphereGeometry args={[0.1, 24, 16]} /><meshStandardMaterial color="#103B37" emissive="#2E9187" emissiveIntensity={0.5} /></mesh>)}
      <group ref={tags}>{xs.map((_, i) => <mesh key={i}><sphereGeometry args={[0.025, 12, 8]} /><Glow color={COL.orange} i={2.6} /></mesh>)}</group>
      <mesh ref={enz} rotation={[Math.PI / 2, 0, 0]}><torusGeometry args={[0.06, 0.022, 10, 24]} /><Glow color={COL.teal} i={2.4} /></mesh>
      <Label at={[-0.6, 0.32, 0]}>SIRT1</Label><Label at={[0.3, 0.42, 0]}>acetyl tags removed</Label><Label at={[0, -0.22, 0]}>each tag uses one NAD+</Label>
    </group>
  )
}

/* 4. Autophagy: wrap a worn-out mitochondrion, merge with a lysosome, recycle */
const Auto: SceneFn = ({ get }) => {
  const dots = useRef<THREE.Group>(null), lys = useRef<THREE.Mesh>(null), mito = useRef<THREE.Mesh>(null), bits = useRef<THREE.Group>(null)
  useAnim(get, ({ p }) => {
    const w = seg(p, 0.05, 0.45)
    dots.current?.children.forEach((c, i, arr) => { c.visible = i / arr.length < w })
    if (lys.current) { const k = seg(p, 0.45, 0.7); lys.current.position.set(0.6 - 0.6 * k, 0, 0); lys.current.scale.setScalar(1 + 0.3 * k) }
    if (mito.current) mito.current.visible = p < 0.75
    bits.current?.children.forEach((c, i) => { const k = seg(p, 0.75, 1), a = i * 1.1; c.position.set(Math.cos(a) * 0.45 * k, Math.sin(a) * 0.35 * k, 0); c.visible = p > 0.75 })
  })
  return (
    <group>
      <mesh ref={mito} rotation={[0, 0, 0.3]}><capsuleGeometry args={[0.09, 0.3, 6, 14]} /><meshStandardMaterial color="#5A3A2E" emissive="#4A2418" emissiveIntensity={0.5} /></mesh>
      <group ref={dots}>{Array.from({ length: 40 }, (_, i) => { const a = (i / 40) * Math.PI * 2; return <mesh key={i} position={[Math.cos(a) * 0.32, Math.sin(a) * 0.22, 0]}><sphereGeometry args={[0.018, 8, 6]} /><Glow color="#8FC4BD" i={1.6} /></mesh> })}</group>
      <mesh ref={lys}><sphereGeometry args={[0.12, 24, 16]} /><Rim color="#F2C200" pow={1.6} alpha={0.9} /></mesh>
      <group ref={bits}>{Array.from({ length: 8 }, (_, i) => <mesh key={i}><sphereGeometry args={[0.02, 8, 6]} /><Glow color="#FFB27A" i={2.4} /></mesh>)}</group>
      <Label at={[0, 0.34, 0]}>membrane wraps it</Label><Label at={[0.6, -0.2, 0]}>lysosome</Label><Label at={[0, -0.36, 0]}>broken down, reused</Label>
    </group>
  )
}

/* 5. Senescence: inflammatory signals switch on CD38 in an immune cell, NAD+ disappears */
const Sen: SceneFn = ({ get }) => {
  const sasp = useRef<THREE.Group>(null), spikes = useRef<THREE.Group>(null), nad = useRef<THREE.Group>(null)
  useAnim(get, ({ p }) => {
    sasp.current?.children.forEach((c, i) => { const k = ((p * 1.6 + i * 0.2) % 1); c.position.set(-0.3 + 0.9 * k, -0.1 + i * 0.07, 0.1); c.visible = p < 0.85 })
    spikes.current?.children.forEach(c => { ((c as THREE.Mesh).material as THREE.MeshStandardMaterial).emissiveIntensity = 0.3 + 3 * seg(p, 0.3, 0.6) })
    nad.current?.children.forEach((c, i) => { c.scale.setScalar(Math.max(0.001, 1 - seg(p, 0.55 + i * 0.05, 0.8 + i * 0.03))) })
  })
  return (
    <group>
      <mesh position={[-0.7, 0, 0]} scale={[0.55, 0.38, 0.15]}><sphereGeometry args={[1, 32, 24]} /><Rim color={COL.grey} pow={1.6} alpha={0.8} /></mesh>
      <mesh position={[-0.7, 0, 0]} scale={[0.18, 0.14, 0.1]}><sphereGeometry args={[1, 24, 16]} /><meshStandardMaterial color="#7A8A96" /></mesh>
      <group ref={sasp}>{[0, 1, 2, 3].map(i => <mesh key={i}><sphereGeometry args={[0.025, 10, 8]} /><Glow color={COL.orange} i={2.6} /></mesh>)}</group>
      <group position={[0.6, 0, 0]}>
        <mesh><sphereGeometry args={[0.22, 32, 24]} /><Rim color={COL.green} pow={2} alpha={0.9} /></mesh>
        <group ref={spikes}>{Array.from({ length: 12 }, (_, i) => { const a = (i / 12) * Math.PI * 2; return <mesh key={i} position={[Math.cos(a) * 0.24, Math.sin(a) * 0.24, 0]} rotation={[0, 0, a - Math.PI / 2]}><coneGeometry args={[0.02, 0.06, 8]} /><meshStandardMaterial color={COL.orange} emissive={COL.orange} emissiveIntensity={0.3} toneMapped={false} /></mesh> })}</group>
        <group ref={nad}>{[0, 1, 2, 3].map(i => { const a = i * 1.6 + 0.4; return <mesh key={i} position={[Math.cos(a) * 0.36, Math.sin(a) * 0.36, 0]}><sphereGeometry args={[0.025, 10, 8]} /><Glow color={COL.teal} i={3} /></mesh> })}</group>
      </group>
      <Label at={[-0.7, -0.5, 0]}>senescent cell</Label><Label at={[-0.05, 0.35, 0]}>inflammatory signals</Label><Label at={[0.6, -0.45, 0]}>CD38 switches on, NAD+ falls</Label>
    </group>
  )
}

/* 6. Redox: NAD+ picks up electrons (NADH) breaking down sugar, gives them away in the mitochondrion */
const Redox: SceneFn = ({ get }) => {
  const ps = useRef<THREE.Group>(null), bar = useRef<THREE.Mesh>(null)
  useAnim(get, ({ p }) => {
    ps.current?.children.forEach((c, i) => { const k = (p + i / 4) % 1, x = k < 0.5 ? -0.5 + 2 * k : 0.5 - 2 * (k - 0.5), y = k < 0.5 ? 0.06 : -0.06
      c.position.set(x * 1.0, y, 0.05); const m = (c as THREE.Mesh).material as THREE.MeshStandardMaterial; const col = k < 0.5 ? orange : cyan; m.color.copy(col); m.emissive.copy(col) })
    if (bar.current) bar.current.scale.x = 0.35 + 0.5 * (0.5 + 0.5 * Math.cos(p * Math.PI * 2))
  })
  return (
    <group>
      <mesh position={[-0.6, 0, 0]} rotation={[Math.PI / 2, 0, 0]}><cylinderGeometry args={[0.1, 0.1, 0.04, 6]} /><Glow color="#F2C200" i={1.4} /></mesh>
      <mesh position={[0.62, 0, 0]} rotation={[0, 0, Math.PI / 2]}><capsuleGeometry args={[0.09, 0.22, 6, 14]} /><Glow color={COL.orange} i={1.2} /></mesh>
      <group ref={ps}>{[0, 1, 2, 3].map(i => <mesh key={i}><sphereGeometry args={[0.03, 12, 8]} /><meshStandardMaterial color={COL.teal} emissive={COL.teal} emissiveIntensity={2.6} toneMapped={false} /></mesh>)}</group>
      <mesh position={[0, -0.32, 0]}><boxGeometry args={[0.8, 0.035, 0.01]} /><meshBasicMaterial color="#1E3A38" /></mesh>
      <mesh ref={bar} position={[0, -0.32, 0.01]}><boxGeometry args={[0.8, 0.035, 0.01]} /><Glow color={COL.teal} i={1.8} /></mesh>
      <Label at={[-0.6, 0.2, 0]}>sugar</Label><Label at={[0.62, 0.2, 0]}>mitochondrion</Label><Label at={[0, 0.2, 0]}>NAD+ ⇄ NADH</Label><Label at={[0, -0.42, 0]}>the ratio says burn or store</Label>
    </group>
  )
}

/* 7. Body clock: day-night ring around the whole cell, NAD+ rising and falling */
const Clock: SceneFn = ({ get }) => {
  const hand = useRef<THREE.Group>(null), halo = useRef<THREE.Mesh>(null)
  useAnim(get, ({ p }) => {
    if (hand.current) hand.current.rotation.z = -p * Math.PI * 2
    if (halo.current) { const v = 0.5 + 0.5 * Math.cos(p * Math.PI * 2); halo.current.scale.setScalar(1.2 + 0.35 * v); ((halo.current.material as THREE.MeshBasicMaterial).opacity = 0.08 + 0.22 * v) }
  })
  return (
    <group>
      <mesh><torusGeometry args={[4.3, 0.012, 8, 160]} /><meshBasicMaterial color="#C2E0DB" transparent opacity={0.35} /></mesh>
      <group ref={hand}><mesh position={[0, 4.3, 0]}><sphereGeometry args={[0.2, 24, 16]} /><Glow color="#FFD27A" i={3} /></mesh><mesh position={[0, -4.3, 0]}><sphereGeometry args={[0.14, 20, 14]} /><Glow color="#C2E0DB" i={1.4} /></mesh></group>
      <mesh ref={halo}><sphereGeometry args={[1, 32, 24]} /><meshBasicMaterial color={COL.teal} transparent opacity={0.15} depthWrite={false} /></mesh>
      <Label at={[0, 1.55, 0.5]}>CLOCK : BMAL1 → NAMPT → NAD+ → SIRT1 ↺</Label><Label at={[0, 4.75, 0]}>day</Label><Label at={[0, -4.7, 0]}>night</Label>
    </group>
  )
}

/* 8. Inflammation: CD38 on an immune cell breaks NAD+ apart */
const Inf: SceneFn = ({ get }) => {
  const ps = useRef<THREE.Group>(null), sp = useRef<THREE.Group>(null)
  useAnim(get, ({ p, t }) => {
    ps.current?.children.forEach((c, i) => { const k = (p * 1.5 + i / 6) % 1, a = (i / 6) * Math.PI * 2, r = 0.95 - 0.6 * k
      c.position.set(Math.cos(a) * r, Math.sin(a) * r, 0.05); const m = (c as THREE.Mesh).material as THREE.MeshStandardMaterial; const col = k > 0.85 ? orange : cyan; m.color.copy(col); m.emissive.copy(col); c.scale.setScalar(k > 0.85 ? 0.6 : 1) })
    sp.current?.children.forEach((c, i) => c.scale.setScalar(1 + 0.25 * Math.sin(t * 8 + i)))
  })
  return (
    <group>
      <group ref={sp}>{Array.from({ length: 14 }, (_, i) => { const a = (i / 14) * Math.PI * 2; return <mesh key={i} position={[Math.cos(a) * 0.36, Math.sin(a) * 0.36, 0]} rotation={[0, 0, a - Math.PI / 2]}><coneGeometry args={[0.03, 0.09, 8]} /><Glow color={COL.orange} i={2.2} /></mesh> })}</group>
      <group ref={ps}>{Array.from({ length: 6 }, (_, i) => <mesh key={i}><sphereGeometry args={[0.03, 12, 8]} /><meshStandardMaterial color={COL.teal} emissive={COL.teal} emissiveIntensity={2.8} toneMapped={false} /></mesh>)}</group>
      <Label at={[0, 0.62, 0]}>CD38 on an immune cell</Label><Label at={[0, -0.62, 0]}>NAD+ → nicotinamide + ADP-ribose</Label>
    </group>
  )
}

export const SCENES: Record<JobKey, SceneFn> = { energy: Energy, dna: DNA, sirt: Sirt, auto: Auto, sen: Sen, redox: Redox, clock: Clock, inf: Inf }
