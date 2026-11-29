export type GrammarChapter = {
  id: string
  n: number
  title: string
  goal: string
  keys: { notes: string[]; label: string; caption: string }[]
  how: string[]
  drill: string
}

export const GRAMMAR: GrammarChapter[] = [
  {
    id: 'keyboard',
    n: 1,
    title: 'The keyboard is the map',
    goal: 'See intervals as shapes, not as theory words. Fixed-do stays: C is Do, even when the tune is in E♭.',
    keys: [
      {
        notes: ['C', 'E', 'G'],
        label: 'Major third + perfect fifth — C (Do–Mi–Sol)',
        caption: 'The white-key triangle. Everything else is this triangle moved or bruised.',
      },
      {
        notes: ['C', 'E♭', 'G'],
        label: 'Minor third — C–E♭–G (Do–Me–Sol)',
        caption: 'The third is the mood. Fifth stays. Students who “feel minor” without seeing the third will fake it.',
      },
      {
        notes: ['C', 'F♯'],
        label: 'Tritone — C to F♯',
        caption: 'The engine of dominant harmony. Three whole steps. It wants to resolve. Monk will later refuse to let it.',
      },
    ],
    how: [
      'Name every highlighted key in fixed-do out loud before you play it.',
      'Play the interval both directions. Hear the beats. The tuner in Practice is a check, not a leash.',
      'A voicing you cannot find in two seconds on the keyboard is not a voicing you own.',
    ],
    drill: 'Two minutes: all twelve tritones, slow. Then all twelve major thirds. No pedal.',
  },
  {
    id: 'sevenths',
    n: 2,
    title: 'Four families of seventh chords',
    goal: 'Maj7, 7, m7, m7♭5. Every jazz chart is these four, then tensions, then lies (slash chords).',
    keys: [
      {
        notes: ['C', 'E', 'G', 'B'],
        label: 'Cmaj7 — Do Mi Sol Ti',
        caption: 'Ionic rest. Do not add a random 6 unless the line asks.',
      },
      {
        notes: ['C', 'E', 'G', 'B♭'],
        label: 'C7 — Do Mi Sol Te',
        caption: 'Dominant. The tritone is E–B♭. That is the sentence.',
      },
      {
        notes: ['D', 'F', 'A', 'C'],
        label: 'Dm7 — Re Fa La Do',
        caption: 'The ii chord. In major, this is the porch of V.',
      },
      {
        notes: ['B', 'D', 'F', 'A'],
        label: 'Bm7♭5 — Ti Re Fa La',
        caption: 'Half-diminished. In minor, this is the iiø. Students mix it with dim7. They are not cousins you can swap.',
      },
    ],
    how: [
      'Sing 1–3–5–7 of each family on one root, then move the root.',
      'Tensions 9, 11, 13 are scale tones above 7. They are not decorations you sprinkle when bored.',
      '♭9, ♯9, ♯11, ♭13 are dominant colors. They belong to 7 chords unless a modal tune says otherwise.',
    ],
    drill: 'Around the cycle of fifths: maj7, 7, m7, m7♭5 on each root. One quality per bar, quarter = 60.',
  },
  {
    id: 'two-five',
    n: 3,
    title: 'The cadence: ii–V–I',
    goal: 'This is the English sentence of tonal jazz. If you cannot hear it, you cannot speak Parker, Powell, or a lead sheet.',
    keys: [
      {
        notes: ['D', 'F', 'A', 'C'],
        label: 'ii — D-7',
        caption: 'Porch.',
      },
      {
        notes: ['F', 'A', 'B', 'E'],
        label: 'V — G7 rootless (B–F–A–E = 3–♭7–9–13)',
        caption: 'The tritone B–F is still G7, even with no G in the right hand. Left hand can take the root, or the bass player will.',
      },
      {
        notes: ['E', 'A', 'B', 'D'],
        label: 'I — Cmaj7 rootless (E–A–B–D = 3–6–7–9)',
        caption: 'Evans lives here. The third and seventh do the grammar. Roots are optional in the right hand.',
      },
    ],
    how: [
      'Always voice 3 and 7 first. Then add 9/13. Never stack 1–3–5–7 in the right hand as a default after week two.',
      'Guide tones: 7 of ii walks to 3 of V walks to 7 of I (or the other pair). That walk is the cadence.',
      'Minor cadence: iiø – V7♭9 – i. The V takes ♭9 from the harmonic minor of the destination.',
    ],
    drill: 'ii–V–I in all twelve keys, rootless, two bars each. Then minor iiø–V–i in all twelve.',
  },
  {
    id: 'tritone-sub',
    n: 4,
    title: 'Tritone substitution and the backdoor',
    goal: 'A dominant can be replaced by the dominant a tritone away. Same tritone, new bass. This is how jazz walks chromatically without changing the sentence.',
    keys: [
      {
        notes: ['B', 'F'],
        label: 'Shared tritone of G7 and D♭7',
        caption: 'G7 is B–F. D♭7 is F–C♭(=B). Same teeth, other root.',
      },
      {
        notes: ['D♭', 'F', 'A♭', 'B'],
        label: 'D♭7 — the sub for G7',
        caption: 'Resolves to C. Bass line D–D♭–C is the cliché because it works.',
      },
    ],
    how: [
      'ii – V – I can become ii – ♭II7 – I (D-7 – D♭7 – Cmaj7).',
      'Backdoor: iv – ♭VII7 – I (F-7 – B♭7 – Cmaj7). Not a tritone sub. It is mixolydian ♭6 / borrowed iv. Students mash these together. Keep them named.',
      'Do not tritone-sub every V. That is a student tic. Sub when the bass or the melody wants the chromatic.',
    ],
    drill: 'Write eight bars of ii–V–I in F, then rewrite bars 2, 4, 6 with tritone subs. Play both. Choose.',
  },
  {
    id: 'modal-interchange',
    n: 5,
    title: 'Modal interchange (borrowed chords)',
    goal: 'Major-key music may steal from the parallel minor. ♭VI, ♭VII, iv, ♭III, iiø. This is Evans, Jobim, and every film-score pianist. It is not “jazzing it up.” It is a borrowed door.',
    keys: [
      {
        notes: ['A♭', 'C', 'E♭', 'G'],
        label: 'A♭maj7 as ♭VI in C',
        caption: 'From C minor. The ear smells minor while the tune is still in C major.',
      },
      {
        notes: ['F', 'A♭', 'C', 'E♭'],
        label: 'Fm7 as iv in C',
        caption: 'The backdoor’s left foot. Also the Jobim porch.',
      },
    ],
    how: [
      'Name the parallel: C major borrows from C minor, not from “somewhere flat.”',
      '♭IIImaj7, ♭VImaj7, ♭VIImaj7 are the three major-seventh borrows. iv and iiø are the minor-seventh borrows.',
      'A borrowed chord still wants a melody that belongs. Do not park a C-major nursery tune on ♭VI and call it Bill Evans.',
    ],
    drill: 'Take a four-bar I–vi–ii–V in C. Replace vi with ♭VI, then replace V with ♭VII7 (backdoor). Record both.',
  },
  {
    id: 'secondary',
    n: 6,
    title: 'Secondary dominants, diminished, and chromatic approach',
    goal: 'Any chord can be announced by its own V7. Diminished sevenths are often dominant function in disguise (vii°7 of something).',
    keys: [
      {
        notes: ['E', 'G♯', 'B', 'D'],
        label: 'E7 as V7/vi in C (points at A-)',
        caption: 'Secondary dominant. The scale of the moment is A harmonic minor, not C major.',
      },
      {
        notes: ['G♯', 'B', 'D', 'F'],
        label: 'G♯°7 — same function as E7♭9 without the E',
        caption: 'Four tritones in a box. It can resolve four ways. Choose one on purpose.',
      },
    ],
    how: [
      'V7/ii, V7/iii, V7/iv, V7/v, V7/vi are the working set. V7/vii is rare and usually a mistake.',
      'Approach a chord from a dominant or diminished a half step above or below. Bebop does this in the left hand while the right hand talks.',
      'A diminished chord that lasts more than two beats is usually a mood, not a passing tone. Monk will freeze it. Powell will not.',
    ],
    drill: 'I – V7/ii – ii – V7 – I in all keys. Then replace V7/ii with the related °7.',
  },
  {
    id: 'voicings',
    n: 7,
    title: 'Voicing families',
    goal: 'Four families, then you can fake the rest: tertial (thirds), rootless A/B, quartal (fourths), cluster. Berklee arranging lives here. So does every artist chapter that follows.',
    keys: [
      {
        notes: ['F', 'A', 'B', 'E'],
        label: 'Rootless G7 (A form) — 7–9–3–13 spelled F–A–B–E',
        caption: 'Left hand. Root is the bass player’s. If you are alone, tap the root with the fifth finger on beat one, then leave it.',
      },
      {
        notes: ['D', 'G', 'C', 'F'],
        label: 'Quartal stack — D–G–C–F',
        caption: 'Tyner’s house. Not a triad. A column. It can mean several chords. Context is the name.',
      },
      {
        notes: ['D', 'E♭', 'F', 'F♯', 'G'],
        label: 'Cluster — seconds packed',
        caption: 'Monk and Ellington both use this, for opposite reasons. Monk: the wrong note is the right speech. Ellington: the orchestra is already a cluster.',
      },
      {
        notes: ['E', 'A', 'D', 'G', 'B'],
        label: 'So What object — E–A–D–G–B (fourths, then a third)',
        caption: 'One object. Slide it. Do not rebuild it from a triad.',
      },
    ],
    how: [
      'A form: 3–5–7–9 or 7–9–3–13 depending on inversion. B form is the other inversion. Learn both on every quality.',
      'Upper-structure triad: a triad on top of a tritone. G7 with A major on top is 9–♯11–13. Hancock.',
      'Seconds, thirds, fourths as arranging intervals (Berklee AR-201 idea). Do not voice five horns in stacked thirds after this chapter.',
    ],
    drill: 'Take D-7 G7 Cmaj7. Voice it tertial, then rootless, then quartal, then with one cluster on the G7. Same melody pitch: E.',
  },
  {
    id: 'forms',
    n: 8,
    title: 'Forms you must be able to write on',
    goal: 'Blues, rhythm changes, 32-bar AABA, modal vamp. Artist languages sit on these floors. If the floor is weak, the style is a costume.',
    keys: [
      {
        notes: ['C', 'E', 'G', 'B♭'],
        label: 'Blues tonic as C7 — I is already dominant',
        caption: 'Jazz blues is not folk I–IV–V only. I7, IV7, I7, then a ii–V home. Bird will put a ii–V in every other bar.',
      },
    ],
    how: [
      '12-bar jazz blues (in C): C7 | F7 | C7 | C7 | F7 | F7 | C7 | A7 | D-7 | G7 | C7 A7 | D-7 G7. That is the floor. Parker rearranges the furniture.',
      'Rhythm changes (A): I vi | ii V | I vi | ii V | I I7 | IV #iv° | I V | I. The B is a chain of dominants: III7 | VI7 | II7 | V7. Gershwin’s tune is copyrighted. The form is the gym.',
      'Modal: one or two chords for 8–16 bars. Harmony is voicing and melody, not cadence. Miles’s classroom starts here.',
      'AABA 32: eight-bar A, A again, eight-bar bridge that leaves the key, A. Ellington and Shorter both use it. They do not use it the same way.',
    ],
    drill: 'Write a blues in F with no melody, chords only. Then a rhythm-changes A in B♭. Then eight bars of D-7 vamp with two voicing families.',
  },
]
