export const SONG = {
  kicker: 'The missing book · how a song gets written',
  title: 'Not a mutation. A voice.',
  thesis:
    'Harmony books teach doors. Fake books teach other people’s houses. Almost no jazz book walks a student through writing a song that would still be theirs if the jury hated jazz. That is this lab.',
  boulanger:
    'Boulanger did not manufacture Debussys or Piazzollas. She made the craft instinctive, then she heard what the student was hiding — color, tango, a ballad in D — and she refused to upgrade them out of it. We take how Gryce, Waller, and Johnson build a song. We do not take the song. If the page sounds like the photograph, it failed. If it sounds like all fifteen artists at once, it failed harder.',
}

export const HOW_THEY_BUILD: {
  id: string
  who: string
  paper: string
  feeling: string
  steps: string[]
  take: string
  leave: string
}[] = [
  {
    id: 'gryce',
    who: 'Gigi Gryce',
    paper: '“Up In Quincy’s Room” — the 1953 paper on the stand',
    feeling: 'A room that dances and will not sit still. Minor as home, not as sad.',
    steps: [
      'Name the room: a tonic color that can last (for him, i add6 — Cm6). Invent yours. Do not steal his ostinato.',
      'Decide the dance: Latin, swing, ballad. The left hand is the room’s floor. Write two bars of it before any ii–V.',
      'Pressure without changing house: one ii–V a half step too high, then the real cadence. That is how he tightens air. Use the device. Write new roots.',
      'A bridge that travels: a sequence (descending ii–Vs, or rising roots) that is not the A-section with a hat. Then home.',
      'Title the room. If the title could be his title, the room is still his.',
    ],
    take: 'Tonic as a color that stays. Dance bass as composition. Harmonic pressure as a half-step lie that resolves.',
    leave: 'His riff, his bridge rungs, his title, his C-minor souvenir.',
  },
  {
    id: 'waller',
    who: 'Thomas “Fats” Waller',
    paper: '“Functionizin’” — the 1935 paper on the stand',
    feeling: 'Function as sport. The left hand is a drummer who went to church and the racetrack.',
    steps: [
      'Write the left hand first, fully. Bass then chord. If you cannot play 16 bars of left hand alone, you do not have a song yet.',
      'Name every chord’s job out loud: I, vi, II7, V. Waller functionizes. A chord that is only “pretty” is not in this house.',
      'Give the right hand a tune that works in octaves in a noisy room. Then let it joke — one crush, one late jab — not a joke every bar.',
      'Chromatic bass into one arrival. That is the left hand’s sentence.',
      'If a dancer cannot count it, it is an etude. Keep writing until a dancer can.',
    ],
    take: 'Function named. Stride as form. Joke as a single event.',
    leave: 'His licks, his breaks, the 1935 right-hand circus.',
  },
  {
    id: 'johnson',
    who: 'James P. Johnson',
    paper: '“Blues For Fats” — the 1948 paper on the stand',
    feeling: 'Slow speech. The teacher writing for the student who got famous. Time to hear 3 and 7.',
    steps: [
      'Count 12. Slow. The space between bass and chord is the blues. Do not fill it because you are nervous.',
      'Melody that can be orated in octaves. Rest in bar 4 or 8 or 12. The run is a laugh after the sentence.',
      'IV is a room (bars 5–6), not a visit. Color it (6, minor iv) without abandoning the sentence.',
      'Bars 11–12 announce the next chorus. Theater, not a stamp.',
      'Title it for a person in the room. Not for Fats. Johnson already did that.',
    ],
    take: 'Slow stride as oration. IV as a room. The run after the sentence.',
    leave: 'His 8va pages, his specific laughs, the dedication that is already in history.',
  },
]

export const HOW_YOU: { n: string; title: string; do: string }[] = [
  {
    n: '1',
    title: 'Name the feeling first',
    do: 'One sentence that is not a chord. Panic. A porch. A joke in a loud room. A throat full of weeping. If you start with “I’ll do a ii–V,” you will write a mutation.',
  },
  {
    n: '2',
    title: 'Protect what you would keep',
    do: 'Boulanger’s Piazzolla question: what stays if a jury hates jazz? Write that in the margin. Cory’s answer was a ballad with Gm6, not a fugue.',
  },
  {
    n: '3',
    title: 'Borrow two tools from one maker',
    do: 'From Gryce or Waller or Johnson — two devices, not the tune. One maker. Fifteen makers at once is the mutation this book exists to stop.',
  },
  {
    n: '4',
    title: 'Write the floor, then the sentence',
    do: 'Changes with no melody. Then a cell of 4–8 notes. Repeat it. Break it once. Sing fixed-do with the lid closed.',
  },
  {
    n: '5',
    title: 'Title it with a name that is yours',
    do: 'If the title could be their title, the song is still theirs. Then play it for the salon and take two of the four questions. Do not explain first.',
  },
]

export const FAIL = [
  'It could be sung to the photograph (Quincy’s Room, Functionizin’, Blues For Fats). That is theft dressed as homework.',
  'A teacher hears all fifteen artists and none of you. That is the mutation.',
  'You started with chords and never named a feeling.',
  'You “jazzed” a song you are ashamed of. Piazzolla almost did that. Boulanger stopped him. We stop you.',
  'The left hand is a guess. If it is stride or Latin, write it out.',
]

export const FINALS = [
  {
    id: 'tools',
    name: 'Final T — Tools',
    what: 'Prove you can hold one language. 16 bars. Three devices from one chapter. The teacher should be able to name the maker. This is craft, not the career.',
  },
  {
    id: 'voice',
    name: 'Final V — Voice',
    what: 'The real exam. 32 bars (or 12, or 16 — the form that the feeling asks). Feeling named first. Two tools from one maker. Title yours. If the teacher says “that’s Gryce,” rewrite. If they say your name, you passed.',
  },
]
