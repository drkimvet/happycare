export const BREATH = {
  kicker: 'Piano · ascent that does not release',
  title: 'The climb that steals the breath',
  thesis:
    'A rising scale is usually escape: energy forward, air opening. Breathlessness is the opposite job. Height must mean pressure, not freedom. Crescendo and speed alone will not do it. The ear has to lose a place to inhale.',
  choice:
    'Two sensations share this desk: panic (breath getting shorter, irregular) and no-exit suffocation (you climb, the room does not). Stretto is the hinge. Accelerando is only the clock. Crescendo is only the chest. Use all three only if you can name which one is speaking.',
}

export const WHY_ASCENT = [
  {
    name: 'Ascent as failed escape',
    what: 'The line goes up because it is trying to get out. The top is not a window. It is a ceiling.',
  },
  {
    name: 'Ascent as pressure',
    what: 'Higher should feel lighter. Make it feel heavier. Register rises; psychological space shrinks.',
  },
  {
    name: 'Ascent as shortened breath',
    what: 'The phrase wants to be one inhale. It is chopped into smaller, less regular gasps.',
  },
  {
    name: 'Ascent as saturation',
    what: 'Eventually there is no “up” left. The last notes occupy the same air as the ones that have not finished.',
  },
]

export const FOUR_PLAYS = [
  {
    n: '1',
    title: 'Density, not a volume ramp',
    what: 'Start with space in the low register. Climb by putting more events between the beats — not by shouting. The listener is crowded, not applauded.',
  },
  {
    n: '2',
    title: 'Steal the phrase’s breath',
    what: 'A scale that should be one bow of air gets tiny delays on the way up. Will to the next note, and the will is blocked. Never a regular accent grid — that is a march, or a Czerny.',
  },
  {
    n: '3',
    title: 'Do not bless the top',
    what: 'Ordinary playing opens and brightens at the high note. Arrive and stay unstable. Louder, unresolved, not arrived. The cadence is a lie you refuse.',
  },
  {
    n: '4',
    title: 'Pedal as dirty air, not a blanket',
    what: 'Do not floor the pedal into soup. Change of harmony with residue still in the box. Space clouds. There is no alley to walk out.',
  },
]

export const KINDS = [
  {
    id: 'panic',
    name: 'Panic',
    feel: 'Breath getting shorter, less regular. The next inhale is late and too small.',
    sound: 'Irregular rhythm, sudden dynamic cracks, accents you cannot predict. Stretto entries that shrink unevenly.',
  },
  {
    id: 'pressure',
    name: 'Pressure',
    feel: 'A weight on the chest. Continuous, not jagged.',
    sound: 'Sustained climb, rhythm packing tighter, harmony that will not cadence. Crescendo may help. It cannot lead.',
  },
  {
    id: 'weep',
    name: 'The weep that fills the throat',
    feel: 'A sung line that will not let the note go. Delay of the phrase. Not this week’s assignment unless the melody is already a song.',
    sound: 'Legato that overholds. Rubato that is grief, not chic. Cory’s ballad may need this in the chorus — separately from the climb.',
  },
  {
    id: 'no-exit',
    name: 'No-exit suffocation',
    feel: 'Running upward in a room with no door.',
    sound: 'Narrow left-hand trap, held dissonance, saturating pedal, imitation that occupies the same air. Stretto plus a bass that will not leave.',
  },
]

export const TOOLS = [
  {
    name: 'Stretto',
    effect: 'A following voice enters before the leading voice has finished. Density of thought, not of metronome.',
    breath: 'Feelings overlap. There is no gap in which to inhale.',
  },
  {
    name: 'Accelerando',
    effect: 'Time itself tightens. Kinetic energy up.',
    breath: 'The breath gets faster. Necessary for panic. Insufficient alone — a race can still feel like open air.',
  },
  {
    name: 'Crescendo',
    effect: 'Acoustic pressure. More mass in the room.',
    breath: 'The chest is squeezed. Without stretto or stalled harmony it is only “getting louder.”',
  },
]

export const EXPERIMENTS = [
  {
    id: 'a',
    title: 'A — Gradual pressure',
    scale: 'C4 → D4 → E4 → F4 → G4 → A4 → B4 → C5, then the next octave the same way.',
    notes: ['C', 'D', 'E', 'F', 'G', 'A', 'B'],
    how: [
      'First octave: space. Almost too much air.',
      'From F or G: pull the inside of the beat forward. Not a tempo marking — a theft of the rest.',
      'B4 raises the discord (add the left-hand tritone). C5 does not get a rest.',
      'Second octave: pack rhythm and harmony, not only dynamic.',
    ],
  },
  {
    id: 'b',
    title: 'B — Breath that breaks on the way up',
    scale: 'C4–D4–E4  /  F4–G4  /  A4–B4–C5',
    notes: ['C', 'D', 'E', 'F', 'G', 'A', 'B'],
    how: [
      'Three groups. The gaps are not rests. They are stalled inhales.',
      'First gap almost invisible. Last gap late, too short, a little wrong.',
      'If the gaps become equal, you have written a study in three-bar phrases. Start over.',
    ],
  },
  {
    id: 'c',
    title: 'C — No door',
    scale: 'RH climbs C4 to C5. LH repeats a narrow unstable cell and will not follow.',
    notes: ['C', 'F', 'G♭'],
    how: [
      'Left hand: a small trap. C–G♭, or C–F–G♭, or a low C that never cadences.',
      'Right hand tries to leave. Left hand keeps the same room.',
      'At C5 do not resolve. Stay on the trap. That is suffocation, not a high note.',
    ],
  },
]

const rest = (n: number) => Array.from({ length: n }, () => null as string | null)

export const STRETTO_MAPS = [
  {
    id: 'imitation',
    title: 'Imitation with air — not yet stretto',
    caption: 'LH waits until RH has finished the octave. There is a place to breathe. This is courtesy, not pressure.',
    rows: [
      { name: 'RH', cells: ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C', ...rest(8)] },
      { name: 'LH', cells: [...rest(8), 'C', 'D', 'E', 'F', 'G', 'A', 'B', 'C'] },
    ],
  },
  {
    id: 'stretto',
    title: 'Stretto — the follower enters while the leader is still climbing',
    caption: 'Subject not finished. Second voice already in. This is the technique. Notes are not merely faster.',
    rows: [
      { name: 'RH', cells: ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C', 'D', 'E', 'F', 'G', ...rest(4)] },
      { name: 'LH', cells: [...rest(4), 'C', 'D', 'E', 'F', 'G', 'A', 'B', 'C', 'D', 'E', 'F', 'G'] },
    ],
  },
  {
    id: 'panic',
    title: 'Entries shrink — panic inside the stretto',
    caption: 'First gap four notes, then two, then one. Uneven on purpose. A clean 4–2–1 grid is a machine. Miss a beat once.',
    rows: [
      { name: 'RH', cells: ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'A', 'B', 'C', 'D'] },
      { name: 'LH', cells: [...rest(4), 'C', 'D', 'E', 'F', null, 'C', 'D', 'E', 'C', 'D', 'E', 'F'] },
    ],
  },
  {
    id: 'trap',
    title: 'Stretto against a trap — no-exit',
    caption: 'RH still climbs. LH starts the same figure, then refuses to leave C–G♭. Overlap plus a locked room.',
    rows: [
      { name: 'RH', cells: ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'A', 'B', 'C', '—'] },
      { name: 'LH', cells: [...rest(3), 'C', 'D', 'E', 'C', 'G♭', 'C', 'G♭', 'C', 'G♭', 'C', 'G♭', 'C', 'G♭'] },
    ],
  },
]

export const CORY_CLIMB = {
  title: 'Cory’s climb is already this problem',
  what: 'mm. 1–4 of the ballad: D–D♯–E–F♯–G. If that bass is a staircase into sunlight, the lesson failed. It is a failed escape into Gm6 — borrowed, unresolved in feeling even when the Roman numeral is “only iv.”',
  do: [
    'Play the roots as a right-hand scale, D4 to G4, then keep going to D5. Do not cadence Dmaj7 at the top.',
    'Left hand enters the same D–E–F♯–G figure two notes late (stretto). Then one note late.',
    'At the top: D♯°7 or Gm6. Not D6/9. Save D6/9 for the real coda, where air returns on purpose.',
    'Second octave: pack the inner beat. Pedal with residue. No regular accents.',
  ],
}

export const ETUDE = {
  title: 'Studio etude — “No Door” (C, then D)',
  feel: 'One minute. No metronome until the third pass. Pass 1: imitation with air. Pass 2: stretto. Pass 3: stretto plus trap plus shrinking entries.',
  bars: [
    ['RH starts C scale', 'keep climbing', 'LH enters (2 beats late)', 'do not cadence'],
    ['entries shrink', 'LH trap C–G♭', 'high C, still unstable', 'cut. no resolution'],
  ],
}

export const DONT = [
  'Crescendo the whole way and call it panic. That is a haircut getting louder.',
  'Equal gaps. Equal accents. That is a march or a finger study.',
  'Unison doubling in both hands. That is thickness. It is not stretto.',
  'Brighten and pedal-clear on the top C. That is arrival. Arrival is the enemy of this page.',
  'Apply this to Cory’s whole 72 bars. The ballad also needs air. Suffocation is a room you enter and leave. If every chorus chokes, nothing chokes.',
]
