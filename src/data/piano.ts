export const PIANO_LINEAGE = {
  title: 'Piano desk',
  lineage: 'Irma Wolpe (“music is the sound of motion”) → Lily Friedman (Juilliard; New York Times, August 2026) → this studio.',
  names: 'Fixed-do. C is Do on the keyboard and on the violin. We do not switch systems because the child is young.',
  delay: 'Lily Friedman’s teaching in this house is about a specific contact: a change in the angle of a pinky can change the sound. That is the standard. Vague “play nicely” is not a lesson.',
}

export type PianoBlock = {
  n: number
  title: string
  how: string[]
}

export const PIANO_PATH: PianoBlock[] = [
  {
    n: 1,
    title: 'The bench and the forearm',
    how: [
      'Forearm roughly level with the keys. Sitting too low makes the wrist break; too high makes the fingers stab.',
      'The shoulder is not a second pianist. If it lifts on every forte, the sound is coming from the wrong floor of the building.',
    ],
  },
  {
    n: 2,
    title: 'A finger that walks, not a finger that pecks',
    how: [
      'Wolpe: sound is motion. The key is a distance you travel, not a button you poke.',
      'Fingertip contact, live wrist. The pinky stands; it does not collapse and it does not claw.',
    ],
  },
  {
    n: 3,
    title: 'Weight versus key-speed',
    how: [
      'Forte is not a hit. It is more speed and more mass, released into the key, with a follow-through.',
      'Piano is not a freeze. It is a slower, smaller motion that still arrives at the bottom of the key when the music needs a true piano, not a ghost.',
    ],
  },
  {
    n: 4,
    title: 'Five-finger positions, then a scale that is a chain of them',
    how: [
      'Do not “pass the thumb” as a panic. The thumb is prepared. The arm helps the hand into the next neighborhood.',
      'NYSSMA piano scales are hands together, multiple octaves at the higher levels. See the NYSSMA page. Confirm tempo in the current Manual.',
    ],
  },
  {
    n: 5,
    title: 'Fixed-do at the keyboard',
    how: [
      'Name the scale before you play it. C major is Do Re Mi Fa Sol La Ti Do — not “C D E” only.',
      'Accidentals keep their letter and change the syllable (Fi, Di, Me).',
    ],
  },
  {
    n: 6,
    title: 'A singing line in the right hand, a true bass in the left',
    how: [
      'Chamber-music ears: Lily Friedman’s life is trio and collaboration. The left hand is a colleague, not a metronome with extra notes.',
      'Balance: if the accompaniment is louder than the aria, you are practicing a different piece.',
    ],
  },
  {
    n: 7,
    title: 'Pedal as a harmonic decision',
    how: [
      'Change pedal when the harmony changes, not when the bar line happens to fall.',
      'Clear with the change of chord. Blur is a choice for color, not a default because the room is dry.',
    ],
  },
  {
    n: 8,
    title: 'The week: scales, a study, a piece',
    how: [
      'Same ballet logic as the violin book: do not skip around five method books. One technical study (Czerny, or Hanon only as a doctor’s prescription, not as a religion), one piece, the scale set for the NYSSMA level.',
      'Twenty minutes of scales at the upper levels is not optional. The Manual’s sixteenth-note tempos at Levels V–VI are a lifestyle, not a Thursday surprise.',
    ],
  },
]

export const PIANO_BUY = [
  { title: 'A licensed edition of the current piece (Henle, Wiener Urtext, or the publisher named in the NYSSMA Manual)', why: 'No random PDFs. Festival rules and musical text both matter.' },
  { title: 'A scale book that matches the Manual’s octave counts', why: 'The Manual is the exam. The book is the gym.' },
  { title: 'Czerny as assigned — not the entire ocean', why: 'One study, a job, like Kreutzer. Not “do Czerny.”' },
  { title: 'Bach — Riemenschneider 371 Harmonized Chorales (licensed)', why: 'Boulanger’s keyboard: four voices, open score, transpose. We name the book. We do not reprint it.' },
]
