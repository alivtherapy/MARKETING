import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import Explorer from './Explorer'
import './index.css'

createRoot(document.getElementById('root')!).render(<StrictMode><div style={{ maxWidth: 1100, margin: '40px auto', padding: 20 }}><Explorer /></div></StrictMode>)
