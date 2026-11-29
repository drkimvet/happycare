export type Pillar = {
  id: string
  n: number
  title: string
  claim: string
  keys: { notes: string[]; label: string; caption: string }[]
  how: string[]
  drill: string
}

export const BOULANGER = {
  kicker: 'The desk · Nadia Boulanger',
  title: 'Rigor so the voice can be itself',
  thesis:
    'Boulanger did not sell a house style. She made students so fluent in the mechanics that they could stop imitating her and start sounding like themselves. Talent she would not claim to give. Tools she would not withhold.',
  piazzolla:
    'When Piazzolla arrived as a “serious” composer, she heard the tango he was hiding. She did not upgrade him out of it. Cory’s ballad is that tango: jazz-pop form, romantic color, Gm6 as a thesis — not a costume he should abandon for a fugue.',
  address: '36 rue Ballu, Paris — Wednesday afternoons. Performers, composers, and thinkers in one room. Scores open. No autopilot.',
}

export const PILLARS: Pillar[] = [
  {
    id: 'fundamentals',
    n: 1,
    title: 'Total command of the fundamentals',
    claim:
      'Artistic freedom without craft is a rumor. Hear with the eyes; see with the ears. Solfège, keyboard harmony, and rhythmic dictation until theory is a reflex.',
    keys: [
      {
        notes: ['D', 'E', 'F♯', 'G', 'A', 'B', 'C♯'],
        label: 'D major in fixed-do — C is still Do',
        caption: 'D=Re, E=Mi, F♯=Fi, G=Sol, A=La, B=Ti, C♯=Di. Boulanger’s class said Si for B. We say Ti. The law does not move.',
      },
      {
        notes: ['D', 'F♯', 'A', 'C♯'],
        label: 'Dmaj7 as four voices, not a guitar symbol',
        caption: 'Sing Do? No — Re, Fi, La, Di. If you cannot sing the chord, you do not own the chord.',
      },
    ],
    how: [
      'Sight-sing first. Play second. Name every pitch in fixed-do before a finger moves.',
      'Keyboard harmony: SATB at the piano, then shells, then the voicing the music actually needs.',
      'Rhythmic dictation: clap the phrase with no instrument. Write it. Then play it. If the page and the body disagree, the page is not yet heard.',
      'Bach at the keyboard from open score — buy a licensed chorale book (Riemenschneider 371). Transpose a tone. Every voice is a person. We do not reprint Bach here.',
    ],
    drill:
      'Cory this week: sing the roots of mm. 1–8 in fixed-do (Re–Mi–Fi–Sol…). Then sing chord tones of Gm6 (Sol–Te–Re–Mi). Then play Verse 1 SATB, one chord a breath. Then eight bars of a Bach chorale in D, all four voices, slow. Transpose the chorale to E♭. Buy the book.',
  },
  {
    id: 'individual',
    n: 2,
    title: 'Teach the student, not a system',
    claim:
      'She could not give talent, only the tools to use it. No clones. Look past what the student thinks they should write. Find what actually moves them — jazz, folk, classical, pop — and make that fluent.',
    keys: [
      {
        notes: ['G', 'B♭', 'D', 'E'],
        label: 'Cory’s voice is already on the page — Gm6',
        caption: 'This is not “less serious than Bach.” It is the color he chose seven times. Finish the song. Do not replace it with a more respectable homework.',
      },
    ],
    how: [
      'Name the real music: for Cory, a jazz-pop ballad with romantic harmony. That is the assignment, not a prelude to a different career.',
      'Diagnose the bottleneck: technique, listening, or self-doubt. Assign to the root, not to the symptom.',
      'If the chart is already college grammar, more chords are a stall. Melody and voice leading are the next tools.',
    ],
    drill:
      'Ask Cory once, and write the answer in the score margin: what in this ballad would you still want if a jury hated jazz? Protect that. Cut the rest only if it is showing off.',
  },
  {
    id: 'attention',
    n: 3,
    title: 'Active attention',
    claim:
      'A beginner’s exercise received the same seriousness as a symphony. No mechanical notes. Why does this chord resolve. Why is the phrase this shape. Blunt about the flaw; clear that the standard is belief, not taste.',
    keys: [
      {
        notes: ['E', 'G♯', 'B', 'D', 'F♯'],
        label: 'Stop on E9 until it is a decision',
        caption: 'V9/V. It could go to A. In the ballad it goes to Gm6. If Cory cannot say why, he is decorating.',
      },
    ],
    how: [
      'Four questions, every chord, out loud. Not as a worksheet — as the lesson.',
      'Never let Gm6 be a stamp. Hear B♭ as the borrowed pitch. Feel E as the door to Eø7.',
      'Honesty with care: “this inner voice is lazy” is a gift if the next sentence is the fix.',
    ],
    drill:
      'Twenty minutes on mm. 20–22 only. Sing G♯–G–F♯. Sing B–B♭–A. Hold D. If the answers are recited from the analysis page, start over with the lid closed.',
  },
  {
    id: 'salon',
    n: 4,
    title: 'A living room, not a practice closet',
    claim:
      'Wednesday at 36 rue Ballu: performers, composers, thinkers. Music as a shared argument. Students play for each other. Critique is a craft. Isolation is not seriousness.',
    keys: [],
    how: [
      'Studio class every week. One student plays. Peers may not say “I liked it.” They may ask one of the four questions or name one voice that moved.',
      'Read a score together — Bach chorale or eight bars of Cory. Two people at the keyboard, or SATB in the room.',
      'One short debate: borrowed iv or secondary dominant — which did the music need. No winner. Clarity.',
    ],
    drill:
      'This Wednesday: Cory plays mm. 17–24. One peer asks why m. 20 is E9 and not A7. One peer sings the inner descent. Then eight bars of Bach, open score. Then silence before talk.',
  },
]

export const QUESTIONS = [
  'Why did you choose this chord?',
  'Where does the harmonic tension resolve?',
  'How does each voice move into the next chord?',
  'What emotional change does the harmony create?',
]

export const BOTTLENECKS: { id: string; name: string; signs: string; assign: string }[] = [
  {
    id: 'technique',
    name: 'Technical gap',
    signs: 'Can name Gm6. Cannot play it as SATB, or the inner voices jump. Hands do not know the keys the mouth is selling.',
    assign: 'Keyboard harmony only: Verse 1, four parts, no pedal, one chord per breath. Then shells. Then the voicing you will actually use.',
  },
  {
    id: 'listening',
    name: 'Listening discipline',
    signs: 'The chart is clever; the ear cannot sing the bass. Fixed-do fails on Fi and Di. Dictation is guessed.',
    assign: 'Lid closed. Sing mm. 1–8 roots, then Gm6 tones, then the E9–Gm6–D/F♯ descent. Open the lid only to check. Use Practice: drone on D (Re).',
  },
  {
    id: 'doubt',
    name: 'Self-doubt (often dressed as ambition)',
    signs: 'Wants to add chords so it will look like “real jazz.” Apologizes for pop form. Asks to write a fugue instead of finishing the ballad.',
    assign: 'Piazzolla rule. No new symbols this week. Melody cell, four-part mm. 20–22, fermata on D6/9. The song is the talent. The tools serve it.',
  },
]

export const SALON = {
  title: 'Wednesday salon — Studio Kim',
  after: 'After Boulanger’s Wednesdays at 36 rue Ballu',
  minutes: 75,
  agenda: [
    { t: '0:00', w: 'Silence. Scores open. No phones on the stand.' },
    { t: '0:05', w: 'One student plays eight to sixteen bars. No spoken preface, no apology.' },
    { t: '0:15', w: 'Two peer questions from the four. No “I liked it.” Name a voice or a resolution.' },
    { t: '0:30', w: 'Teacher: one blunt sentence about the real bottleneck, then the fix for next week.' },
    { t: '0:40', w: 'Open-score Bach, eight bars, together. Transpose if it is too comfortable.' },
    { t: '0:55', w: 'One debate: one harmonic choice in the piece just heard. Then stop talking and sing the cadence.' },
    { t: '1:10', w: 'Assign in writing. End on time. Belief is a calendar, not a speech.' },
  ],
}

export const CORY_WEEK: { hour: string; title: string; do: string[] }[] = [
  {
    hour: 'Hour 1',
    title: 'Ear, keyboard, Bach',
    do: [
      'Fixed-do on D major, then on Gm6 (Sol Te Re Mi).',
      'Verse 1 SATB at the piano. One chord, one breath.',
      'Eight bars of a licensed Bach chorale in D, four voices. Transpose to E♭.',
    ],
  },
  {
    hour: 'Hour 2',
    title: 'The ballad is the talent',
    do: [
      'Write the 4–8 note melody cell for Verse 1. Repeat it on the pre-chorus with one break.',
      'If you reach for a denser chord, stop. Ask which of the four questions it answers. If none, delete it.',
      'Margin note: what stays if a jury hates jazz.',
    ],
  },
  {
    hour: 'Hour 3',
    title: 'Active attention on mm. 20–22',
    do: [
      'Four parts. G♯→G→F♯, B→B♭→A, D held, bass E–G–F♯.',
      'Sing it lid closed. Then play it.',
      'Salon: play mm. 17–24 for the room. Take two questions. Do not explain first.',
    ],
  },
]

export const OTHER_DESKS: { who: string; apply: string }[] = [
  {
    who: 'Violin (Path, any chapter)',
    apply:
      'Sight-sing the line in fixed-do before the bow. Then play. DeLay’s question is Boulanger’s attention in another room: what is your concept of this phrase? Collé is not martelé — name the stroke as you would name a chord.',
  },
  {
    who: 'Piano (Wolpe → Friedman desk)',
    apply:
      'Keyboard harmony is not a theory elective. It is the same contact as a pinky angle: either the inner voice is a person or it is furniture. Fixed-do at the bench. Bach chorales as motion, not as stickers. The rising scale that steals breath is stretto, not crescendo.',
  },
  {
    who: 'Artist Harmony (the book)',
    apply:
      'Grammar so the artist languages do not become costumes. After fluency, one language at a time — Monk or Evans or Cory’s own ballad. Boulanger would fail a mash of all twelve.',
  },
]
