import { describePitch, freqToMidi, midiToFreq } from './notes.ts'

const a4 = 440
const f = midiToFreq(69, a4)
if (Math.abs(f - 440) > 0.0001) throw new Error(`A4 ${f}`)
if (Math.abs(freqToMidi(440, a4) - 69) > 0.0001) throw new Error('midi')
const d = describePitch(440, a4)
if (d.name !== 'A' || d.solfege !== 'La' || d.octave !== 4 || d.cents !== 0) {
  throw new Error(`describe ${JSON.stringify(d)}`)
}
const g3 = describePitch(196, a4)
if (g3.name !== 'G' || g3.solfege !== 'Sol') throw new Error(`G3 ${JSON.stringify(g3)}`)
console.log('notes.check ok')
