import { useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import { MeshDistortMaterial } from '@react-three/drei'
import * as THREE from 'three'
import { GLB } from './Models'

export const COL = { teal: '#5FF2DF', orange: '#FF7A45', blue: '#3AA0FF', green: '#7BE39A', grey: '#8E8A7C' }

/* Rim-lit translucent membrane (fresnel), so the cell reads like a fluorescence image. */
const rimVert = `varying vec3 vN; varying vec3 vV;
void main(){ vec4 mv = modelViewMatrix * vec4(position,1.); vN = normalize(normalMatrix*normal); vV = normalize(-mv.xyz); gl_Position = projectionMatrix*mv; }`
const rimFrag = `uniform vec3 uCol; uniform float uPow; uniform float uAlpha; varying vec3 vN; varying vec3 vV;
void main(){ float r = pow(1.0 - abs(dot(vN, vV)), uPow); gl_FragColor = vec4(uCol * (0.15 + r * 1.8), uAlpha * (0.06 + r)); }`

export function Rim({ color = COL.teal, pow = 2.4, alpha = 0.85 }: { color?: string; pow?: number; alpha?: number }) {
  const uniforms = useMemo(() => ({ uCol: { value: new THREE.Color(color) }, uPow: { value: pow }, uAlpha: { value: alpha } }), [color, pow, alpha])
  return <shaderMaterial vertexShader={rimVert} fragmentShader={rimFrag} uniforms={uniforms} transparent depthWrite={false} toneMapped={false} />
}

function rand(seed: number) { let s = seed; return () => ((s = (s * 16807) % 2147483647) / 2147483647) }

function Mitochondria({ count }: { count: number }) {
  const ref = useRef<THREE.InstancedMesh>(null)
  const items = useMemo(() => {
    const r = rand(7), out: { p: THREE.Vector3; q: THREE.Quaternion; s: number; ph: number }[] = []
    while (out.length < count) {
      const a = r() * Math.PI * 2, d = 0.42 + r() * 0.5
      const p = new THREE.Vector3(Math.cos(a) * 3.3 * d, Math.sin(a) * 2.35 * d, (r() - 0.5) * 0.5)
      const q = new THREE.Quaternion().setFromEuler(new THREE.Euler(r() * 0.6, r() * 0.6, a + Math.PI / 2 + (r() - 0.5) * 1.4))
      out.push({ p, q, s: 0.7 + r() * 0.7, ph: r() * 6 })
    }
    return out
  }, [count])
  const m = useMemo(() => new THREE.Matrix4(), [])
  useFrame(({ clock }) => {
    if (!ref.current) return
    const t = clock.elapsedTime
    items.forEach((it, i) => {
      const w = Math.sin(t * 0.8 + it.ph) * 0.02
      m.compose(it.p.clone().add(new THREE.Vector3(w, -w, 0)), it.q, new THREE.Vector3(it.s, it.s, it.s))
      ref.current!.setMatrixAt(i, m)
    })
    ref.current.instanceMatrix.needsUpdate = true
  })
  return (
    <instancedMesh ref={ref} args={[undefined, undefined, count]}>
      <capsuleGeometry args={[0.055, 0.26, 4, 10]} />
      <meshStandardMaterial color={COL.orange} emissive={COL.orange} emissiveIntensity={2.2} toneMapped={false} />
    </instancedMesh>
  )
}

function Points({ n, spread, color, size, seed, drift = 0.05 }: { n: number; spread: [number, number, number]; color: string; size: number; seed: number; drift?: number }) {
  const ref = useRef<THREE.Points>(null)
  const pos = useMemo(() => {
    const r = rand(seed), a = new Float32Array(n * 3)
    for (let i = 0; i < n; i++) {
      const th = r() * Math.PI * 2, d = Math.sqrt(r())
      a[i * 3] = Math.cos(th) * spread[0] * d; a[i * 3 + 1] = Math.sin(th) * spread[1] * d; a[i * 3 + 2] = (r() - 0.5) * spread[2]
    }
    return a
  }, [n, spread, seed])
  useFrame(({ clock }) => { if (ref.current) ref.current.rotation.z = Math.sin(clock.elapsedTime * 0.1) * drift })
  return (
    <points ref={ref}>
      <bufferGeometry><bufferAttribute attach="attributes-position" args={[pos, 3]} /></bufferGeometry>
      <pointsMaterial color={color} size={size} sizeAttenuation transparent opacity={0.85} toneMapped={false} depthWrite={false} />
    </points>
  )
}

function Fibres() {
  const geo = useMemo(() => {
    const r = rand(3), a: number[] = []
    for (let i = 0; i < 140; i++) {
      const x = (r() - 0.5) * 6, y = (r() - 0.5) * 4.2, ang = r() * Math.PI, L = 0.5 + r() * 1.4
      const x2 = x + Math.cos(ang) * L, y2 = y + Math.sin(ang) * L
      if ((x / 3.3) ** 2 + (y / 2.35) ** 2 > 1 || (x2 / 3.3) ** 2 + (y2 / 2.35) ** 2 > 1) continue
      a.push(x, y, -0.15, x2, y2, -0.15)
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(a, 3)); return g
  }, [])
  return <lineSegments geometry={geo}><lineBasicMaterial color={COL.green} transparent opacity={0.22} toneMapped={false} /></lineSegments>
}

/* Hand-built fluorescence-style cell: used only if the 3D cell model fails to load. */
function Procedural({ lite }: { lite: boolean }) {
  return (
    <group>
      <mesh scale={[3.6, 2.6, 0.9]}><sphereGeometry args={[1, 64, 48]} /><Rim /></mesh>
      <mesh scale={[3.5, 2.5, 0.85]}><sphereGeometry args={[1, 48, 32]} /><meshBasicMaterial color="#0a3a36" transparent opacity={0.22} depthWrite={false} /></mesh>
      <Fibres />
      <Mitochondria count={lite ? 46 : 72} />
      {/* the named mitochondrion for "Energy" and the worn-out one for "Autophagy" */}
      <group position={[-1.7, -0.95, 0.2]} rotation={[0.5, -0.4, 0.6]}>
        <GLB file="mito" size={0.78} glow={0.9}
          fallback={<mesh scale={1.6}><capsuleGeometry args={[0.07, 0.3, 4, 12]} /><meshStandardMaterial color={COL.orange} emissive={COL.orange} emissiveIntensity={2.6} toneMapped={false} /></mesh>} />
      </group>
      <mesh position={[1.75, -0.85, 0.2]} rotation={[0, 0, -0.4]} scale={1.5}><capsuleGeometry args={[0.07, 0.3, 4, 12]} /><meshStandardMaterial color="#6A3A2A" emissive="#5A2A1A" emissiveIntensity={0.6} /></mesh>
      <mesh scale={[1.15, 0.88, 0.55]}><sphereGeometry args={[1, 64, 48]} /><MeshDistortMaterial color="#1E6FB0" emissive={COL.blue} emissiveIntensity={1.3} distort={0.22} speed={1.2} transparent opacity={0.85} toneMapped={false} /></mesh>
      <mesh position={[0.35, 0.25, 0.3]}><sphereGeometry args={[0.2, 32, 24]} /><meshStandardMaterial color="#9FE0FF" emissive="#9FE0FF" emissiveIntensity={1.4} toneMapped={false} /></mesh>
      <Points n={lite ? 220 : 420} spread={[1.05, 0.8, 0.5]} color="#BFE9FF" size={0.03} seed={5} drift={0.2} />
      <Points n={lite ? 160 : 300} spread={[3.3, 2.4, 0.6]} color={COL.teal} size={0.035} seed={9} />
    </group>
  )
}

/* The overview: a realistic cut-away human cell (Hunyuan3D-2 model) with the hotspots on its cut face. */
export function Cell({ lite }: { lite: boolean }) {
  return (
    <group>
      <group rotation={[0, 0, 0]}>
        <GLB file="cell" size={6.4} frontZ={0.15} light={0.7} fallback={<Procedural lite={lite} />} />
      </group>
      {/* senescent neighbour (top right) and an immune cell (bottom left) */}
      <group position={[4.6, 2.5, -0.2]}>
        <mesh scale={[1.6, 1.1, 0.35]}><sphereGeometry args={[1, 48, 32]} /><Rim color={COL.grey} pow={1.8} alpha={0.55} /></mesh>
        <group rotation={[0.9, 0, 0]} scale={[1, 1, 0.45]}>
          <GLB file="senescent" size={2.6}
            fallback={<mesh scale={[0.5, 0.4, 0.55]}><sphereGeometry args={[1, 32, 24]} /><meshStandardMaterial color="#7A8A96" transparent opacity={0.6} /></mesh>} />
        </group>
      </group>
      <group position={[-4.4, -2.6, 0]}>
        <mesh><sphereGeometry args={[0.55, 48, 32]} /><Rim color={COL.green} pow={2} alpha={0.8} /></mesh>
        <mesh><sphereGeometry args={[0.24, 32, 24]} /><meshStandardMaterial color="#5AB8FF" emissive="#3A8AD0" emissiveIntensity={0.8} /></mesh>
      </group>
    </group>
  )
}
