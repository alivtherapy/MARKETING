import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import Film from './Film'
createRoot(document.getElementById('root')!).render(<StrictMode><Film /></StrictMode>)
