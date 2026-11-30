export type JobKey = 'energy' | 'dna' | 'sirt' | 'auto' | 'sen' | 'redox' | 'clock' | 'inf'
export interface Job { key: JobKey; title: string; text: string; evidence: string; cite: string; target: [number, number, number]; dist: number; cycle: number }

export const JOBS: Job[] = [
  { key: 'energy', title: 'Energy', cycle: 5, cite: '8', evidence: 'Established biology', target: [-1.7, -0.95, 0.35], dist: 1.4,
    text: 'Inside each mitochondrion, NADH hands its electrons to the first protein complex and turns back into NAD+. The electrons run down the chain, protons are pumped across the membrane, and ATP synthase spins like a turbine to make ATP. Then NAD+ goes back to collect more.' },
  { key: 'dna', title: 'DNA repair', cycle: 6, cite: '8', evidence: 'Established biology', target: [-0.15, -0.1, 0.45], dist: 1.4,
    text: 'When DNA breaks, the enzyme PARP1 clamps onto the break and uses NAD+ to build branching chains. The chains call in repair proteins that seal the strand. Every chain uses up NAD+ and releases nicotinamide.' },
  { key: 'sirt', title: 'Sirtuins', cycle: 6, cite: '8', evidence: 'Established biology', target: [0.45, 0.35, 0.45], dist: 1.4,
    text: 'Sirtuins such as SIRT1 remove small acetyl tags from the proteins DNA is wrapped around. Each tag removed uses one NAD+. This changes how tightly DNA is packed and which genes are switched on.' },
  { key: 'auto', title: 'Autophagy', cycle: 6, cite: '8', evidence: 'Mostly preclinical', target: [1.75, -0.85, 0.35], dist: 1.4,
    text: 'A membrane cup wraps a worn-out mitochondrion, seals it into a bubble and merges it with a lysosome, which breaks it down for parts. NAD+-dependent sirtuins help switch this clean-up on.' },
  { key: 'sen', title: 'Senescence', cycle: 6, cite: '4', evidence: 'Mostly preclinical', target: [4.6, 2.5, 0.2], dist: 2.2,
    text: 'Senescent cells stop dividing and leak inflammatory signals. Those signals switch on CD38 in nearby immune cells, which burns through NAD+, making repair harder for the cells around them.' },
  { key: 'redox', title: 'Redox balance', cycle: 5, cite: '8', evidence: 'Established biology', target: [-1.3, 1.15, 0.35], dist: 1.5,
    text: 'As sugar is broken down, NAD+ picks up electrons and becomes NADH. In the mitochondria, NADH gives them away and becomes NAD+ again. The ratio between the two tells the cell whether to burn fuel or store it.' },
  { key: 'clock', title: 'Body clock', cycle: 6, cite: '9', evidence: 'Animal studies', target: [0, 0, 0], dist: 9.5,
    text: "The body's clock proteins switch on NAMPT, the enzyme that makes NAD+, in a daily rhythm. NAD+ then activates SIRT1, which feeds back on the clock. Sleep and NAD+ pull on each other." },
  { key: 'inf', title: 'Inflammation', cycle: 5, cite: '4', evidence: 'Mostly preclinical', target: [-4.4, -2.6, 0.2], dist: 2.2,
    text: 'During inflammation, immune cells cover their surface with the enzyme CD38. It breaks NAD+ down into nicotinamide and ADP-ribose, lowering NAD+ in the tissue around them.' },
]
export const HOME: [number, number, number] = [0, 0, 8.2]
