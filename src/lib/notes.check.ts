import { ARTISTS } from '../data/jazzArtists.ts'
import { GRAMMAR } from '../data/jazzGrammar.ts'
import { KINDS, STRETTO_MAPS } from '../data/breathAscent.ts'
import { FAIL, HOW_THEY_BUILD, HOW_YOU } from '../data/songCraft.ts'
import { BOTTLENECKS, CORY_WEEK, PILLARS, QUESTIONS } from '../data/boulanger.ts'
import {
  CORY_META,
  CORY_PAGES,
  CORY_SECTIONS,
  CORY_VOICINGS,
  coryGm6Count,
  coryMeasureCount,
} from '../data/coryBallad.ts'
import { isViolinChrome } from '../components/Nav.tsx'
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
if (ARTISTS.length !== 15) throw new Error(`artists ${ARTISTS.length}`)
if (!ARTISTS.some((a) => a.id === 'gryce') || !ARTISTS.some((a) => a.id === 'waller') || !ARTISTS.some((a) => a.id === 'johnson')) {
  throw new Error('stand scores')
}
if (GRAMMAR.length !== 8) throw new Error(`grammar ${GRAMMAR.length}`)
if (ARTISTS.some((a) => a.etude.bars.length < 2)) throw new Error('etude too short')
if (coryMeasureCount() !== 72) throw new Error(`cory bars ${coryMeasureCount()}`)
if (CORY_SECTIONS.length !== 9) throw new Error(`cory sections ${CORY_SECTIONS.length}`)
if (coryGm6Count() !== CORY_META.gm6.length) throw new Error(`gm6 ${coryGm6Count()}`)
if (CORY_SECTIONS.some((s) => s.bars.flat().length !== 8)) throw new Error('section not 8 bars')
if (CORY_PAGES.length !== 3) throw new Error(`pages ${CORY_PAGES.length}`)
if (CORY_VOICINGS.length !== 3) throw new Error(`voicings ${CORY_VOICINGS.length}`)
if (CORY_VOICINGS.some((v) => v.cols.length < 3)) throw new Error('voicing too short')
if (PILLARS.length !== 4) throw new Error(`pillars ${PILLARS.length}`)
if (BOTTLENECKS.length !== 3) throw new Error(`bottlenecks ${BOTTLENECKS.length}`)
if (CORY_WEEK.length !== 3) throw new Error(`cory week ${CORY_WEEK.length}`)
if (QUESTIONS.length !== 4) throw new Error(`questions ${QUESTIONS.length}`)
if (KINDS.length !== 4) throw new Error(`kinds ${KINDS.length}`)
if (STRETTO_MAPS.length !== 4) throw new Error(`stretto ${STRETTO_MAPS.length}`)
if (STRETTO_MAPS.some((m) => m.rows.some((r) => r.cells.length !== 16))) throw new Error('stretto cols')
if (isViolinChrome('/jazz') || isViolinChrome('/jazz/cory') || isViolinChrome('/method')) {
  throw new Error('jazz chrome leaked')
}
if (!isViolinChrome('/nyssma') || !isViolinChrome('/path') || !isViolinChrome('/studio/practice')) {
  throw new Error('violin chrome')
}
if (isViolinChrome('/practice')) throw new Error('jazz practice')
if (HOW_THEY_BUILD.length !== 3) throw new Error(`builders ${HOW_THEY_BUILD.length}`)
if (HOW_YOU.length !== 5) throw new Error(`how you ${HOW_YOU.length}`)
if (FAIL.length < 4) throw new Error('fail list')
console.log('notes.check ok')
