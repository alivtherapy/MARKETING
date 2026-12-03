import { SCENES, SCENE, TOTAL } from './scenes'
// Captions + end card drawn in the DOM over the canvas. updateOverlay(t) runs inside the render loop,
// so recorded frames always match the 3D frame.
const clamp = (x: number) => Math.min(1, Math.max(0, x))
let els: HTMLElement[] = [], dots: HTMLElement[] = [], chips: HTMLElement[] = [], bar: HTMLElement | null = null
export function updateOverlay(t: number) {
  if (!els.length) { els = [...document.querySelectorAll<HTMLElement>('.cap')]; dots = [...document.querySelectorAll<HTMLElement>('.dots i')]; chips = [...document.querySelectorAll<HTMLElement>('.chips span')]; bar = document.querySelector('.bar b') }
  els.forEach((el, i) => {
    const u = t - i * SCENE, start = i === 0 ? 2.2 : 1.35, last = i === SCENES.length - 1
    const a = clamp((u - start) / .55) * (last ? 1 : 1 - clamp((u - (SCENE - .45)) / .35))
    el.style.opacity = String(a); el.style.transform = `translateY(${(1 - a) * 14}px)`
    el.querySelectorAll<HTMLElement>('.k,.t,.s,.x').forEach((c, k) => { const b = clamp((u - start - k * .18) / .5); c.style.opacity = String(b); c.style.transform = `translateY(${(1 - b) * 10}px)` })
  })
  const u5 = t - 5 * SCENE; dots.forEach((d, k) => d.classList.toggle('on', u5 > 1.9 + k * .28))
  const u1 = t - 1 * SCENE; chips.forEach((c, k) => c.classList.toggle('on', u1 > 1.85 + k * .55))
  if (bar) bar.style.transform = `scaleX(${clamp(t / TOTAL)})`
}
export function Overlay() {
  return (
    <div className="ov">
      <div className="bar"><b /></div>
      {SCENES.map(s => (
        <div key={s.id} className={'cap ' + s.id + (s.dark ? ' dark' : '')}>
          <p className="k">{s.kicker}</p>
          <h1 className="t">{s.title}{s.em && <><br /><em>{s.em}</em></>}</h1>
          {s.sub && <p className="s">{s.sub}</p>}
          {s.extra === 'lanterns3' && <div className="x chips"><span>Glow</span><span>Energy</span><span>Weight management</span></div>}
          {s.extra === 'diyas7' && <div className="x dots">{[1, 2, 3, 4, 5, 6, 7].map(n => <i key={n}>{n}</i>)}</div>}
          {s.extra === 'logo' && <img className="x logo" src="./img/aliv-white.webp" alt="ALIV" />}
          {s.extra === 'cta' && <div className="x end"><span className="btn">Accept the invitation</span>
            <img className="logo" src="./img/aliv-white.webp" alt="ALIV Regenerative Wellness" />
            <small>Information, not a diagnosis. Treatments only after a doctor's assessment. No result is guaranteed.</small></div>}
        </div>
      ))}
    </div>
  )
}
