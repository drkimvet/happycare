export type LevelGuide = {
  level: string
  band: string
  scales: string
  judge: string
  studioScales: string
  minutes: string
  buy: { title: string; why: string; search: string }[]
  technique: string[]
  parent: string
}

export const NYSSMA_DISCLAIMER =
  'Confirm every solo and every scale list in the current NYSSMA Manual (Edition 2026, in force for the 2027 festival season). This page is a studio handout, not the Manual. NYSSMA owns the official lists. Photocopies are not allowed at the festival. Bring originals.'

export const NYSSMA_VIOLIN: LevelGuide[] = [
  {
    level: '1',
    band: 'Levels I–II share the same scale rule',
    scales: '3 major scales, one octave, up and down, memorized.',
    judge: 'The judge hears all 3.',
    studioScales: 'Studio three: G, D, A major, one octave. Fixed-do: Sol, Re, La.',
    minutes: '30–45 minutes a day, six days. One of those days is only open strings, ringing tones, and a piece at half tempo.',
    buy: [
      { title: 'Suzuki Violin School, Vol. 1 (violin part + piano; Book & Audio)', why: 'Tone, bow, and the first public pieces. Prefer a current Alfred/Summy-Birchard printing with audio.', search: 'Suzuki Violin School Volume 1 violin part audio Alfred' },
      { title: 'Etling, Solo Time for Strings, Book 1 (violin)', why: 'Many Level I festival solos live here. Buy only the piece named in the current Manual.', search: 'Etling Solo Time for Strings Book 1 violin' },
      { title: 'Hrimaly, Scale Studies for Violin', why: 'The studio scale book from the first octave onward. Teacher marks the three scales; the child does not wander the book.', search: 'Hrimaly Scale Studies violin' },
    ],
    technique: [
      'Open-string détaché with a still sounding point.',
      'Left-hand frame: 1–2 whole step vs 2–3 half step on A and D.',
      'No vibrato required. Ringing tones (sympathetic A and D) are the intonation teacher.',
    ],
    parent: 'The child should be able to play G, D, and A without looking at a book, then the solo, then a short sight-reading. If practice is only the solo, the scales will fail on the day.',
  },
  {
    level: '2',
    band: 'Levels I–II share the same scale rule',
    scales: '3 major scales, one octave, up and down, memorized.',
    judge: 'The judge hears all 3.',
    studioScales: 'Keep G, D, A. Add C and F in the lesson as extra literacy, even if the festival only asks three.',
    minutes: '40–55 minutes. Split: 10 tone/open strings, 10 scales, 15 etude or piece work, 10 the solo.',
    buy: [
      { title: 'Suzuki Violin School, Vol. 2', why: 'String crossings and the first real bow variety.', search: 'Suzuki Violin School Volume 2 violin' },
      { title: 'Wohlfahrt, 60 Studies, Op. 45, Book 1', why: 'First etude book. One study a week, not a race.', search: 'Wohlfahrt 60 Studies Op. 45 Book 1 violin' },
      { title: 'Hrimaly, Scale Studies', why: 'Still the scale book. Two-octave G and D may start in the lesson; they are not the festival requirement yet.', search: 'Hrimaly Scale Studies violin' },
    ],
    technique: [
      'Détaché that does not click at the change.',
      'Simple martelé on open strings.',
      'Third position as a visit, not a home.',
    ],
    parent: 'Buy the Manual-listed solo as an original. If the school folder is a photocopy, it cannot go on the stand at NYSSMA.',
  },
  {
    level: '3',
    band: 'Levels III–IV share the same scale rule for violin',
    scales: '7 major scales memorized. Two of the seven are two octaves; the other five are one octave. Up and down.',
    judge: 'The judge chooses 3 of the 7, and one of those three is a two-octave scale.',
    studioScales: 'Studio seven: C, G, D, A, E, F, B♭. Two-octave pair in this studio: G and D (unless the solo is in another key — then that key plus G).',
    minutes: '50–70 minutes. Scales are not a warmup you rush. They are 12–15 minutes of the session.',
    buy: [
      { title: 'Suzuki Vol. 3 or a Manual-listed Level III solo (original)', why: 'The solo is chosen from the current Manual, not from habit.', search: 'Suzuki Violin School Volume 3' },
      { title: 'Kayser, 36 Studies, Op. 20', why: 'The middle-school etude spine. One study, many bowings.', search: 'Kayser 36 Elementary and Progressive Studies Op. 20 violin' },
      { title: 'Schradieck, School of Violin Technics, Book 1', why: 'Five minutes a day, fingers only. Do not “play through” the book.', search: 'Schradieck School of Violin Technics Book 1' },
      { title: 'Hrimaly, Scale Studies', why: 'Two-octave G and D live here. Mark them.', search: 'Hrimaly Scale Studies violin' },
    ],
    technique: [
      'Martelé that is truly on-string.',
      'Collé at the frog, eight notes, no arm painting.',
      'Shifting to third: prepare, release, arrive. No slide unless the music asks.',
    ],
    parent: 'The two-octave scales are the ones families forget. Ask the child, on Thursday, to play two-octave G and D from memory. If they cannot, the week was spent only on the tune.',
  },
  {
    level: '4',
    band: 'Levels III–IV share the same scale rule for violin',
    scales: 'Same rule as Level III: 7 majors; 2 of them two octaves.',
    judge: 'Judge chooses 3 of 7; one is two octaves.',
    studioScales: 'Same seven. Two-octave pair expands: add A or C as the second two-octave if G and D are already solid.',
    minutes: '60–80 minutes. Include 10 minutes of sight-reading (any hymn, any etude line).',
    buy: [
      { title: 'Dont, 24 Exercises, Op. 37 (preparatory to Kreutzer)', why: 'The door to Kreutzer. Not optional if the child is bound for Level V.', search: 'Dont 24 Exercises Op. 37 violin' },
      { title: 'Ševčík, Op. 8 (shifting)', why: 'Shifting as a system, not as an emergency.', search: 'Sevcik Op. 8 shifting violin' },
      { title: 'Ševčík, Op. 1, Part 1', why: 'Finger endurance. Small doses.', search: 'Sevcik Op.1 School of Violin Technics Part 1' },
      { title: 'Kayser Op. 20, finishing the book', why: 'Finish Kayser before Kreutzer. Skipping it is how Kreutzer becomes noise.', search: 'Kayser Op. 20 violin' },
    ],
    technique: [
      'Spiccato at the balance point, moderate tempo.',
      'Beginning vibrato: arm impulse, then wrist, never a squeezed hand.',
      'Double-stop thirds as slow chorales, not as a trick.',
    ],
    parent: 'Level IV is where “talented but unsystematic” students stall. The etude book is not extra. It is the course.',
  },
  {
    level: '5',
    band: 'Levels V–VI share the same scale rule for violin',
    scales: '15 major scales, all two octaves, up and down, memorized.',
    judge: 'The judge chooses 3 of the 15.',
    studioScales: 'All majors, two octaves. Add the relative harmonic minor of the solo key in the lesson (not always asked at this level — still train it).',
    minutes: '75–100 minutes. Flesch or Barber takes 20 minutes. The solo takes 25. Etude 20. The rest is tone and review.',
    buy: [
      { title: 'Carl Flesch, Scale System (violin)', why: 'One key a week: scale, arpeggio, thirds, sixths, octaves, fingered octaves, tenths, harmonics. This is the conservatory week.', search: 'Carl Flesch Scale System violin' },
      { title: 'Kreutzer, 42 Studies', why: 'The lab, not a piece. Each study has a job (see Path chapters 31–32). Buy a clean International or Peters; do not photocopy.', search: 'Kreutzer 42 Studies violin' },
      { title: 'Barbara Barber, Scales for Advanced Violinists', why: 'If Flesch is too dense at first, Barber is the same idea in a clearer page. Then return to Flesch.', search: 'Barbara Barber Scales for Advanced Violinists' },
      { title: 'Mazas, Etudes Spéciales, Op. 36, Book 1', why: 'Cantabile etudes between Kayser and Kreutzer.', search: 'Mazas Etudes Speciales Op. 36 violin' },
    ],
    technique: [
      'Flesch key of the week, slow, with drone.',
      'Kreutzer as bowing laboratory (No. 2 family: many bowings on one study).',
      'Vibrato that can be narrow or wide on command.',
    ],
    parent: 'Fifteen two-octave majors cannot be crammed in March. Start them in September. A chart on the fridge with 15 keys is allowed and encouraged.',
  },
  {
    level: '6',
    band: 'Levels V–VI share the same scale rule for violin',
    scales: '15 major scales, all two octaves, memorized.',
    judge: 'The judge chooses 3 of the 15.',
    studioScales: 'Same 15, plus three-octave G, A, B♭, C, D in the studio (Flesch). Three-octave is not the festival rule; it is the next school.',
    minutes: '90–120 minutes, or two sessions (morning scales/etude, evening solo).',
    buy: [
      { title: 'Kreutzer, finishing; then Dont Op. 35', why: 'Dont 35 is caprice-territory. After Kreutzer, not instead of it.', search: 'Dont 24 Etudes and Caprices Op. 35 violin' },
      { title: 'Rode, 24 Caprices', why: 'When Kreutzer is a language, Rode is literature.', search: 'Rode 24 Caprices violin' },
      { title: 'Flesch Scale System, kept', why: 'Never “graduate” from scales. The page changes. The hour does not.', search: 'Carl Flesch Scale System violin' },
      { title: 'Bach, Sonatas and Partitas (urtext, e.g. Bärenreiter)', why: 'Polyphony as technique. Buy urtext. Do not download a random PDF.', search: 'Bach Sonatas and Partitas violin Barenreiter' },
    ],
    technique: [
      'Sautillé and ricochet as controlled skills, not accidents.',
      'Chords voiced: bottom, then top, with a still scroll.',
      'A DeLay week: record one phrase. Ask what the concept was. Play it again.',
    ],
    parent: 'Level VI is a public exam, not a recital with a score. Memory of the solo is often expected at this level — check the current rules for the specific solo. Scales will still be asked.',
  },
]

export const PIANO_NYSSMA = [
  {
    level: 'I–II',
    scales: '3 prepared major scales, hands together (confirm octaves and tempo in the current Manual). Judge hears all 3.',
  },
  {
    level: 'III–IV',
    scales: '7 prepared majors, typically 3 octaves, hands together; often quarter = 72 in triplet eighths. Judge chooses 3 of 7.',
  },
  {
    level: 'V–VI',
    scales: '15 prepared majors, typically 4 octaves, sixteenth notes, quarter about 92–112. Judge chooses 3 of 15.',
  },
]
