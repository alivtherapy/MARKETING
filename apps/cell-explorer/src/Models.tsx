import { Component, Suspense, useMemo, type ReactNode } from 'react'
import { useGLTF } from '@react-three/drei'
import * as THREE from 'three'
import { asset } from './assets'

/* Keeps the hand-built mesh if a model fails to load. */
class Safe extends Component<{ fallback: ReactNode; children: ReactNode }, { bad: boolean }> {
  state = { bad: false }
  static getDerivedStateFromError() { return { bad: true } }
  render() { return this.state.bad ? this.props.fallback : this.props.children }
}

/* Hunyuan3D-2 model, centred and scaled so its longest side = size, with an optional emissive tint for the bloom. */
function Model({ file, size, glow, glowColor = '#FF6A2A', frontZ, light = 0.55 }: { file: string; size: number; glow: number; glowColor?: string; frontZ?: number; light?: number }) {
  const { scene } = useGLTF(asset(`assets/models/${file}.glb`), false, true)
  const obj = useMemo(() => {
    const o = scene.clone(true)
    const box = new THREE.Box3().setFromObject(o), s = box.getSize(new THREE.Vector3()), c = box.getCenter(new THREE.Vector3())
    o.position.sub(c)
    const k = size / Math.max(s.x, s.y, s.z), g = new THREE.Group(); g.add(o); g.scale.setScalar(k)
    if (frontZ !== undefined) g.position.z = frontZ - (box.max.z - c.z) * k /* put the front face at frontZ */
    o.traverse(m => {
      const mesh = m as THREE.Mesh
      if (!mesh.isMesh) return
      const mat = (mesh.material as THREE.MeshStandardMaterial).clone()
      if (glow > 0) { mat.emissive = new THREE.Color(glowColor); mat.emissiveMap = mat.map; mat.emissiveIntensity = glow }
      mat.roughness = light
      mesh.material = mat
    })
    return g
  }, [scene, size, glow, glowColor, frontZ, light])
  return <primitive object={obj} />
}

export function GLB(props: { file: string; size: number; glow?: number; glowColor?: string; frontZ?: number; light?: number; fallback: ReactNode }) {
  return (
    <Safe fallback={props.fallback}>
      <Suspense fallback={props.fallback}><Model file={props.file} size={props.size} glow={props.glow ?? 0} glowColor={props.glowColor} frontZ={props.frontZ} light={props.light} /></Suspense>
    </Safe>
  )
}
