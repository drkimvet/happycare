export type Artist = {
  id: string
  name: string
  role: string
  lineage: string
  thesis: string
  devices: { name: string; what: string }[]
  listen: { title: string; why: string }[]
  skeleton: { label: string; bars: string[][] }
  angular: { claim: string; intervals: string; cell: string; write: string }
  etude: { title: string; feel: string; bars: string[][] }
  keys: { notes: string[]; label: string; caption: string }
  compose: string
  arrange: string
}

export const ARTISTS: Artist[] = [
  {
    id: 'powell',
    name: 'Bud Powell / Charlie Parker',
    role: 'Pantheon — the language everyone else is speaking or refusing',
    lineage: 'Parker’s line on the horn becomes Powell’s line in the right hand. This is Harmony 2 made flesh: ii–V–I at speech tempo, enclosures, altered V, bebop head as compressed grammar.',
    thesis: 'If you cannot play a clear ii–V–I with enclosure, you do not get to be “modal” yet. Modal without bebop is wallpaper.',
    devices: [
      { name: 'Enclosure', what: 'Approach a chord tone from a half step above and a scale step below (or the reverse). The target is late and therefore alive.' },
      { name: 'Bebop dominant scale', what: 'Mixolydian plus a chromatic passing tone between ♭7 and 1, so the chord tones fall on the beat.' },
      { name: 'Two-hand punch', what: 'Powell’s left hand is spare: shells (1+7 or 1+3), then stabs. The right hand is the horn.' },
      { name: 'Turnaround density', what: 'iii–VI–ii–V or I–VI–ii–V packed into two bars. Bird will ii–V a blues until the blues is a city.' },
    ],
    listen: [
      { title: 'Charlie Parker — “Confirmation,” “Anthropology,” “Donna Lee”', why: 'Heads are etudes. Buy a licensed Real Book / omnibook. Do not download a scan. Transcribe four bars instead of collecting PDFs.' },
      { title: 'Bud Powell — “Un Poco Loco,” “Dance of the Infidels,” “Celia”', why: 'Right-hand horn, left-hand punctuation. The harmony is bebop, not cocktail.' },
    ],
    skeleton: {
      label: 'Bebop blues floor in F (pedagogical skeleton, not a Parker head)',
      bars: [
        ['F7', 'B♭7', 'F7', 'C-7 F7'],
        ['B♭7', 'B♭7', 'F7', 'A-7 D7'],
        ['G-7', 'C7', 'F7 D7', 'G-7 C7'],
      ],
    },
    angular: {
      claim: 'Parker’s angular is speed plus chromatic neighbor, not wide leaps for their own sake. The line looks jagged on the page because chromatic approach tones sit off the chord; the ear hears a straight sentence.',
      intervals: 'Mostly 2nds and 3rds with a sudden 4th or b5 as a hinge into the next chord tone.',
      cell: 'Original cell (not Bird): over G7 to C, try B–A♭–A–G–F–E — enclosure of G, then scale into 3 of C.',
      write: 'Write an eight-note cell that hits 3 of V on the “and” of 2, then 3 of I on beat 1 of the next bar.',
    },
    etude: {
      title: 'Studio etude — “Porch Speech” (F blues, Powell left-hand shells)',
      feel: 'Medium-up swing. Head in the right hand only. Left hand: 1+7 on beats 1 and 3, or rest.',
      bars: [
        ['F7', 'B♭7', 'F7', 'C-7 F7'],
        ['B♭7', 'B-7 E7', 'F7', 'A-7 D7'],
        ['G-7', 'C7♭9', 'F7 D7', 'G-7 C7'],
      ],
    },
    keys: {
      notes: ['A', 'E♭', 'F', 'B♭'],
      label: 'F7 altered color — A–E♭ is the tritone; add G♭/G♯ later',
      caption: '3 and ♭7 of F7. If these two notes are wrong, the alteration is jewelry on a lie.',
    },
    compose: 'Write a 12-bar blues head in F. Chord tones on the beat. One enclosure per four bars. No lyrics. Title it. If it needs a ♭9 to sound “jazz,” you cheated — put the ♭9 only on V.',
    arrange: 'Take “Porch Speech.” Reharmonize bars 9–10 as a tritone-sub ii–V (D♭-7 G♭7) into F. Keep the same melody pitches. If the melody fights, the sub is the wrong door.',
  },
  {
    id: 'monk',
    name: 'Thelonious Monk',
    role: 'Pantheon — angular speech as harmony',
    lineage: 'Monk is not broken bebop. He is a composer who lets the tritone, the cluster, and the whole-tone scale stay in the room after other people would resolve them. This is the chapter students fake with “wrong notes.” Wrong notes without a concept are just late homework.',
    thesis: 'Monk’s dissonance is timed. The crash is on a downbeat he chose. The silence after is part of the voicing.',
    devices: [
      { name: 'Whole-tone run into a crash', what: 'Whole-tone scale as approach, landing on a cluster or a major-second grind. The landing is the word.' },
      { name: 'Minor second in the voicing', what: 'A chord with a built-in rub (often 1 against ♭9, or major 7 against tonic in the wrong octave). Do not pedal it into soup.' },
      { name: 'Tritone that does not resolve', what: 'Leave V hanging. Or resolve it a beat late. Late is a rhythm, not a mistake.' },
      { name: 'Angular melody', what: 'Leaps of 6ths and 9ths, then a chromatic crawl. The contour is a broken staircase, not a scale.' },
    ],
    listen: [
      { title: '“Evidence,” “Straight, No Chaser,” “Well, You Needn’t,” “Rhythm-a-Ning”', why: 'Rhythm-changes and blues as Monk furniture. Buy the recordings. Licensed charts if you need a map. Transcribe the left-hand stabs.' },
      { title: '“Misterioso,” “Epistrophy”', why: 'Melody as interval study. Misterioso is sixths walking. That is a composition lesson, not a trick.' },
    ],
    skeleton: {
      label: 'Monk-type blues in B♭ — keep I7 abrasive, delay the V',
      bars: [
        ['B♭7', 'E♭7', 'B♭7', 'B♭7'],
        ['E♭7', 'E♭7', 'B♭7', 'D♭7'],
        ['C-7', 'C-7', 'B♭7 G7', 'C-7 F7'],
      ],
    },
    angular: {
      claim: 'Monk’s angular melody is large interval, then grind. A 6th or a minor 9th, then a half step that refuses to be a neighbor tone — it is the next chord.',
      intervals: '6ths (Misterioso family), minor 9ths, tritones in the tune itself — not only in the changes.',
      cell: 'Original cell over B♭7: D–A♭–A–G♭–F. Leap, then chromatic smear into 5. Do not swing it pretty.',
      write: 'Write four bars whose highest pitch is a minor 9th above the lowest pitch in the same phrase. Land the high note on beat 1.',
    },
    etude: {
      title: 'Studio etude — “Late Crash” (B♭ blues)',
      feel: 'Medium, not cute. Pedal off. Crash on beat 1 of bar 9, then rest.',
      bars: [
        ['B♭7', 'E♭7', 'B♭7', 'F-7 B♭7'],
        ['E♭7', 'E7', 'B♭7', 'D♭7'],
        ['C-7', 'F7♯9', 'B♭7 G7♭9', 'C-7 F7'],
      ],
    },
    keys: {
      notes: ['B♭', 'B', 'D', 'A♭'],
      label: 'B♭7 with a Monk rub — B natural against B♭',
      caption: 'The major 7 against a dominant chord is illegal in Harmony 2 and legal in Monk if it is a stab, not a pad.',
    },
    compose: 'Write an 8-bar A that could be a Monk head: 2-bar cell, repeat up a second or a fourth, then a crash. No more than nine notes in the first four bars.',
    arrange: 'Arrange “Late Crash” for piano trio: leave two bars of drums alone. If you fill every hole, it is Powell in a funny hat.',
  },
  {
    id: 'ellington',
    name: 'Duke Ellington / Billy Strayhorn',
    role: 'Pantheon — color as form; the orchestra inside two hands',
    lineage: 'Berklee still runs Ellington and Mingus as required listening for jazz composition. Ellington is not “old harmony.” He is the proof that a voicing is a character. Strayhorn is the inside architect (the one who actually wrote some of the sentences people call Duke).',
    thesis: 'A chord is an instrumentation. If you cannot hear which instrument has the 9th, you are stacking, not arranging.',
    devices: [
      { name: 'Chromatic inner voice', what: 'One voice walks by half steps while the bass holds. The chord names change; the story is the walking voice.' },
      { name: '♭VI and ♭II color in major', what: 'Borrowed doors as velvet, not as “minor.”' },
      { name: 'Cluster as section', what: 'Sax section in seconds. On piano: packed right hand, clear bass. Not a fist.' },
      { name: 'Plagal and amen as jazz', what: 'IV–I with tensions. Church in a tuxedo.' },
    ],
    listen: [
      { title: '“Mood Indigo,” “Ko-Ko,” “Concerto for Cootie”', why: 'Color and register. Transcribe one inner line, not the tune everyone can hum.' },
      { title: 'Strayhorn — “Take the A Train,” “Lush Life,” “Chelsea Bridge”', why: 'A Train’s II7 (#11) in the A section is a composition lesson. Lush Life is harmony as autobiography — study the recording; buy a licensed score if you need one.' },
    ],
    skeleton: {
      label: 'Strayhorn-type A (pedagogical) — I then II7♯11, not ii–V yet',
      bars: [
        ['C6', 'C6', 'D7♯11', 'D7♯11'],
        ['D-7', 'G7', 'C6 A7', 'D-7 G7'],
      ],
    },
    angular: {
      claim: 'Ellington’s melody is often stepwise and sung. The angular lives in the inner parts: a clarinet that refuses the chord tone the brass took.',
      intervals: 'Tune: 2nds and 3rds. Inner voices: chromatic 2nds that create 9ths and ♯11s against the bass.',
      cell: 'Hold C in the melody. Walk the inner voice B–B♭–A–A♭ under it while the bass sits on C, then F.',
      write: 'Eight bars, melody on three pitches only. All the interest in one inner voice. If the melody gets bored, you failed the assignment, not the inner voice.',
    },
    etude: {
      title: 'Studio etude — “Indigo Bench”',
      feel: 'Slow. Pedal as harmony change, not as bar line (Wolpe/Friedman law, still true here).',
      bars: [
        ['Cmaj9', 'A♭maj7', 'Cmaj9', 'G-7 C7'],
        ['Fmaj7', 'F-7', 'Cmaj7 A7♭13', 'D-7 G7♭9'],
      ],
    },
    keys: {
      notes: ['C', 'E', 'G', 'B', 'D'],
      label: 'Cmaj9 — 9 is a person, not a glitter',
      caption: 'Put D in a register a clarinet could hold. If it is a muddy middle D, it is not Ellington.',
    },
    compose: 'Write 16 bars AABA-half: 8 + 8. The second 8 must re-voice the first 8 with one new inner chromatic. Same bass notes.',
    arrange: 'Orchestrate “Indigo Bench” for piano as if four horns: assign 9, 5, 3, 7 to four “players.” One player drops out for two bars.',
  },
  {
    id: 'miles',
    name: 'Miles Davis',
    role: 'Pantheon — space, modes, and the classroom of gods',
    lineage: 'The famous students are the second half of this book: Hancock, Shorter, Corea (and, in the Coltrane orbit, Tyner). Miles’s own harmonic move is subtraction. Kind of Blue is Harmony 4’s modal week taught as courage: stay, do not cadence.',
    thesis: 'A mode is a neighborhood. If you keep leaving it with ii–V, you never lived there. The students who became gods learned when to leave.',
    devices: [
      { name: 'Modal vamp', what: 'Dorian or Mixolydian for 8–16 bars. Voicing and rhythm do the work cadence used to do.' },
      { name: 'Space', what: 'The rest is a harmonic event. Filling it is a student fear.' },
      { name: 'Pedal', what: 'Bass holds; upper structure moves. The name of the chord may change; the floor does not.' },
      { name: 'The classroom', what: 'Hire people who hear more changes than you play, then play fewer. That is a leadership harmonic device.' },
    ],
    listen: [
      { title: 'Kind of Blue — “So What,” “Freddie Freeloader,” “All Blues”', why: 'Modal and blues as the same courage. Transcribe the piano voicings (Evans on most of the date). The heads are copyrighted; the practice is the vamp.' },
      { title: 'Miles Smiles, Nefertiti, In a Silent Way', why: 'The student band (Hancock, Shorter, Carter, Williams, then electric). Harmony becomes composition of texture.' },
    ],
    skeleton: {
      label: 'Modal A (Dorian) then up a half step — the So What floor, as a form, not as the tune',
      bars: [
        ['D-7', 'D-7', 'D-7', 'D-7'],
        ['D-7', 'D-7', 'D-7', 'D-7'],
        ['E♭-7', 'E♭-7', 'E♭-7', 'E♭-7'],
        ['D-7', 'D-7', 'D-7', 'D-7'],
      ],
    },
    angular: {
      claim: 'Miles’s trumpet angular is interval plus air: a 5th, then a long rest. Not Monk’s grind. The angle is the skip, then the refusal to explain it.',
      intervals: '4ths and 5ths, pentatonic gaps, one chromatic sting.',
      cell: 'Over D dorian: A–D–E–rest–C. Five notes including the rest. The rest is required.',
      write: 'Eight bars, maximum eleven notes. If you write twelve, delete one.',
    },
    etude: {
      title: 'Studio etude — “Fewer” (D dorian / E♭ dorian)',
      feel: 'Walking or broken two. Do not play a ii–V anywhere. If your hands add one, slap them.',
      bars: [
        ['D-11', 'D-11', 'D-11', 'D-11'],
        ['D-11', 'D-11', 'D-11', 'D-11'],
        ['E♭-11', 'E♭-11', 'E♭-11', 'E♭-11'],
        ['D-11', 'D-11', 'D-11', 'D-11'],
      ],
    },
    keys: {
      notes: ['E', 'A', 'D', 'G', 'B'],
      label: 'So What object — fourths then a third (E–A–D–G–B)',
      caption: 'Slide the whole shape up a half step for the bridge neighborhood. It is one object, not five notes you rebuild.',
    },
    compose: 'Write 16 bars on one chord. The composition is voicing, register, and rest. Title it after a time of day, not a feeling.',
    arrange: 'Arrange “Fewer” for piano, bass, drums. Piano plays the fourth-object only on beat 1 of odd bars. Drums own the even bars. If it feels empty, you are close.',
  },
  {
    id: 'evans',
    name: 'Bill Evans',
    role: 'Pantheon — inner voices; the trio as three composers',
    lineage: 'Impressionist harmony (Debussy, Ravel) plus bebop literacy. Rootless voicings, 3–7 grammar, melody in an inner voice. The students of this language include Jarrett and, later, Mehldau. Friedman’s “pinky angle changes the sound” is the classical cousin of Evans’s inner voice.',
    thesis: 'The interesting note is rarely the top note. If the soprano is pretty and the inside is dead, it is a greeting card.',
    devices: [
      { name: 'Rootless A/B voicings', what: '3–5–7–9 or 7–9–3–13 in the left hand. Bass plays roots. Alone, flash the root, then leave.' },
      { name: 'Inner chromatic', what: 'One pitch in the voicing walks while the others stay. The chord name updates as a consequence.' },
      { name: 'Drop-2 as singing', what: 'Drop the second voice from the top down an octave. Instant quartet.' },
      { name: 'Reharmonization as counterpoint', what: 'New changes under an old tune because an inner line wanted them — not because you know more chords than last week.' },
    ],
    listen: [
      { title: '“Waltz for Debby,” “Turn Out the Stars,” “Peace Piece”', why: 'Originals. Buy licensed charts. Peace Piece is modal/ostinato — study the left-hand patience.' },
      { title: 'Portrait in Jazz / Sunday at the Village Vanguard', why: 'Trio conversation. Transcribe Scott LaFaro for one chorus to learn what Evans leaves empty.' },
    ],
    skeleton: {
      label: 'Major-key Evans door — I, borrowed iv, ii–V with rootless names',
      bars: [
        ['Cmaj9', 'F-9', 'D-9', 'G13'],
        ['Cmaj9', 'A♭maj9', 'D-11', 'G7♭9'],
      ],
    },
    angular: {
      claim: 'Evans is not angular like Monk. His “angle” is a delayed inner pitch: the line you thought was accompaniment is the melody, a third below the tune.',
      intervals: 'Mostly 2nds in the inner voice. The top may leap a 4th; the inside crawls.',
      cell: 'Top: E (held). Inner: B–B♭–A against Cmaj7 to F-7. The angle is the B♭, not the E.',
      write: 'Write four bars where the real melody is the second-highest pitch. Mark it with an accent. The top note must be less interesting.',
    },
    etude: {
      title: 'Studio etude — “Second Voice”',
      feel: 'Ballad. Pedal with the inner walk, not the bar line.',
      bars: [
        ['Cmaj9', 'A-9', 'D-11', 'G13'],
        ['C6/9', 'F-9', 'A♭maj9', 'G7♭9'],
        ['E-7', 'A7♭13', 'D-9', 'G13'],
        ['Cmaj9', 'F-9 B♭13', 'Cmaj9', 'G13'],
      ],
    },
    keys: {
      notes: ['E', 'A', 'B', 'D'],
      label: 'Cmaj9 rootless — E–A–B–D (3–6–7–9)',
      caption: 'No C in this hand. If you add C, you have doubled the bass and killed the 9’s air.',
    },
    compose: 'Write 16 bars in C. At least three borrowed chords. The soprano uses only five pitches. The inner voice uses eight.',
    arrange: 'Drop-2 the last eight bars of “Second Voice” as if for two horns and piano. Piano takes the dropped voice.',
  },
  {
    id: 'coltrane',
    name: 'John Coltrane',
    role: 'Pantheon — cycles, sheets, the matrix',
    lineage: 'Parker literacy, then the Giant Steps cycle (major thirds), then modal sheets with Tyner. Harmony 4’s “Coltrane changes” week is this chapter. The cycle is a device. The recordings are copyrighted. We practice the device on original etudes.',
    thesis: 'A cycle is a machine. You must be able to hear the next key before you leave this one, or you are typing.',
    devices: [
      { name: 'Coltrane matrix / major-third cycle', what: 'Tonic movement in major thirds: B – G – E♭ – (B). Each key is announced by its V (or ii–V). “Giant Steps” is the famous instance. The cycle is the homework.' },
      { name: 'Sheets of sound', what: 'Arpeggios as texture, not as arpeggios. The chord is a blur you still have to name.' },
      { name: 'Pentatonic over modal', what: 'Later Coltrane: fewer changes, more density inside one scale.' },
      { name: 'ii–V in every key, fast', what: 'Before the cycle, he is still Bird. Do not skip to Giant Steps because it is famous.' },
    ],
    listen: [
      { title: 'Giant Steps, Countdown', why: 'The cycle at tempo. Transcribe two bars, not the legend. Licensed transcription books exist — buy them.' },
      { title: 'A Love Supreme, “Impressions,” “Naima”', why: 'After the cycle: pedal, mode, prayer. Naima’s changes are a voicing study. Get a licensed chart.' },
    ],
    skeleton: {
      label: 'Major-third cycle in B (pedagogical Coltrane changes)',
      bars: [
        ['Bmaj7', 'D7', 'Gmaj7', 'B♭7'],
        ['E♭maj7', 'F♯7', 'Bmaj7', 'F7'],
        ['B♭maj7', 'D♭7', 'G♭maj7', 'A7'],
        ['Dmaj7', 'F7', 'B♭maj7', 'C♯7 Bmaj7'],
      ],
    },
    angular: {
      claim: 'Early Coltrane angular is 7th-chord arpeggio that overshoots into the next key. The leap is a 7th or a 9th that belongs to the chord you are arriving at, played early.',
      intervals: 'Arpeggiated 3rds stacked until they become 7ths and 9ths; then a scale run to glue.',
      cell: 'Over D7 to Gmaj7: F♯–A–C–E–F♯–G. Chord of D7, land 1 of G. Early.',
      write: 'On the cycle, write one arpeggio per chord, eight notes, last note = 3 of the next chord.',
    },
    etude: {
      title: 'Studio etude — “Three Doors” (cycle practice, original)',
      feel: 'Slow enough to be honest, then up. Quarter = 60, then 88.',
      bars: [
        ['Cmaj7', 'E♭7', 'A♭maj7', 'B7'],
        ['Emaj7', 'G7', 'Cmaj7', 'E♭7'],
        ['A♭maj7', 'B7', 'Emaj7', 'G7'],
        ['Cmaj7', 'A-7 D7', 'Gmaj7', 'Cmaj7'],
      ],
    },
    keys: {
      notes: ['C', 'E', 'G', 'B'],
      label: 'Cmaj7 as a door — know its V (G7) and the V of the next door (E♭7 into A♭)',
      caption: 'The cycle is not “random flats.” It is always V–I into a tonic a major third away.',
    },
    compose: 'Write 16 bars that visit three keys a major third apart. Melody must use the 3 of each new key on beat 1 of arrival.',
    arrange: 'Harmonize “Three Doors” in drop-2 for two horns. No extra tensions until bar 9.',
  },
  {
    id: 'tyner',
    name: 'McCoy Tyner',
    role: 'Famous student — Coltrane’s pianist; fourths as a language',
    lineage: 'Student of the Coltrane band, not a copy of Coltrane’s saxophone. He answers sheets of sound with columns of fourths and pentatonic hammers. If Evans is the inside of the chord, Tyner is the architecture around it.',
    thesis: 'A fourth-stack is a verb. It moves as a block. If you rebuild it note-by-note every beat, it is not Tyner.',
    devices: [
      { name: 'Quartal voicings', what: 'Left hand in fourths, right hand in fourths or pentatonic. The “chord” is often a mode with a pedal.' },
      { name: 'Pentatonic hammer', what: 'Minor pentatonic and suspended sounds over a drone. Not a blues lick glued on.' },
      { name: 'Stacked fourths + a third on top', what: 'Related to the So What object, but driven, not cool.' },
      { name: 'Modal density without ii–V', what: 'He can play a million notes and still not cadence. That is discipline, not chops.' },
    ],
    listen: [
      { title: 'Coltrane — “My Favorite Things,” “Acknowledgement” (Tyner on the dates)', why: 'The piano is a drum-choir. Transcribe two voicings, not the right-hand fountain.' },
      { title: 'Tyner leader — The Real McCoy (“Passion Dance”), Expansions', why: 'Fourths without Coltrane in the room. That is the test of a student who became a god.' },
    ],
    skeleton: {
      label: 'D minor pedal — no ii–V, voicing family changes every two bars',
      bars: [
        ['D-11', 'D-11', 'D-11', 'D-11'],
        ['E♭/D', 'E♭/D', 'D-11', 'D-11'],
      ],
    },
    angular: {
      claim: 'Tyner’s angular is parallel fourths in the right hand: the melody is a shape sliding on the keyboard, not a tune with a climax.',
      intervals: 'Perfect 4ths in parallel. Occasional tritone to bruise the mode.',
      cell: 'Right hand: C–F–B♭ sliding to D–G–C over D pedal.',
      write: 'Eight bars, both hands in fourths, one pedal D. Ban thirds in the left hand.',
    },
    etude: {
      title: 'Studio etude — “Columns”',
      feel: 'Driving 6/8 or fast 4. Left hand is a drum.',
      bars: [
        ['D-11', 'D-11', 'D-11', 'D-11'],
        ['G7sus', 'G7sus', 'D-11', 'D-11'],
        ['E♭maj7♯11/D', 'E♭maj7♯11/D', 'D-11', 'D-11'],
        ['D-11', 'D-11', 'D-11', 'D-11'],
      ],
    },
    keys: {
      notes: ['D', 'G', 'C', 'F'],
      label: 'Quartal column on D',
      caption: 'Move it as one object. If a finger independently “voices” a third, you have slipped into Evans. That is a different chapter.',
    },
    compose: 'Write 16 bars on D pedal. Three voicing objects only. No dominant cadence until the last two beats of bar 16, and only if you must.',
    arrange: 'For piano and two horns: horns play parallel fourths; piano plays the pedal and one crash per eight bars.',
  },
  {
    id: 'hancock',
    name: 'Herbie Hancock',
    role: 'Famous student — Miles’s harmonic mind; then Head Hunters',
    lineage: 'Second great quintet. He took Evans’s literacy and Miles’s space, then added upper-structure triads, slash chords, and later a funk floor. A Berklee student who only learns Maiden Voyage voicings and never learns Head Hunters bass is half-educated.',
    thesis: 'An upper-structure triad is a sentence on top of a sentence. If you cannot name both, you are grabbing a pretty shape.',
    devices: [
      { name: 'Upper-structure triads', what: 'Triad on top of a tritone or a sus. G7 with A major = 9 ♯11 13. G7 with D♭ major = ♭5 ♭7 ♭9. Choose.' },
      { name: 'Slash chords / sus', what: 'D♭/C, F/G, E/C. The bass is a pedal or a new root. The ear hears two keys for a second. That second is the style.' },
      { name: 'Pentatonic modern', what: 'Not blues pentatonic only — major pentatonic starting on 9 or ♯11 of the chord.' },
      { name: 'Funk as harmony', what: 'One or two chords, 16th-note time, voicings as rhythm. Chameleon is a composition of groove, not of changes.' },
    ],
    listen: [
      { title: 'Maiden Voyage, “Dolphin Dance,” Empyrean Isles', why: 'Sus and color. Licensed charts exist. Transcribe the left-hand sus, not the myth.' },
      { title: 'Head Hunters — “Chameleon”; The Prisoner', why: 'Electric floor. Students who skip this because it is “not real jazz” fail the Miles classroom test: the student kept growing.' },
    ],
    skeleton: {
      label: 'Sus color (Maiden Voyage family as a floor, original order)',
      bars: [
        ['C7sus', 'C7sus', 'A♭7sus', 'A♭7sus'],
        ['D♭7sus', 'D♭7sus', 'F♯-11', 'F♯-11'],
      ],
    },
    angular: {
      claim: 'Hancock’s angular is pentatonic in the “wrong” place: a major triad a whole step above the sus, speaking as if it were the key.',
      intervals: '4ths (from Tyner), then a triad that is all 3rds — the clash is the style.',
      cell: 'Over C7sus, right hand plays D major triad in inversions: D–F♯–A against C–G–B♭–D in the left.',
      write: 'Four bars sus, right-hand triad from the 9th. Then four bars of funk on the same two chords, fewer notes.',
    },
    etude: {
      title: 'Studio etude — “Two Sentences”',
      feel: 'Even eighths, then 16ths. Same changes, two feels.',
      bars: [
        ['C7sus', 'C7sus', 'A♭maj7♯11', 'A♭maj7♯11'],
        ['E/C', 'E/C', 'F/G', 'G7sus'],
        ['C7sus', 'A♭7sus', 'D♭maj7♯11', 'G7alt'],
        ['C7sus', 'C7sus', 'C7sus', 'C7sus'],
      ],
    },
    keys: {
      notes: ['D', 'F♯', 'A', 'F', 'B'],
      label: 'G7 with A triad (D–F♯–A) over tritone F–B',
      caption: 'Name it: 9–♯11–13 over 7–3. If you only see “a pretty A chord,” you are not ready for the next chorus.',
    },
    compose: 'Write 16 bars using only sus and one slash chord. Then write a 4-bar funk tag that could fade. Both must be playable with two hands.',
    arrange: 'Take “Two Sentences.” Horn 1 takes the upper triad, horn 2 takes the 3–7 tritone, piano plays the sus. No piano doubling of the triad.',
  },
  {
    id: 'shorter',
    name: 'Wayne Shorter',
    role: 'Famous student — Miles’s cryptic cadence; composer of the band',
    lineage: 'Blakey, then Miles. Harmony that looks like it forgot to resolve and then you realize the resolution was a different question. Berklee composition majors who only write ii–V songs have not done their Shorter week.',
    thesis: 'A cadence can be a shrug. The next chord is related by voice-leading, not by a textbook arrow. You still have to be able to name the arrow you refused.',
    devices: [
      { name: 'Chromatic major-7 movement', what: 'Maj7 chords a half step or a minor third apart, no dominant required. The bass is a composer.' },
      { name: 'Suspended arrival', what: 'Land on sus or on a I that still has the 4 in it. Home with the door open.' },
      { name: 'Melody that ignores the “important” chord tone', what: 'The tune sits on 9 or ♯11 as if it were 1.' },
      { name: 'Form as breath', what: 'Nefertiti: the head repeats; the solos are the arrangement. Composition of patience.' },
    ],
    listen: [
      { title: '“Speak No Evil,” “Witch Hunt,” “Footprints,” “Infant Eyes”', why: 'Buy the records. Licensed Real Book for a map, then distrust it — many Shorter changes are wrong in bootlegs. Transcribe the recording.' },
      { title: 'Miles — Nefertiti, E.S.P., “Orbits”', why: 'The student writing for the classroom. Harmony as bandleading.' },
    ],
    skeleton: {
      label: 'Cryptic major-7 walk (pedagogical, not a Shorter tune)',
      bars: [
        ['Cmaj7♯11', 'D♭maj7♯11', 'E♭maj7♯11', 'Emaj7♯11'],
        ['A-11', 'A♭maj7♯11', 'Gmaj7♯11', 'Gmaj7♯11'],
      ],
    },
    angular: {
      claim: 'Shorter’s angular is a pentatonic or triad that is sideways to the bass: the melody is simple, the relationship is not. A child could sing it; a Harmony 2 student cannot analyze it quickly. That gap is the style.',
      intervals: '4ths and 2nds in the tune; the “angle” is harmonic, not a jagged contour.',
      cell: 'Melody E–F♯–G♯ over Cmaj7♯11, then the same cell over D♭maj7. The cell did not change; the world did.',
      write: 'Write a 5-note cell. Repeat it over three maj7 chords a half step apart. Do not change the cell.',
    },
    etude: {
      title: 'Studio etude — “Other Question”',
      feel: 'Floating 4, then a waltz if you must. No walking bass required.',
      bars: [
        ['Cmaj7♯11', 'Bmaj7♯11', 'B♭maj7♯11', 'A-11'],
        ['A♭maj7♯11', 'G-11', 'F♯maj7♯11', 'F-11'],
        ['Emaj7♯11', 'E♭-11', 'Dmaj7♯11', 'G7sus'],
        ['Cmaj7♯11', 'Cmaj7♯11', 'D♭maj7♯11', 'Cmaj7♯11'],
      ],
    },
    keys: {
      notes: ['C', 'E', 'F♯', 'B'],
      label: 'Cmaj7♯11 — F♯ is the character',
      caption: 'If you hide the ♯11 in a muddy inner voice, this becomes Evans. Put F♯ where a soprano saxophone would argue.',
    },
    compose: 'Write 16 bars with no unaltered dominant seventh. If you need a V, make it sus or ♯11. Title it with a verb.',
    arrange: 'Nefertiti test: write 8 bars of head and indicate that the band repeats it four times while drums develop. Do not write a solo form. The head is the solo.',
  },
  {
    id: 'corea',
    name: 'Chick Corea',
    role: 'Famous student — Miles, then Spain; chromatic clarity',
    lineage: 'Powell literacy, Miles’s electric classroom (In a Silent Way / Bitches Brew orbit), then Return to Forever. He is the student who made the classroom dance in 3/4 and in Spanish cadence. Clarity is the style: even the chromaticism is clean.',
    thesis: 'Chromatic approach chords are still cadences. If it sounds muddy, you voiced it like Evans. Corea would have voiced it like a horn section that slept eight hours.',
    devices: [
      { name: 'Spanish / phrygian cadence', what: 'Andalusian: i – ♭VII – ♭VI – V, or E phrygian color. “Spain” is the famous door. We write original etudes on the cadence, not the tune.' },
      { name: 'Chromatic planing', what: 'A voicing slides by half steps, clean, rhythmic. Not a smear.' },
      { name: 'Unison melody', what: 'Piano doubles a horn line. The harmony is in the left hand and the rhythm section, not in a thick right hand.' },
      { name: 'Latin rhythm as form', what: 'The clave/beat is a harmonic deadline. Changes land where the dance allows.' },
    ],
    listen: [
      { title: '“Spain,” “Windows,” “Crystal Silence,” Light as a Feather', why: 'Spain’s coda/cadence is the homework. Buy licensed charts. Do not play a YouTube fake and call it Corea.' },
      { title: 'Now He Sings, Now He Sobs', why: 'Acoustic trio, Powell’s grandson. The student still has the language from chapter 1.' },
    ],
    skeleton: {
      label: 'Phrygian / Andalusian floor in E (pedagogical)',
      bars: [
        ['E-', 'D', 'C', 'B7'],
        ['E-', 'D', 'C', 'B7'],
      ],
    },
    angular: {
      claim: 'Corea’s angular is rhythmic: a unison line with odd groupings (3+3+2) over a cadence that is old as Andalusia. The notes are often diatonic; the angle is the grouping.',
      intervals: 'Mostly 2nds and 3rds in unison. Occasional 4th to kick the clave.',
      cell: 'E–F♯–G | A–G–F♯ | E–D over E- to D. Groups of three.',
      write: 'Write 8 bars of unison line in 3+3+2 over the Andalusian cadence. Piano left hand plays the cadence as punches, not pads.',
    },
    etude: {
      title: 'Studio etude — “Clear Door”',
      feel: 'Bright 3/4 or samba-adjacent. Pedal almost off.',
      bars: [
        ['E-7', 'D7', 'Cmaj7', 'B7♭9'],
        ['E-7', 'D7', 'Fmaj7', 'E7'],
        ['A-', 'G', 'F', 'E7♭9'],
        ['A-', 'B7♭9', 'E-7', 'B7'],
      ],
    },
    keys: {
      notes: ['B', 'D♯', 'F', 'A'],
      label: 'B7♭9 — the Spanish V',
      caption: 'Keep 3 and ♭7 clear: D♯ and A. C is the ♭9 sting. If the sting is louder than the tritone, it is Halloween, not Spain.',
    },
    compose: 'Write a 16-bar tune over the Andalusian cadence in G. Unison-singable. Then add one chromatic sliding voicing in the last four bars.',
    arrange: 'Two horns in unison on the head of “Clear Door.” Piano does not play the melody. If you are lonely, you are doing it right.',
  },
  {
    id: 'jobim',
    name: 'Antônio Carlos Jobim',
    role: 'Pantheon of Brazilian harmony — Berklee’s other cadence',
    lineage: 'Not a Miles student. Required anyway. Bossa nova is classical voice-leading plus samba time plus borrowed doors. Students who treat it as “jazz with a shaker” fail this chapter. Friedman’s voicing law applies: the inner note is the Portuguese.',
    thesis: 'Jobim’s beauty is voice-leading. If you only know the chord symbols and not which note walked, you know the postcard.',
    devices: [
      { name: 'Major 7 with ♯11', what: 'Imaj7♯11 as a stable color, not a dominant. The Lydian door.' },
      { name: 'Borrowed iv and ♭VI', what: 'The minor plagal in a major key. Corcovado-family feeling without copying Corcovado.' },
      { name: 'ii–V that lands late', what: 'The resolution after the phrase you already understood. Dance time allows it.' },
      { name: 'Melody on 9 and 7', what: 'The tune sits on tensions as if they were folk notes.' },
    ],
    listen: [
      { title: '“Corcovado,” “Wave,” “Desafinado,” “Insensatez,” “Chega de Saudade”', why: 'Buy João/Jobim recordings. Licensed lead sheets. Transcribe the guitar’s inner walk, not only the vocal.' },
    ],
    skeleton: {
      label: 'Bossa major with borrowed iv (pedagogical)',
      bars: [
        ['Fmaj7', 'F-7', 'E-7', 'A7'],
        ['D-7', 'G7', 'G-7', 'C7'],
        ['Fmaj7', 'A7', 'D-7', 'D♭7'],
        ['C-7', 'F7', 'B♭maj7', 'E♭7'],
      ],
    },
    angular: {
      claim: 'Jobim is rarely jagged. His “angle” is a 7th or 9th treated as a folk neighbor. The surprise is harmonic, sung softly.',
      intervals: 'Steps, then a 4th. The 4th often lands on 9 of the new chord.',
      cell: 'Melody A–G–F over Fmaj7 to F-7. The G is 9, then F is 1 of the minor. Tiny, lethal.',
      write: 'Eight bars, melody mostly steps, every arrival tone is 7 or 9 of its chord, never 1 except the last note.',
    },
    etude: {
      title: 'Studio etude — “Borrowed Window”',
      feel: 'Bossa, soft. Pedal with the guitar’s right hand in mind — short.',
      bars: [
        ['Fmaj9', 'F-9', 'E-7', 'A7♭13'],
        ['D-9', 'G13', 'G-9', 'C13'],
        ['Fmaj9', 'A7♭9', 'D-9', 'D♭9'],
        ['C-9', 'F13', 'B♭maj9', 'B°7'],
      ],
    },
    keys: {
      notes: ['F', 'A', 'C', 'E', 'G'],
      label: 'Fmaj9 — 9 as a sung note',
      caption: 'G must be voicable by a singer. If it only works as a piano sparkle, rewrite.',
    },
    compose: 'Write 16 bars in F, bossa. Must include iv, one tritone sub, and a melody a singer can learn in one hearing. Portuguese optional. Honesty not optional.',
    arrange: 'Voice “Borrowed Window” for piano and voice: piano omits the melody. If the piano is louder than the imaginary singer, it is Hancock funk and you wandered.',
  },
  {
    id: 'jarrett',
    name: 'Keith Jarrett (and the Evans students)',
    role: 'Famous student of a language — after Evans, gospel and folk enter the room',
    lineage: 'Evans’s inner voice plus Miles’s time in the Charles Lloyd / Miles orbit, then the Köln-era solo concerts. Mehldau is the next generation of this hallway. The danger is soup: pedal, church, and no sentence. The discipline is still 3–7.',
    thesis: 'Gospel color is a borrowed door, not a personality. If you cannot play Powell on Tuesday, your Jarrett on Saturday is a mood playlist.',
    devices: [
      { name: 'Ostinato / vamping tonic', what: 'A left-hand figure that is the composition. Right hand orates. Peace Piece is the Evans ancestor; Jarrett builds cathedrals on it.' },
      { name: 'Mixolydian church', what: 'I7 as home, IV, plagal motion, sus. Not a blues chorus — a hymn that learned jazz.' },
      { name: 'Folk pentatonic over jazz bass', what: 'Simple right hand, literate left hand. The gap is the style.' },
      { name: 'Long form', what: 'Harmony as patience over ten minutes. Student version: 32 bars that do not rush the iv chord.' },
    ],
    listen: [
      { title: 'The Köln Concert (side A vamp), My Song, “Country”', why: 'Study how long a door stays open. Do not transcribe 40 minutes. Transcribe 16 bars of the left hand.' },
      { title: 'Brad Mehldau — Art of the Trio, “Sky Turning Grey (for Elliott Smith)”', why: 'The student of the student. Independent inner voices, pop song as chorale. Same test: is the inside alive?' },
    ],
    skeleton: {
      label: 'Gospel-jazz floor in G — I as G7, plagal, then a real ii–V so you do not drown',
      bars: [
        ['G7', 'C7', 'G7', 'G7'],
        ['C7', 'C-7', 'G7', 'E-7'],
        ['A-7', 'D7sus', 'G7', 'D7'],
      ],
    },
    angular: {
      claim: 'Jarrett’s angular is rhetorical: a spoken leap in a hymn. A 6th, then three repeated notes. The angle is oratory, not Monk.',
      intervals: '6ths and repeated 2nds. The repeat is the device.',
      cell: 'B–G–G–G–A over G7. Leap down, then speech.',
      write: 'Eight bars, at least one pitch repeated four times in a row. If it sounds stupid, you are not orating — change the voicing underneath, not the repeat.',
    },
    etude: {
      title: 'Studio etude — “Tuesday Hymn”',
      feel: 'Slow, in 8. Left hand ostinato on G–D–F–E. Right hand orates.',
      bars: [
        ['G7', 'G7', 'C7', 'C7'],
        ['G7', 'E-7', 'A-7', 'D7sus'],
        ['G7', 'C-7', 'G7', 'E♭maj7'],
        ['A-7', 'D7', 'G7', 'D7'],
      ],
    },
    keys: {
      notes: ['G', 'B', 'F', 'A'],
      label: 'G7 as home — 1 3 ♭7 9',
      caption: 'This is church-dominant, not “unresolved V.” Home can be a 7 chord. Powell already knew. Jarrett blesses it.',
    },
    compose: 'Write 32 bars that could open a solo concert: 16 bars ostinato, 8 bars that actually modulate, 8 bars home. If you never modulate, it is incense. If you modulate every two bars, it is Powell and you wandered.',
    arrange: 'Left-hand ostinato written out (not “comp”). Right hand three-note hymn. No pedal drowning the ostinato’s rhythm.',
  },
  {
    id: 'gryce',
    name: 'Gigi Gryce',
    role: 'Stand — the score on your piano this week',
    lineage:
      'The paper on the stand is “Up In Quincy’s Room” (Gigi Gryce, © 1953 American Academy of Music). Keep that book. We do not typeset it. Latin-bebop minor: tonic Cm6, then ii–Vs that refuse to sit still — including a ii–V a half step above the real one.',
    thesis:
      'Cm6 here is home, not jewelry. Cory’s Gm6 in D major is borrowed iv. Same four-note shape, other sentence. If you mix those two jobs, you cannot hear either.',
    devices: [
      { name: 'Tonic minor-sixth', what: 'i(add6) as the room: C–E♭–G–A. Not a passing color. The Latin bass can sit under it all night.' },
      { name: 'ii–V a half step too high', what: 'F♯m7–B7 (or B7♭5) where the ear expects Dm7–G7. Then drop into the real ii–V. Bebop pressure, not a new key.' },
      { name: 'Altered V in minor', what: 'G7♯5 (G7+5) into Cm. The raised 5th is the sting. Do not brighten it into a pop dominant.' },
      { name: 'Descending ii–V sequence', what: 'Whole-step drop of ii–Vs as a bridge language (Fm7–B♭7, E♭m7–A♭7, D♭m7–G♭7…). Cycle, then home. Write your own rungs — do not copy Quincy’s bridge.' },
    ],
    listen: [
      { title: 'Gigi Gryce — “Up In Quincy’s Room” (the edition on your stand, 1953)', why: 'Play from the paper you own. Transcribe the bass ostinato from that page. Do not photograph it into software. Do not ask this book to reprint it.' },
      { title: 'Gryce / Donald Byrd small-group records; “Nica’s Tempo,” “Minority”', why: 'Same composer, other doors. Buy licensed records. The Latin feel is a tempo marking, not a shaker overlay.' },
    ],
    skeleton: {
      label: 'Latin minor floor in C — Gryce devices, not Quincy’s lead sheet',
      bars: [
        ['Cm6', 'Am7 D7', 'Cm6', 'F♯m7 B7♭5'],
        ['Dm7', 'G7♯5', 'Cm6', 'Bm7 E7'],
      ],
    },
    angular: {
      claim: 'Gryce’s line is bebop over a dance bass. Angular is chromatic enclosure into 3 of the next chord, while the left hand stays Latin and stupid-on-purpose.',
      intervals: '2nds and a sudden ♭5 into the V. The bass does not get the angle. The right hand does.',
      cell: 'Original cell (not Gryce): over G7♯5 to Cm6, try B–A♭–G–E♭ — enclosure of G, then 3 of Cm.',
      write: 'Eight notes that hit 3 of the “wrong” ii–V (A♯ of F♯m7 or D♯ of B7) on an offbeat, then 3 of Cm on the downbeat.',
    },
    etude: {
      title: 'Studio etude — “Quincy’s Neighbor” (C minor Latin, original)',
      feel: 'Medium Latin. Left hand: a two-bar ostinato you invent. Not the riff from the 1953 page. Right hand: head, then one chorus of language.',
      bars: [
        ['Cm6', 'Am7 D7', 'Cm6', 'F♯m7 B7♭5'],
        ['Dm7', 'G7♯5', 'Cm6 E7', 'Am7 D7'],
        ['Cm6', 'Fm7 B♭7', 'E♭m7 A♭7', 'Dm7 G7♯5'],
        ['Cm6', 'Bm7 E7', 'Am7 D7', 'G7♯5 Cm6'],
      ],
    },
    keys: {
      notes: ['C', 'E♭', 'G', 'A'],
      label: 'Cm6 — tonic i(add6), not Cory’s borrowed iv',
      caption: 'C–E♭–G–A. Same shape as Em7♭5/C. In Quincy’s language this is home. In Cory’s D-major ballad, Gm6 is the borrowed door. Name the job before you play the keys.',
    },
    compose: 'Write YOUR song, not a Quincy costume. Feeling first. Take i6-as-home, the half-step-high ii–V, the dance floor. Leave his riff and his title. If it could be sung to Quincy’s Room, throw it out. Then open the Song lab.',
    arrange: 'Take “Quincy’s Neighbor.” Leave the changes. Replace the ostinato with shells. If the tune dies, the tune was the ostinato — write a real melody.',
  },
  {
    id: 'waller',
    name: 'Thomas “Fats” Waller',
    role: 'Stand — the score on your piano this week',
    lineage:
      'The paper on the stand is “Functionizin’” (Thomas “Fats” Waller & Irving Mills, © 1935 American Academy of Music, renewed 1963). The title is the lesson: harmonic function as a sport. Stride left hand is the drummer. We do not typeset that solo.',
    thesis:
      'If the left hand cannot keep the room without looking, the right hand is a liar. Function means I, vi, ii, V — named, then dressed. Speed is optional. The oom-pah is not.',
    devices: [
      { name: 'Stride left hand', what: 'Low bass (1, then 5 or chromatic approach) on the beat; a mid-register chord on the and. Two jobs, one arm. The chord is 1–3–5–7 or a shell, not a cluster.' },
      { name: 'Function circle', what: 'I – vi – ii – V, or I – VI7 – ii – V. Waller “functionizes”: every chord is going somewhere. Standing on I without a reason is not this language.' },
      { name: 'Broken-octave melody', what: 'Right hand states the tune in octaves or broken octaves so it reads in a hall. Not because it is harder. Because the piano is a band.' },
      { name: 'Chromatic bass approach', what: 'The bass walks into the next root by half step from above or below. That is the left hand’s bebop. The right hand may still be ragging.' },
    ],
    listen: [
      { title: 'Fats Waller — “Functionizin’,” “Ain’t Misbehavin’,” “Handful of Keys,” “Jitterbug Waltz”', why: 'The 1935 paper stays on the stand. Play it from the book you photographed. Then listen to Waller, not to a MIDI file of the same notes.' },
      { title: 'James P. Johnson (teacher of the stride house) — see the next chapter', why: 'Waller is the famous student. Johnson is the grammar. Do not skip the teacher because the student is funnier.' },
    ],
    skeleton: {
      label: 'Stride function floor in F — pedagogical, not Functionizin’',
      bars: [
        ['F', 'D7', 'G-7', 'C7'],
        ['F', 'F7', 'B♭', 'B♭m6'],
        ['F D7', 'G-7 C7', 'F D♭7', 'C7 F'],
      ],
    },
    angular: {
      claim: 'Waller’s angle is rhythmic: a right-hand jab off the stride’s grid. Harmony is mostly diatonic-plus-function. The surprise is when the left hand arrives a hair late, on purpose, and the room laughs.',
      intervals: 'Octaves, then a 2nd crush. The crush is the joke. Do not crush every bar.',
      cell: 'Original cell (not Waller): A–C–A–F over F, then E♭ as a blue neighbor into D7.',
      write: 'Eight bars. Left hand never stops. Right hand may rest. If both rest, it is not stride.',
    },
    etude: {
      title: 'Studio etude — “Function Class” (F, original)',
      feel: 'Medium stride. Write the left hand out for a week. No pedal as glue. Pedal is a door, not a floor.',
      bars: [
        ['F', 'D7', 'G-7', 'C7'],
        ['F A7', 'D-7 G7', 'C7', 'C7'],
        ['F', 'F7', 'B♭', 'B♭m6'],
        ['F D7', 'G-7 C7', 'F', 'C7'],
      ],
    },
    keys: {
      notes: ['F', 'A', 'C', 'E'],
      label: 'Fmaj7 shell — what the stride chord is saying',
      caption: 'On the and of the beat the left hand often grabs 1–3–7 or 3–5–7 in the middle of the piano. If that grab is late every time, it is a limp. If it is early, it is panic.',
    },
    compose: 'Write YOUR song a dancer could count. Left hand fully written. Take function and one joke. Leave the 1935 circus. No quotation of Functionizin’. Then open the Song lab.',
    arrange: 'Play “Function Class” as: (1) left hand alone, (2) right-hand octaves, (3) both. If (3) is worse than (1), the right hand is stealing the beat. Soften it.',
  },
  {
    id: 'johnson',
    name: 'James P. Johnson',
    role: 'Stand — the score on your piano this week',
    lineage:
      'The paper on the stand is “Blues For Fats” (James P. Johnson, © 1948 Mills Music) — slow blues, stride house, written for the student who became the star. Pages of broken octaves and 8va are the orchestra. We do not typeset that solo. Johnson taught Waller. This is the grammar of the house.',
    thesis:
      'Slow blues is not less stride. It is stride with time to hear the 3rd and 7th. If you rush “Blues For Fats,” you are playing a different piece. If you only play the runs, you are playing a different instrument.',
    devices: [
      { name: 'Slow stride blues', what: '12 bars. Left hand still bass-then-chord. The space between them is the blues. Fill it with weight, not with extra notes.' },
      { name: 'Broken-octave oration', what: 'Right-hand melody doubled at the octave, or broken, so the blues speaks in a hall. The run is punctuation, not the sentence.' },
      { name: 'IV as a room, not a visit', what: 'Bars 5–6 live on IV. Johnson will color it (6, 9, minor iv) without abandoning the blues sentence.' },
      { name: 'Turnaround as theater', what: 'Bars 11–12 are where the next chorus is announced. Chromatic bass, diminished passing, or a V that takes its time. Not a cliché stamp.' },
    ],
    listen: [
      { title: 'James P. Johnson — “Blues For Fats,” “Carolina Shout,” “Snowy Morning Blues”', why: 'The 1948 paper stays on the stand. Carolina Shout is the etude the house had to pass. Buy recordings. Do not reduce Shout to a YouTube challenge.' },
      { title: 'Fats Waller playing Johnson; later stride (Donaldson, Sutton) only after the left hand is honest', why: 'Lineage, not a playlist. The student chapter is Waller. This chapter is the teacher.' },
    ],
    skeleton: {
      label: 'Slow blues floor in C — Johnson grammar, not the 1948 solo',
      bars: [
        ['C7', 'C7', 'C7', 'C7'],
        ['F7', 'F-6', 'C7', 'A7'],
        ['D-7', 'G7', 'C7 A7', 'D-7 G7'],
      ],
    },
    angular: {
      claim: 'Johnson’s angular is a blues third that arrives late, in octaves. The run that follows is a laugh. If you play only the laugh, the teacher leaves the room.',
      intervals: 'Octaves, then a minor 3rd crush (E♭ against E). Then steps down.',
      cell: 'Original cell (not Johnson): E–E♭–C–A over C7, in octaves. Speech, then rest.',
      write: 'A 12-bar melody that can be played in octaves without becoming a drill. Rest in bars 4, 8, or 12.',
    },
    etude: {
      title: 'Studio etude — “Not For Fats” (C blues, original)',
      feel: 'Slow blues. Count 12. Left hand written. Right hand octaves on the head. Runs only in bars 4, 8, 12 — and only if the sentence already exists.',
      bars: [
        ['C7', 'F7', 'C7', 'C7'],
        ['F7', 'F-6', 'C7', 'A7♭9'],
        ['D-7', 'G7♯5', 'C7 A7', 'D-7 G7'],
      ],
    },
    keys: {
      notes: ['C', 'E', 'E♭', 'B♭'],
      label: 'C7 with a blue 3rd — E and E♭ in the same sentence',
      caption: 'The blues third is a neighbor, not a wrong note. In octaves it is a choir. If both 3rds are equally loud all the time, it is a smear, not speech.',
    },
    compose: 'Write YOUR slow song. Stride left hand fully notated. Orate in octaves. Title it for someone in the room — not for Fats. If it quotes Blues For Fats or Carolina Shout, start over. Then open the Song lab.',
    arrange: 'Chorus 1: left hand only. Chorus 2: add octaves. Chorus 3: one run, bars 11–12 only. Stop.',
  },
]
