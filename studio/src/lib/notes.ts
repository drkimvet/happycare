const NAMES = ['C', 'C♯', 'D', 'E♭', 'E', 'F', 'F♯', 'G', 'A♭', 'A', 'B♭', 'B'] as const
const FIXED_DO = ['Do', 'Di', 'Re', 'Me', 'Mi', 'Fa', 'Fi', 'Sol', 'Le', 'La', 'Te', 'Ti'] as const

export function freqToMidi(freq: number, a4: number): number {
  return 69 + 12 * Math.log2(freq / a4)
}

export function midiToFreq(midi: number, a4: number): number {
  return a4 * 2 ** ((midi - 69) / 12)
}

export function describePitch(freq: number, a4: number): {
  name: string
  octave: number
  solfege: string
  cents: number
  midi: number
} {
  const midiFloat = freqToMidi(freq, a4)
  const midi = Math.round(midiFloat)
  const cents = Math.round((midiFloat - midi) * 100)
  const pc = ((midi % 12) + 12) % 12
  const octave = Math.floor(midi / 12) - 1
  return {
    name: NAMES[pc],
    octave,
    solfege: FIXED_DO[pc],
    cents,
    midi,
  }
}

export const OPEN_STRINGS = [
  { id: 'g', label: 'G3', solfege: 'Sol', midi: 55 },
  { id: 'd', label: 'D4', solfege: 'Re', midi: 62 },
  { id: 'a', label: 'A4', solfege: 'La', midi: 69 },
  { id: 'e', label: 'E5', solfege: 'Mi', midi: 76 },
] as const
