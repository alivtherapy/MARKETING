import { createRoot } from 'react-dom/client'
import Explorer from './Explorer'
import './index.css'

/* The landing page imports this module when the section scrolls near, then calls mount(). */
export function mount(el: HTMLElement) {
  el.replaceChildren()
  createRoot(el).render(<Explorer />)
}
