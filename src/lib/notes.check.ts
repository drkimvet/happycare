import { ARTISTS } from '../data/jazzArtists.ts'
import { GRAMMAR } from '../data/jazzGrammar.ts'
import { normalizePc, spellingFor } from '../components/Keyboard.tsx'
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
if (normalizePc('E♭') !== 'D♯') throw new Error('normalize E♭')
if (normalizePc('Bb') !== 'A♯') throw new Error('normalize Bb')
if (spellingFor('D♯', ['E♭']) !== 'Eb') throw new Error('spell Eb')
if (spellingFor('A♯', ['B♭', 'B', 'D', 'A♭']) !== 'Bb') throw new Error('spell Bb')
if (spellingFor('F♯', ['C', 'F♯']) !== 'F#') throw new Error('spell F#')
if (ARTISTS.length !== 12) throw new Error(`artists ${ARTISTS.length}`)
if (GRAMMAR.length !== 8) throw new Error(`grammar ${GRAMMAR.length}`)
if (ARTISTS.some((a) => a.etude.bars.length < 2)) throw new Error('etude too short')
console.log('notes.check ok')
