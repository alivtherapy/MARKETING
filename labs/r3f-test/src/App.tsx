import { useRef, useState } from 'react'
import { Canvas, useFrame } from '@react-three/fiber'
import { OrbitControls, Environment, Lightformer } from '@react-three/drei'
import type { Mesh } from 'three'

function Knot({ color }: { color: string }) {
  const ref = useRef<Mesh>(null)
  useFrame((_, dt) => {
    if (ref.current) { ref.current.rotation.x += dt * 0.4; ref.current.rotation.y += dt * 0.6 }
  })
  return (
    <mesh ref={ref}>
      <torusKnotGeometry args={[1, 0.32, 200, 32]} />
      <meshStandardMaterial color={color} metalness={0.4} roughness={0.25} />
    </mesh>
  )
}

export default function App() {
  const [alt, setAlt] = useState(false)
  return (
    <div className="relative h-full bg-neutral-950">
      <Canvas camera={{ position: [0, 0, 5] }}>
        <color attach="background" args={['#0a0a0a']} />
        <Environment resolution={256}>
          <Lightformer intensity={3} position={[0, 4, -2]} scale={[8, 2, 1]} />
          <Lightformer intensity={1.5} position={[-5, 1, 2]} rotation-y={Math.PI / 2} scale={[6, 4, 1]} />
          <Lightformer intensity={1.5} position={[5, 1, 2]} rotation-y={-Math.PI / 2} scale={[6, 4, 1]} />
        </Environment>
        <directionalLight position={[3, 4, 5]} intensity={1.2} />
        <Knot color={alt ? '#ff8a4c' : '#5ff2df'} />
        <OrbitControls enableDamping />
      </Canvas>
      <button
        onClick={() => setAlt(!alt)}
        className="absolute bottom-6 left-1/2 -translate-x-1/2 rounded-full bg-white/10 px-4 py-2 text-sm text-white backdrop-blur hover:bg-white/20"
      >
        Toggle colour
      </button>
    </div>
  )
}
