export type CorySection = {
  id: string
  letter: string
  name: string
  page: number
  start: number
  end: number
  bars: string[][]
  rows: { mm: number; chord: string; roman: string }[]
  teach: string
}

export const CORY_META = {
  student: 'Cory',
  title: 'Ballad in D',
  key: 'D Major',
  meter: '4/4',
  bars: 72,
  pages: 3,
  form: 'A–B–C–D–E–F–G–H–Coda',
  language: 'Contemporary jazz/pop ballad with chromatic harmony',
  gm6: [4, 8, 21, 29, 45, 61, 66] as const,
}

export const CORY_LEXICON: { chord: string; tones: string; roman: string }[] = [
  { chord: 'Dmaj7', tones: 'D F♯ A C♯', roman: 'Imaj7' },
  { chord: 'D6/9', tones: 'D F♯ A B E', roman: 'I6/9' },
  { chord: 'D/F♯', tones: 'F♯ A D', roman: 'I, first inversion' },
  { chord: 'Em7', tones: 'E G B D', roman: 'ii7' },
  { chord: 'Em6/9', tones: 'E G B C♯ F♯', roman: 'ii(add6,9) — all diatonic' },
  { chord: 'F♯m7', tones: 'F♯ A C♯ E', roman: 'iii7' },
  { chord: 'Gmaj7', tones: 'G B D F♯', roman: 'IVmaj7' },
  { chord: 'Gmaj9', tones: 'G B D F♯ A', roman: 'IVmaj9' },
  { chord: 'Gm6', tones: 'G B♭ D E', roman: 'borrowed iv(add6)' },
  { chord: 'A7', tones: 'A C♯ E G', roman: 'V7' },
  { chord: 'A6', tones: 'A C♯ E F♯', roman: 'V(add6)' },
  { chord: 'Aadd9', tones: 'A C♯ E B', roman: 'V(add9)' },
  { chord: 'A7sus4', tones: 'A D E G', roman: 'V7sus4' },
  { chord: 'Bm7', tones: 'B D F♯ A', roman: 'vi7' },
  { chord: 'E9', tones: 'E G♯ B D F♯', roman: 'V9/V' },
  { chord: 'E11', tones: 'E G♯ B D F♯ A', roman: 'V11/V (jazz often omits G♯)' },
  { chord: 'B7', tones: 'B D♯ F♯ A', roman: 'V7/ii' },
  { chord: 'D♯°7', tones: 'D♯ F♯ A C', roman: 'vii°7/ii' },
  { chord: 'G♯°7', tones: 'G♯ B D F', roman: 'vii°7/V' },
  { chord: 'F°7', tones: 'F A♭ C♭ E𝄫 (= F A♭ B D)', roman: 'chromatic passing °7' },
]

const PRE: CorySection['rows'] = [
  { mm: 9, chord: 'A7', roman: 'V7' },
  { mm: 10, chord: 'D6/9', roman: 'I6/9' },
  { mm: 11, chord: 'Gmaj7', roman: 'IVmaj7' },
  { mm: 12, chord: 'Em6/9', roman: 'ii(add6,9)' },
  { mm: 13, chord: 'Bm7', roman: 'vi7' },
  { mm: 14, chord: 'A6', roman: 'V(add6)' },
  { mm: 15, chord: 'F♯m7', roman: 'iii7' },
  { mm: 16, chord: 'Gmaj7 → A7sus4', roman: 'IVmaj7 → V7sus4' },
]

const CHORUS: CorySection['rows'] = [
  { mm: 17, chord: 'Gmaj9', roman: 'IVmaj9' },
  { mm: 18, chord: 'D/F♯', roman: 'I, first inversion' },
  { mm: 19, chord: 'Aadd9', roman: 'V(add9)' },
  { mm: 20, chord: 'E9', roman: 'V9/V' },
  { mm: 21, chord: 'Gm6', roman: 'borrowed iv(add6)' },
  { mm: 22, chord: 'D/F♯', roman: 'I, first inversion' },
  { mm: 23, chord: 'Em7', roman: 'ii7' },
  { mm: 24, chord: 'Gmaj7 → G♯°7', roman: 'IVmaj7 → vii°7/V' },
]

const PRE_BARS: string[][] = [
  ['A7', 'D6/9', 'Gmaj7', 'Em6/9'],
  ['Bm7', 'A6', 'F♯m7', 'Gmaj7 → A7sus4'],
]

const CHORUS_BARS: string[][] = [
  ['Gmaj9', 'D/F♯', 'Aadd9', 'E9'],
  ['Gm6', 'D/F♯', 'Em7', 'Gmaj7 → G♯°7'],
]

function shiftRows(rows: CorySection['rows'], delta: number): CorySection['rows'] {
  return rows.map((r) => ({ ...r, mm: r.mm + delta }))
}

export const CORY_SECTIONS: CorySection[] = [
  {
    id: 'verse1',
    letter: 'A',
    name: 'Verse 1',
    page: 1,
    start: 1,
    end: 8,
    bars: [
      ['Dmaj7 · D♯°7', 'Em7', 'F♯m7', 'Gm6'],
      ['D6/9', 'E11', 'F♯m7', 'Gm6'],
    ],
    rows: [
      { mm: 1, chord: 'Dmaj7 · D♯°7', roman: 'Imaj7 · vii°7/ii' },
      { mm: 2, chord: 'Em7', roman: 'ii7' },
      { mm: 3, chord: 'F♯m7', roman: 'iii7' },
      { mm: 4, chord: 'Gm6', roman: 'iv(add6)' },
      { mm: 5, chord: 'D6/9', roman: 'I6/9' },
      { mm: 6, chord: 'E11', roman: 'V11/V' },
      { mm: 7, chord: 'F♯m7', roman: 'iii7 (deceptive from E11)' },
      { mm: 8, chord: 'Gm6', roman: 'iv(add6)' },
    ],
    teach: 'Ascending root line D–D♯–E–F♯–G. D♯°7 is the secondary leading-tone chord into Em7. E11 could go to A; it goes to F♯m7 instead — V to vi in the key of A, a deceptive motion inside D major.',
  },
  {
    id: 'pre1',
    letter: 'B',
    name: 'Pre-Chorus',
    page: 1,
    start: 9,
    end: 16,
    bars: PRE_BARS,
    rows: PRE,
    teach: 'Verse chromatic tension eases. Diatonic D major is the floor. Em6/9 uses five tones, all inside D major — a complex symbol is not automatically a foreign chord.',
  },
  {
    id: 'chorus1',
    letter: 'C',
    name: 'Chorus',
    page: 1,
    start: 17,
    end: 24,
    bars: CHORUS_BARS,
    rows: CHORUS,
    teach: 'mm. 20–22 is the sentence of the piece: E9 (secondary dominant) → Gm6 (modal interchange) → D/F♯ (tonic inversion). Two inner voices can fall by half step; D is the common tone.',
  },
  {
    id: 'verse2',
    letter: 'D',
    name: 'Verse 2',
    page: 2,
    start: 25,
    end: 32,
    bars: [
      ['A7sus4 → A7', 'Em7', 'A7', 'Dmaj7'],
      ['Gm6', 'D/F♯', 'F♯m7', 'Gmaj7 → G♯°7'],
    ],
    rows: [
      { mm: 25, chord: 'A7sus4 → A7', roman: 'V7sus4 → V7' },
      { mm: 26, chord: 'Em7', roman: 'ii7' },
      { mm: 27, chord: 'A7', roman: 'V7' },
      { mm: 28, chord: 'Dmaj7', roman: 'Imaj7' },
      { mm: 29, chord: 'Gm6', roman: 'borrowed iv(add6)' },
      { mm: 30, chord: 'D/F♯', roman: 'I, first inversion' },
      { mm: 31, chord: 'F♯m7', roman: 'iii7' },
      { mm: 32, chord: 'Gmaj7 → G♯°7', roman: 'IVmaj7 → vii°7/V' },
    ],
    teach: 'The textbook jazz cadence arrives: Em7–A7–Dmaj7 (ii–V–I). Then Gm6 returns so the borrowed color is not a verse-1 souvenir.',
  },
  {
    id: 'pre2',
    letter: 'E',
    name: 'Pre-Chorus',
    page: 2,
    start: 33,
    end: 40,
    bars: PRE_BARS,
    rows: shiftRows(PRE, 24),
    teach: 'Same changes as B. The form teaches the listener. Performance must change dynamics and texture, not the Roman numerals.',
  },
  {
    id: 'chorus2',
    letter: 'F',
    name: 'Chorus',
    page: 2,
    start: 41,
    end: 48,
    bars: CHORUS_BARS,
    rows: shiftRows(CHORUS, 24),
    teach: 'Same changes as C. Gm6 at m. 45 is the fifth of seven statements. Memory is a harmonic device.',
  },
  {
    id: 'bridge',
    letter: 'G',
    name: 'Bridge',
    page: 3,
    start: 49,
    end: 56,
    bars: [
      ['A6', 'D6/9', 'Em7', 'Gmaj7'],
      ['A7', 'D/F♯', 'Em7', 'Bm7 → A7sus4'],
    ],
    rows: [
      { mm: 49, chord: 'A6', roman: 'V(add6)' },
      { mm: 50, chord: 'D6/9', roman: 'I6/9' },
      { mm: 51, chord: 'Em7', roman: 'ii7' },
      { mm: 52, chord: 'Gmaj7', roman: 'IVmaj7' },
      { mm: 53, chord: 'A7', roman: 'V7' },
      { mm: 54, chord: 'D/F♯', roman: 'I, first inversion' },
      { mm: 55, chord: 'Em7', roman: 'ii7' },
      { mm: 56, chord: 'Bm7 → A7sus4', roman: 'vi7 → V7sus4' },
    ],
    teach: 'Back to diatonic air. New melody, or the old melody in a new register. Do not invent extra alterations here just because you can.',
  },
  {
    id: 'final',
    letter: 'H',
    name: 'Final Chorus',
    page: 3,
    start: 57,
    end: 64,
    bars: [
      ['Gmaj9', 'D/F♯', 'Aadd9', 'E9'],
      ['Gm6', 'D/F♯', 'Em7', 'B7 → Em7'],
    ],
    rows: [
      { mm: 57, chord: 'Gmaj9', roman: 'IVmaj9' },
      { mm: 58, chord: 'D/F♯', roman: 'I, first inversion' },
      { mm: 59, chord: 'Aadd9', roman: 'V(add9)' },
      { mm: 60, chord: 'E9', roman: 'V9/V' },
      { mm: 61, chord: 'Gm6', roman: 'borrowed iv(add6)' },
      { mm: 62, chord: 'D/F♯', roman: 'I, first inversion' },
      { mm: 63, chord: 'Em7', roman: 'ii7' },
      { mm: 64, chord: 'B7 → Em7', roman: 'V7/ii → ii7' },
    ],
    teach: 'Earlier choruses end G♯°7 → A7sus4. Here m. 64 is B7 → Em7. D♯ of B7 resolves to E. One last-chord rewrite turns a repeat into a doorway.',
  },
  {
    id: 'coda',
    letter: 'Coda',
    name: 'Ending',
    page: 3,
    start: 65,
    end: 72,
    bars: [
      ['Em7 → A7', 'Gm6', 'A7sus4 → A7', 'Gmaj7'],
      ['F♯m7 → F°7', 'Em7 → A7', 'D6/9', 'D6/9 (fermata)'],
    ],
    rows: [
      { mm: 65, chord: 'Em7 → A7', roman: 'ii7 → V7' },
      { mm: 66, chord: 'Gm6', roman: 'borrowed iv(add6) — seventh and last' },
      { mm: 67, chord: 'A7sus4 → A7', roman: 'V7sus4 → V7' },
      { mm: 68, chord: 'Gmaj7', roman: 'IVmaj7' },
      { mm: 69, chord: 'F♯m7 → F°7', roman: 'iii7 → chromatic passing °7' },
      { mm: 70, chord: 'Em7 → A7', roman: 'ii7 → V7' },
      { mm: 71, chord: 'D6/9', roman: 'I6/9' },
      { mm: 72, chord: 'D6/9, fermata', roman: 'I6/9' },
    ],
    teach: 'mm. 69–70: F♯m7 → F°7 → Em7. Roots F♯–F–E, a chromatic descent. Close on D6/9, not Dmaj7: 6 and 9 instead of C♯, warm and open, not locked.',
  },
]

export const CORY_DEVICES: { name: string; example: string }[] = [
  { name: 'Diatonic harmony', example: 'Dmaj7, Em7, F♯m7' },
  { name: 'Modal interchange', example: 'Gm6 (seven times)' },
  { name: 'Secondary dominant', example: 'E9, E11, B7' },
  { name: 'Secondary leading-tone chord', example: 'D♯°7, G♯°7' },
  { name: 'Half-diminished equivalence', example: 'Gm6 = Eø7/G' },
  { name: 'Chromatic passing chord', example: 'F°7' },
  { name: 'Extended harmony', example: 'Gmaj9, E11, D6/9' },
  { name: 'Suspended harmony', example: 'A7sus4' },
  { name: 'Inversion', example: 'D/F♯' },
  { name: 'Functional cadence', example: 'Em7 → A7 → D6/9' },
  { name: 'Chromatic voice leading', example: 'G♯ → G → F♯ (and B → B♭ → A)' },
  { name: 'Formal development', example: 'Verse, pre-chorus, chorus, bridge, coda' },
]

export const CORY_QUESTIONS = [
  'Why did you choose this chord?',
  'Where does the harmonic tension resolve?',
  'How does each voice move into the next chord?',
  'What emotional change does the harmony create?',
]

export function coryMeasureCount(): number {
  return CORY_SECTIONS.reduce((n, s) => n + (s.end - s.start + 1), 0)
}

export function coryGm6Count(): number {
  return CORY_SECTIONS.reduce(
    (n, s) => n + s.rows.filter((r) => r.chord.includes('Gm6')).length,
    0,
  )
}

export const CORY_PAGES = [
  { n: 1, label: 'Page 1 — Verse, pre-chorus, chorus', start: 1, end: 24 },
  { n: 2, label: 'Page 2 — Verse 2, pre-chorus, chorus (same changes, new texture)', start: 25, end: 48 },
  { n: 3, label: 'Page 3 — Bridge, final chorus, coda', start: 49, end: 72 },
] as const

export type VoicingCol = { mm: string; chord: string; lh: string; rh: string; move: string }

export const CORY_VOICINGS: {
  id: string
  title: string
  why: string
  cols: VoicingCol[]
}[] = [
  {
    id: 'ascent',
    title: 'Studio voicing — mm. 1–4 (the climb)',
    why: 'The bass is the lesson: D–D♯–E–F♯–G. Hold common tones in the right hand. This is a studio sketch, not Cory’s unpublished voicing.',
    cols: [
      { mm: '1a', chord: 'Dmaj7', lh: 'D', rh: 'A · C♯ · F♯', move: 'Imaj7. 5–7–3.' },
      { mm: '1b', chord: 'D♯°7', lh: 'D♯', rh: 'A · C · F♯', move: 'C♯ falls to C. A and F♯ stay. vii°7/ii.' },
      { mm: '2', chord: 'Em7', lh: 'E', rh: 'G · B · D', move: 'Resolve the climb. ii7.' },
      { mm: '3', chord: 'F♯m7', lh: 'F♯', rh: 'A · C♯ · E', move: 'Root still rising. iii7.' },
      { mm: '4', chord: 'Gm6', lh: 'G', rh: 'B♭ · D · E', move: 'Borrowed iv. B♭ is the new color. E is the sixth (and the root of Eø7).' },
    ],
  },
  {
    id: 'sentence',
    title: 'Studio voicing — mm. 20–22 (the sentence)',
    why: 'Two inner voices fall by half step. D is the common tone. Do not arpeggiate. Play it as three people walking downstairs together.',
    cols: [
      { mm: '20', chord: 'E9', lh: 'E', rh: 'D · G♯ · B', move: 'V9/V. G♯ and B are the teeth. D is already the common tone.' },
      { mm: '21', chord: 'Gm6', lh: 'G', rh: 'D · G · B♭', move: 'G♯→G, B→B♭, D stays. Add E in an inner voice if the sixth must speak.' },
      { mm: '22', chord: 'D/F♯', lh: 'F♯', rh: 'D · F♯ · A', move: 'G→F♯, B♭→A, D stays. Tonic, first inversion — the third in the bass sings.' },
    ],
  },
  {
    id: 'coda',
    title: 'Studio voicing — mm. 69–72 (chromatic close)',
    why: 'Roots F♯–F–E, then the ii–V, then D6/9 without C♯. Warm close. Not a locked maj7.',
    cols: [
      { mm: '69a', chord: 'F♯m7', lh: 'F♯', rh: 'A · C♯ · E', move: 'iii7.' },
      { mm: '69b', chord: 'F°7', lh: 'F', rh: 'A♭ · B · D', move: 'C♭=B, E𝄫=D. Passing °7. Keep D.' },
      { mm: '70a', chord: 'Em7', lh: 'E', rh: 'G · B · D', move: 'ii7. Bass arrived by half step.' },
      { mm: '70b', chord: 'A7', lh: 'A', rh: 'G · C♯ · E', move: 'V7. 7–3–5.' },
      { mm: '71–72', chord: 'D6/9', lh: 'D', rh: 'E · F♯ · A · B', move: 'No C♯. 9–3–5–6. Fermata on 72. Leave the door open.' },
    ],
  },
]

export const CORY_D69_TONES: { tone: string; role: string }[] = [
  { tone: 'D', role: 'Root' },
  { tone: 'F♯', role: '3rd' },
  { tone: 'A', role: '5th' },
  { tone: 'B', role: '6th (instead of C♯)' },
  { tone: 'E', role: '9th' },
]

export const CORY_MELODY = {
  claim:
    'The chart is complete as harmony. The piece is not complete until a melody, a real voicing, a rhythm, and a motive exist. Do not add chords. Write the line.',
  rules: [
    'Sing fixed-do first. D major: Re Mi Fi Sol La Ti Di Re. On Gm6, B♭ is Te.',
    'Chord tone on beat 1 of each bar. Approach tones may sit on the ands.',
    'Write one cell of 4–8 notes for Verse 1. Repeat it on the pre-chorus. Break it once — not every bar.',
    'The color note of the piece is B♭. Save it for Gm6. If B♭ appears on Gmaj7 you have mixed costumes.',
    'Chorus mm. 20–22: let the inner voices fall; the melody may hold D or follow G♯–G–F♯. Pick one. Do both and you have written an exercise, not a song.',
    'Bridge: new register or a new cell. No extra alterations.',
    'Coda: the line should descend with the bass F♯–F–E, or stay on D while the bass moves. One of those two sentences.',
    'Range for a sung verse: about D4 to B4. If you need C♯6, you are avoiding the song.',
  ],
}

export const CORY_CHORUS_DOOR = [
  { where: 'Choruses C and F (mm. 24, 48)', chord: 'Gmaj7 → G♯°7', roman: 'IVmaj7 → vii°7/V', next: 'Points at A. The loop can return.' },
  { where: 'Final chorus H (m. 64)', chord: 'B7 → Em7', roman: 'V7/ii → ii7', next: 'D♯ resolves to E. The coda begins without a new tune.' },
]
