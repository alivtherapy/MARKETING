// Places vitamin C dots along a path. fn(t) -> null | {r, fill, opacity, hollow}
function vitDots(pathId, step, fn) {
  const p = document.getElementById(pathId), svg = p.ownerSVGElement, L = p.getTotalLength();
  const ns = 'http://www.w3.org/2000/svg';
  for (let d = 0; d <= L; d += step) {
    const s = fn(d / L); if (!s) continue;
    const pt = p.getPointAtLength(d), c = document.createElementNS(ns, 'circle');
    c.setAttribute('cx', pt.x); c.setAttribute('cy', pt.y); c.setAttribute('r', s.r || 7);
    if (s.hollow) { c.setAttribute('fill', '#F8F7F4'); c.setAttribute('stroke', '#045332'); c.setAttribute('stroke-width', '2'); }
    else c.setAttribute('fill', s.fill || '#045332');
    c.setAttribute('opacity', s.opacity == null ? 1 : s.opacity);
    svg.appendChild(c);
  }
  return { p, L };
}
