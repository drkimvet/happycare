export const VOLUME = {
  studio: 'Piano with Lily',
  title: 'When One Note Moves',
  subtitle: 'Jazz and cabaret composition at the piano',
  volume: 'Volume I',
  claim:
    'Harmony is not a stack of names. It is a note that stays, a note that walks, and a wait you can hear. This volume teaches that, then asks you to write.',
}

export const SHARED_CHORUS = {
  title: 'Studio chorus · bars 17–20',
  symbols: 'Gmaj9 | D/F♯ | Aadd9 | E9',
  bars: [['Gmaj9', 'D/F♯', 'Aadd9', 'E9']],
  melody: ['B', 'D', 'A'],
  why: 'Cory’s D-major ballad, bars 17–20. The source chart uses rhythm slashes. The right-hand reference B–D–A was written for this experiment. Every workshop tests one documented choice on these four bars. Buy and transcribe the named records. Do not copy the heads.',
}

export type KeyMap = {
  notes: string[]
  label: string
  caption: string
}

export type VolLesson = {
  id: string
  page: number
  part: string
  title: string
  claim: string
  hear: string[]
  play: string[]
  compose: string
  keys?: KeyMap[]
  bars?: string[][]
  chartTitle?: string
  listen?: string
  artistHref?: string
  workshopN?: number
  nextHref?: string
  prevHref?: string
}

export const LESSONS: VolLesson[] = [
  {
    id: 'hear',
    page: 2,
    part: 'Start at the keyboard',
    title: 'Hear the change',
    claim:
      'Before you name a chord, hear one voice move. If you cannot sing the moving note, the symbol is a costume.',
    hear: [
      'Play C major, then move only E to E♭. Name what changed before you name the chord.',
      'Play it again with your eyes closed. If a partner cannot hear the change, the voicing is too thick.',
    ],
    play: [
      'Left hand: C and G. Right hand: E, then E♭, then back. One finger is the lesson.',
      'Do the same with B to B♭ over C–E–G. Dominant color arrives as one pitch, not a new stack.',
    ],
    compose: 'Write four bars that change only one pitch class per bar. Mark the moving voice in the score.',
    keys: [
      {
        notes: ['C', 'E', 'G'],
        label: 'C — before',
        caption: 'Three notes. Home. Do not add a sixth yet.',
      },
      {
        notes: ['C', 'E♭', 'G'],
        label: 'Cm — one note moved',
        caption: 'E became E♭. That is the whole event.',
      },
    ],
  },
  {
    id: 'c7',
    page: 3,
    part: 'Start at the keyboard',
    title: 'C7, one note at a time',
    claim: 'A dominant is not four notes arriving together. It is a triad that grows a seventh, then a color.',
    hear: [
      'C → C7: only B♭ enters. Sing the new note.',
      'C7 → C7♭5: only G falls to G♭. The tritone has two teeth now.',
      'C7♭5 → Cm7♭5: only E falls to E♭. Major becomes minor on the same skeleton.',
    ],
    play: [
      'Keep C in the bass for all four maps. Change one right-hand pitch at each step.',
      'Voice just the third and seventh. Add the fifth only when you can hear it move.',
    ],
    compose: 'Take any major triad. Write the same four-step mutation. End on the half-diminished chord.',
    keys: [
      { notes: ['C', 'E', 'G'], label: 'C', caption: 'Triad.' },
      { notes: ['C', 'E', 'G', 'B♭'], label: 'C7', caption: 'B♭ is the news.' },
      { notes: ['C', 'E', 'G♭', 'B♭'], label: 'C7♭5', caption: 'G fell. The tritone is E–B♭ and C–G♭.' },
      { notes: ['C', 'E♭', 'G♭', 'B♭'], label: 'Cm7♭5', caption: 'E fell. Same bass. New family.' },
    ],
  },
  {
    id: 'dim-aug',
    page: 4,
    part: 'Start at the keyboard',
    title: 'Diminished and augmented as motion',
    claim: 'These are not rare spices. They are triads with one note that refused to stay.',
    hear: [
      'C → C°: G falls to G♭. Then add B♭♭ (A) for C°7 if you need the four-note box.',
      'C → Caug: G rises to G♯. The chord wants F or A♭ next. Choose.',
    ],
    play: [
      'Play C, C°, C, Caug, C. Only the fifth moves. Sing it.',
      'Resolve C°7 four ways. Write the destination of each resolution. One of them is a lie in this key. Cross it out.',
    ],
    compose: 'Eight bars. Use one diminished chord as a passing chord and one as a freeze. Label which is which.',
    keys: [
      { notes: ['C', 'E♭', 'G♭'], label: 'C°', caption: 'The fifth fell.' },
      { notes: ['C', 'E', 'G♯'], label: 'Caug', caption: 'The fifth rose.' },
    ],
  },
  {
    id: 'ninths',
    page: 5,
    part: 'Start at the keyboard',
    title: 'Ninths, elevenths, added sixths',
    claim: 'Extensions are scale tones that stay in the ear while the bass moves. They are not decorations for a crowded page.',
    hear: [
      'Cadd9: D is not a passing tone. Hold it.',
      'C6/9: A and D together. Cabaret home. Leave space after it.',
      'Cmaj9: B and D. The major seventh is still the grammar; the ninth is the window.',
    ],
    play: [
      'Play C, Cadd9, C6, C6/9. Add one pitch per step. Do not skip to the full stack.',
      'Sing the added note while a partner plays the triad. If you cannot hear it, drop a chord tone, not the color.',
    ],
    compose: 'Four bars of a ballad that never uses more than four pitches at once. One of them must be a ninth or a sixth.',
    keys: [
      { notes: ['C', 'E', 'G', 'D'], label: 'Cadd9', caption: 'D is the window.' },
      { notes: ['C', 'E', 'G', 'A', 'D'], label: 'C6/9', caption: 'Home that can speak a lyric.' },
    ],
  },
  {
    id: 'blue-monk',
    page: 6,
    part: 'Monk studies',
    title: 'Blue Monk — keep the landing',
    claim: 'A blues head is a landing tone with a walk toward it. Monk repeats the walk at new heights. Buy the C edition. Do not copy the head here.',
    hear: [
      'Listen to Blue Monk. Clap only the long notes. Those are the landings.',
      'The form is twelve-bar blues. Furniture, not the tune.',
    ],
    play: [
      'Play a B♭ blues: B♭7 | E♭7 | B♭7 | B♭7 | E♭7 | E♭7 | B♭7 | G7 | C-7 | F7 | B♭7 G7 | C-7 F7.',
      'Invent a two-note cell that always lands on D. Move the cell later in the bar each chorus.',
    ],
    compose: 'Eight bars. Same landing pitch three times. Change only when it starts. That is the Monk operation, not a Monk quotation.',
    bars: [
      ['B♭7', 'E♭7', 'B♭7', 'B♭7'],
      ['E♭7', 'E♭7', 'B♭7', 'G7'],
      ['C-7', 'F7', 'B♭7 G7', 'C-7 F7'],
    ],
    chartTitle: 'Jazz-blues floor in B♭ — teaching skeleton',
    listen: 'Thelonious Monk, Blue Monk. Study the published lead sheet in the Hal Leonard C Edition.',
    artistHref: '#/jazz/artist/monk',
  },
  {
    id: 'straight',
    page: 7,
    part: 'Monk studies',
    title: 'Straight, No Chaser — move the first attack',
    claim: 'A short figure returns at different points in the bar. The foot marks one accent; the tune suggests another.',
    hear: [
      'Tap four quarter notes. Clap only the first attack of each return of the figure.',
      'Where the clap misses the downbeat, the phrase leans forward.',
    ],
    play: [
      'On the studio chorus, keep B–D–A. Start on beat one, beat two, then the “and” of one. Left hand stays on beat one.',
      'Change the ending to E in bar four.',
    ],
    compose: 'Write eight bars with three new notes. Save the first change of ending pitch for the answer.',
    bars: SHARED_CHORUS.bars,
    chartTitle: SHARED_CHORUS.title,
    listen: 'Thelonious Monk, Straight, No Chaser. Hal Leonard C Edition.',
    artistHref: '#/jazz/artist/monk',
  },
  {
    id: 'misterioso',
    page: 8,
    part: 'Monk studies',
    title: 'Misterioso — sixths that walk',
    claim: 'Parallel sixths can be the whole theme. The harmony is the walk, not a stack under a tune.',
    hear: [
      'Listen for two voices the same distance apart. Sing the lower one. Then the upper.',
      'When they stop walking, the phrase has ended — even if the form has not.',
    ],
    play: [
      'Play B–G, then D–B, then A–F♯ over Gmaj9. Those are sixths from the studio melody.',
      'Keep the interval. Move both notes a step. Do not add a third voice yet.',
    ],
    compose: 'Four bars of parallel sixths. Break the interval once on purpose. That break is the sentence.',
    keys: [
      { notes: ['B', 'G'], label: 'Sixth', caption: 'Two notes. Enough.' },
      { notes: ['D', 'B'], label: 'Sixth, moved', caption: 'The distance stayed. The place changed.' },
    ],
    listen: 'Thelonious Monk, Misterioso. Hal Leonard C Edition.',
    artistHref: '#/jazz/artist/monk',
  },
  {
    id: 'neednt',
    page: 9,
    part: 'Monk studies',
    title: 'Well You Needn’t — a half step is a door',
    claim: 'A theme that sits a half step away from home teaches you to hear the door, not to collect chromatic chords.',
    hear: [
      'Play F, then G♭, then F. That is the A-section rumor of Well You Needn’t. Buy the paper for the real theme.',
      'The half step is the character. The rest of the form is the room it walks through.',
    ],
    play: [
      'On Gmaj9, play G then A♭ then G in the right hand. Left hand does not follow yet.',
      'Let the left hand take the half step while the right hand holds G. Which version is a door, which is a twitch?',
    ],
    compose: 'Eight bars. One half-step door in bar two, another in bar six. They must not be the same interval direction.',
    listen: 'Thelonious Monk, Well You Needn’t (It’s Over Now). Hal Leonard C Edition.',
    artistHref: '#/jazz/artist/monk',
  },
  {
    id: 'epistrophy',
    page: 10,
    part: 'Monk studies',
    title: 'Epistrophy — both fingers rise',
    claim: 'From F–C♭ to F♯–C both voices rise a semitone. The form turns because two notes agree to move.',
    hear: [
      'Voice just the third and seventh on the left: F and C♭, then F♯ and C.',
      'Add the right hand. Keep its rests audible.',
    ],
    play: [
      'Play the two dyads slowly. Name each pitch. Then name the interval (augmented fifth becoming a fifth, or a tritone becoming a fifth — say what you hear).',
      'Write the same rise a whole step lower. Does the lesson survive transposition?',
    ],
    compose: 'Four-bar tag. Two voices rise a semitone into the downbeat of bar one of a repeat. Stop there.',
    keys: [
      { notes: ['F', 'C♭'], label: 'Before', caption: 'Left-hand guide. C♭ is B on the keyboard; spell it as the paper does.' },
      { notes: ['F♯', 'C'], label: 'After', caption: 'Both fingers rose. That is the turn.' },
    ],
    listen: 'Thelonious Monk, Epistrophy. Hal Leonard C Edition.',
    artistHref: '#/jazz/artist/monk',
  },
  {
    id: 'three-exits',
    page: 11,
    part: 'Comparative listening',
    title: 'Three exits from a loop',
    claim: 'Change a voice, a destination, or the length of the wait. Those are three different compositions.',
    hear: [
      'Strayhorn, Take the “A” Train: C → D7 → Dm7 → G7 → C. Keep D in the bass and lower F♯ to F. The same F becomes the seventh of G7.',
      'Dameron, Lady Bird: Cmaj7 → E♭maj7 → A♭maj7 → D♭maj7 → Cmaj7. Hold C from D♭maj7 into Cmaj7. When do you first hear home?',
      'Tizol and Ellington, Caravan: C7 → Fm. Wait four extra beats before resolving. How did the wait change the weight?',
    ],
    play: [
      'Play D7 then Dm7 with bass D. Sing F♯ down to F.',
      'Play the Dameron roots with major sevenths, then with lowered sevenths. Keep C on top of the last change.',
    ],
    compose: 'Write three four-bar exits from C. One changes an inner voice, one changes the destination chord, one only waits.',
    keys: [
      { notes: ['D', 'F♯', 'A', 'C'], label: 'D7', caption: 'F♯ is the third. Hold the bass.' },
      { notes: ['D', 'F', 'A', 'C'], label: 'Dm7', caption: 'F♯ fell. Same bass. New function on the way to G7.' },
    ],
    listen: 'Buy Strayhorn / Ellington, Take the “A” Train; Dameron, Lady Bird; Ellington, Caravan. Transcribe. Do not typeset the heads here.',
    artistHref: '#/jazz/artist/ell',
  },
  {
    id: 'left-hand',
    page: 12,
    part: 'Comparative listening',
    title: 'What does the left hand know?',
    claim: 'The bass can identify the song while the right hand rests. If it cannot, you do not have a piece yet.',
    hear: [
      'Joplin, Maple Leaf Rag and Johnson, Carolina Shout: sing only the low notes, then tap only the middle-register chords. Where does the weight shift?',
      'Waller, Honeysuckle Rose, then Silver, Song for My Father: write a two-beat bass figure that can identify your song in a right-hand rest.',
      'Williams, Zodiac Suite and Nichols, The Gig / Opus Z: mark where the bass rests, where the right hand speaks first, and where both hands attack together.',
    ],
    play: [
      'Play four bars of left hand alone. A partner must be able to tap the form.',
      'Add the right hand. If the left hand becomes decoration, you went backwards.',
    ],
    compose: 'Two-bar bass figure. Use it as an introduction, then keep it under a new melody. Leave one gap for another player.',
    listen: 'Maple Leaf Rag; Carolina Shout; Honeysuckle Rose; Song for My Father; Zodiac Suite; Nichols trio recordings.',
    artistHref: '#/jazz/artist/johnson',
  },
  {
    id: 'chorus',
    page: 13,
    part: 'Shared chorus',
    title: 'Four bars, thirteen choices',
    claim:
      'Bars 17–20 of the D-major studio chart. Each artist workshop takes one documented choice in a particular work and tests it here. Arrange, then close the book and compose.',
    hear: [
      'B to D rises a minor third. D to A falls a perfect fourth. A is the ninth of Gmaj9 and can ring over D.',
      'Sing the whole line in one breath.',
    ],
    play: [
      'Play Gmaj9 | D/F♯ | Aadd9 | E9 with B–D–A in the right hand.',
      'Mark what would survive an arrangement. Then put the book down before you write your own motif.',
    ],
    compose:
      'Close the model. Choose a fresh motif, bass and form. Compare two bars of your work to the passage that prompted the idea. The scores in the workshops are original classroom exercises.',
    keys: [
      { notes: ['B', 'D', 'A'], label: 'Opening contour', caption: 'B–D–A. One breath.' },
      { notes: ['G', 'B', 'D', 'F♯', 'A'], label: 'Gmaj9', caption: 'First harmony. A is the ninth.' },
    ],
    bars: SHARED_CHORUS.bars,
    chartTitle: SHARED_CHORUS.symbols,
    listen: 'Play Cory’s full ballad after you can sing these four bars. The Gm6 at bar 21 is the next door, not this chorus.',
    artistHref: '#/jazz/cory',
  },
  {
    id: 'ws-monk',
    page: 14,
    part: 'Artist workshops',
    title: 'Monk — move the first attack',
    claim: 'Keep the pitches and durations of B–D–A. Change only where the first attack sits.',
    workshopN: 1,
    hear: ['In Straight, No Chaser a short figure returns at different points in the bar.'],
    play: [
      'Start B–D–A on beat one, beat two, then the “and” of one. Left hand on beat one.',
      'Change the ending to E in bar four.',
    ],
    compose: 'Eight bars with three new notes. Save the first change of ending pitch for the answer.',
    keys: [
      { notes: ['B', 'D', 'A'], label: 'Motif', caption: 'Do not change these pitches yet.' },
      { notes: ['G', 'D', 'F♯'], label: 'Left-hand opening', caption: 'Beat one stays. The tune leans.' },
    ],
    bars: SHARED_CHORUS.bars,
    chartTitle: SHARED_CHORUS.symbols,
    listen: 'Straight, No Chaser.',
    artistHref: '#/jazz/artist/monk',
  },
  {
    id: 'ws-strayhorn',
    page: 15,
    part: 'Artist workshops',
    title: 'Strayhorn — turn a harmony around a stationary bass',
    claim: 'Hold the bass. Lower the third. A secondary seven becomes the ii of a familiar cadence.',
    workshopN: 2,
    hear: ['Take the “A” Train: D7 gives way to Dm7 before G7. Hold bass D and sing F♯ down to F.'],
    play: [
      'Move the idea to E. In bar four, G♯ in E9 becomes G in Em7. Keep F♯ in the melody, the ninth of both chords.',
      'Add A7 in a fifth bar and listen for its destination.',
    ],
    compose: 'Compare E9 → A7 with E9 → Em7 → A7. Write eight bars where a bass supports both a major and a minor third. Keep a common tone in the tune.',
    keys: [
      { notes: ['G♯', 'D'], label: 'E9 guide tones', caption: 'G♯–D. The tritone of E9.' },
      { notes: ['G', 'D'], label: 'Em7 guide tones', caption: 'G♯ fell. Bass can stay E.' },
    ],
    bars: [['Gmaj9', 'D/F♯', 'Aadd9', 'E9 → Em7']],
    listen: 'Billy Strayhorn, Take the “A” Train.',
    artistHref: '#/jazz/artist/ell',
  },
  {
    id: 'ws-dameron',
    page: 16,
    part: 'Artist workshops',
    title: 'Dameron — write the next downbeat',
    claim: 'The closing bars approach the next downbeat through rising-third roots. Hold a common tone over the last change.',
    workshopN: 3,
    hear: ['Lady Bird: C–E♭–A♭–D♭ roots into C. In the major-seventh version, C above D♭ becomes the root of the next chord.'],
    play: [
      'Aim for D. Bars three and four: Dmaj7 → Fmaj7 → B♭maj7 → E♭maj7. Hold the upper D as the bass moves from E♭ to D.',
    ],
    compose: 'Compare E♭maj7 and E♭7 before D. Write two endings to an eight-bar A section. One returns to A; one enters a new B section.',
    keys: [
      { notes: ['E♭', 'G', 'B♭', 'D'], label: 'Last chord', caption: 'E♭maj7. D is already the next home.' },
      { notes: ['D', 'F♯', 'A', 'C♯'], label: 'Next downbeat', caption: 'Dmaj7. The held D was the announcement.' },
    ],
    bars: [['Gmaj9', 'D/F♯', 'Dmaj7 → Fmaj7', 'B♭maj7 → E♭maj7']],
    listen: 'Tadd Dameron, Lady Bird. Compare versions with lowered sevenths.',
  },
  {
    id: 'ws-ellington',
    page: 17,
    part: 'Artist workshops',
    title: 'Ellington — move a voice beneath a long note',
    claim: 'A sustained melody can carry four changes of color if an inner voice walks.',
    workshopN: 4,
    hear: ['In a Sentimental Mood: a D-minor setting can place Dm, Dm(maj7), Dm7 and Dm6 along D–C♯–C–B.'],
    play: [
      'Hold A through bar two. Over bass F♯, play D–C♯–C–B as an inner line.',
    ],
    compose: 'Write a ballad with a two-bar held note. Sing an inner voice before selecting the bass.',
    keys: [
      { notes: ['F♯'], label: 'Stationary bass', caption: 'F♯ stays. Color moves above it.' },
      { notes: ['D', 'C♯', 'C', 'B'], label: 'Descending inner voice', caption: 'Four colors, one melody note A.' },
    ],
    bars: [['Gmaj9', 'F♯ bass + inner line', 'Aadd9', 'E9']],
    listen: 'Duke Ellington, In a Sentimental Mood.',
    artistHref: '#/jazz/artist/ell',
  },
  {
    id: 'ws-williams',
    page: 18,
    part: 'Artist workshops',
    title: 'Mary Lou Williams — two portraits from one contour',
    claim: 'Aries and Taurus share a studio, not a costume. Register and duration distinguish the characters.',
    workshopN: 5,
    hear: ['Zodiac Suite: Aries evokes Holiday and Webster; Taurus connects with Ellington and Williams. Follow the voice that carries the gesture.'],
    play: [
      'The figure speaks high and alone in bars one and two. In bars three and four it comes down an octave and the left hand answers.',
    ],
    compose: 'Write two four-bar portraits with a shared motif. Distinguish your characters through register and duration.',
    keys: [
      { notes: ['B', 'D', 'A'], label: 'High figure', caption: 'Alone.' },
      { notes: ['B', 'D', 'A'], label: 'Lower echo', caption: 'Same contour. New character.' },
    ],
    bars: SHARED_CHORUS.bars,
    listen: 'Mary Lou Williams, Zodiac Suite — Aries and Taurus, piano and orchestral settings.',
  },
  {
    id: 'ws-nichols',
    page: 19,
    part: 'Artist workshops',
    title: 'Herbie Nichols — give the theme a change of gait',
    claim: 'The same pitches can hesitate, stomp, or prance. Attack and rest are the character.',
    workshopN: 6,
    hear: ['The Gig: sing the theme, then listen for coinciding piano and drum attacks.'],
    play: [
      'Rests detach B, D and A in bar one. Longer values join them in bar two. Bar three alternates bass and chord. Bar four leaves space.',
    ],
    compose: 'Write three scenes with one theme: hesitation, certainty, hesitation. Shorten the last one by a beat.',
    keys: [
      { notes: ['B', 'D', 'A'], label: 'Detached pitches', caption: 'Rests are part of the walk.' },
      { notes: ['B', 'D', 'A'], label: 'Connected answer', caption: 'Same notes, different gait.' },
    ],
    bars: SHARED_CHORUS.bars,
    listen: 'Herbie Nichols, The Gig.',
  },
  {
    id: 'ws-johnson',
    page: 20,
    part: 'Artist workshops',
    title: 'James P. Johnson — let the bass announce the next chord',
    claim: 'Beats one and three for bass, two and four for chords. A bass note can be the fifth of the chord that has not arrived.',
    workshopN: 7,
    hear: ['Carolina Shout: read low bass and middle-register chords separately. What changes in the right-hand density while the left hand travels?'],
    play: [
      'B on beat three of bar three is a fifth above the following bass E. Sing the right-hand A while practicing the left hand without pedal.',
    ],
    compose: 'Eight bars for left hand alone. Give bars four and eight different approaches. Ask a partner to mark the phrase endings.',
    keys: [
      { notes: ['A', 'B'], label: 'Third-bar bass material', caption: 'B prepares E.' },
      { notes: ['E'], label: 'Next bass', caption: 'The destination the B already named.' },
    ],
    bars: SHARED_CHORUS.bars,
    listen: 'James P. Johnson, Carolina Shout (1921 recording / published transcription).',
    artistHref: '#/jazz/artist/johnson',
  },
  {
    id: 'ws-waller',
    page: 21,
    part: 'Artist workshops',
    title: 'Fats Waller — keep one landing note in the ear',
    claim: 'Two short notes lead to a long A. A is successively the ninth of G, the fifth of D, and the root of A.',
    workshopN: 8,
    hear: ['Honeysuckle Rose: sing the opening cell, clap the rhythm, name the arrival note.'],
    play: [
      'Bars one and two land on A. Bar three starts on C♯ and preserves the arrival time. Bar four delays the answer.',
    ],
    compose: 'Write a two-bar tune that could carry words. Have a partner play three different harmonies supporting the same landing tone.',
    keys: [
      { notes: ['B', 'D', 'A'], label: 'Opening pitches', caption: 'The long note is A.' },
      { notes: ['C♯', 'B', 'A'], label: 'Third-bar answer', caption: 'Same landing. New approach.' },
    ],
    bars: SHARED_CHORUS.bars,
    listen: 'Fats Waller, Honeysuckle Rose. Study Functionizin’ for how a landing tone survives a new strain.',
    artistHref: '#/jazz/artist/waller',
  },
  {
    id: 'ws-silver',
    page: 22,
    part: 'Artist workshops',
    title: 'Horace Silver — identify a piece from its bass',
    claim: 'The bass figure must carry the pulse wherever the right hand rests.',
    workshopN: 9,
    hear: ['Song for My Father: the bass establishes the 1964 recording before the head enters. Listen to the space between attacks.'],
    play: [
      'Use a quarter, an eighth rest, an eighth-note response and a half note. Keep that rhythm four bars while changing pitches.',
    ],
    compose: 'Write a two-bar bass introduction. Carry it into the chorus. Leave one intentional gap for another player.',
    keys: [
      { notes: ['G', 'D'], label: 'First bass cell', caption: 'G then D. Space between them is the groove.' },
      { notes: ['E', 'B'], label: 'Fourth bass cell', caption: 'Same rhythm. New pitch. Still the piece.' },
    ],
    bars: SHARED_CHORUS.bars,
    listen: 'Horace Silver, Song for My Father (1964).',
  },
  {
    id: 'ws-joplin',
    page: 23,
    part: 'Artist workshops',
    title: 'Scott Joplin — hear two accents on one clock',
    claim: 'A right-hand syncopation can sustain across a left-hand attack. Both clocks must stay even.',
    workshopN: 10,
    hear: ['Maple Leaf Rag: find a right-hand syncopation that sustains across a left-hand attack. One player taps the pulse, another the tune.'],
    play: [
      'The right hand enters an eighth after each downbeat. The first B stretches across beat two. Bass and chords alternate steadily beneath.',
    ],
    compose: 'Write a two-bar question and answer. Move one syncopated attack in the answer onto the beat. Which version is a full stop?',
    keys: [
      { notes: ['B'], label: 'Offbeat entrance', caption: 'After the downbeat, not on it.' },
      { notes: ['B', 'D'], label: 'Left-hand chord', caption: 'The other clock.' },
    ],
    bars: SHARED_CHORUS.bars,
    listen: 'Scott Joplin, Maple Leaf Rag — use a public-domain edition of the piano rag.',
  },
  {
    id: 'ws-keezer',
    page: 24,
    part: 'Artist workshops',
    title: 'Geoffrey Keezer — pass a piano voice to another player',
    claim: 'A voice that continues after another releases is an arranging fact. Preserve the overlap at the piano first.',
    workshopN: 11,
    hear: ['Refuge: Keezer drew on an earlier piano concerto. Listen for a voice that continues after another releases.'],
    play: [
      'Bars one and two: single-line melody. Add a lower voice to D–A–B in bar three. Hold F♯ in bar four as the left hand picks up two chord tones.',
    ],
    compose: 'Distribute melody, sustained voice and rhythm among violin, horn and piano. Mark the release of every note.',
    keys: [
      { notes: ['D', 'A', 'B'], label: 'Bar three top line', caption: 'Bring the top forward after playing equal volume.' },
      { notes: ['F♯'], label: 'Held tone', caption: 'This note is now someone else’s part.' },
    ],
    bars: SHARED_CHORUS.bars,
    listen: 'Geoffrey Keezer, Refuge (horn overdubs by Rachel Drehmann).',
  },
  {
    id: 'ws-park',
    page: 25,
    part: 'Artist workshops',
    title: 'Hyuna Park — fit the tune inside three beats',
    claim: 'A bossa in 3/4 with double-time samba inside it. Keep the large pulse singable while the accompaniment gets busier.',
    workshopN: 12,
    hear: ['Hyuna Park, The Boy From Ipanema — her Jobim arrangement. Listen for the large three-beat pulse, then for quicker activity inside it.'],
    play: [
      'Fit B–D–A into three beats. Left hand lingers on beat one in bars one and two. Bar three has six left-hand eighths against the right hand’s larger pulse.',
    ],
    compose: 'Write your chorus in 4/4 and in 3/4. Double the accompaniment in one bar while keeping the tune singable.',
    keys: [
      { notes: ['B', 'D', 'A'], label: 'Melody in three', caption: 'One large pulse.' },
      { notes: ['A', 'E', 'B', 'C♯'], label: 'Third-bar bass material', caption: 'Busier, still inside the three.' },
    ],
    bars: SHARED_CHORUS.bars,
    listen: 'Hyuna Park, The Boy From Ipanema (Jobim arrangement). Buy Jobim’s song separately. This page is the 3/4 operation, not the Jobim head.',
    artistHref: '#/jazz/artist/jobim',
  },
  {
    id: 'ws-gierig',
    page: 26,
    part: 'Artist workshops',
    title: 'Vana Gierig — carry a theme across a scene change',
    claim: 'Solo piano into a defined pulse. The idea stays recognizable as its surroundings change.',
    workshopN: 13,
    hear: ['Declaration, from Making Memories: at the first transition, identify the sound that gives you a beat you could conduct.'],
    play: [
      'Sustain the left hand for two bars. In bar three give it four distinct attacks as B–D–A returns.',
    ],
    compose: 'Sixteen bars: free opening, pulsed middle, return. Carry one pitch across the transition. A listener must mark the scene change.',
    keys: [
      { notes: ['B', 'D', 'A'], label: 'Opening contour', caption: 'The theme you will keep.' },
      { notes: ['A', 'C♯', 'E', 'B'], label: 'Bar-three harmony', caption: 'New scene. Same contour.' },
    ],
    bars: SHARED_CHORUS.bars,
    listen: 'Vana Gierig, Declaration (Making Memories).',
  },
  {
    id: 'letter',
    page: 27,
    part: 'Independent miniature',
    title: 'Letter on Beat Three',
    claim: 'Keep the principle of shifting the first attack. New key, new motif. Eight bars in C minor.',
    hear: [
      'The motif E♭–C–G falls twice. Its first three statements begin in different places.',
      'Bar four changes all three notes. A♭ is the flat ninth above G7.',
    ],
    play: [
      'Cm7 | A♭maj7 | Fm7 | G7(♭9), then Cm7 | A♭maj7 | Fm7 → G7 | Cm.',
      'Bar five adds B♭ to extend the returning motif. Rest after the last chord, then begin again.',
    ],
    compose: 'Replace the final C in bar four with B. How does hearing the third of G7 affect your expectation of C minor?',
    keys: [
      { notes: ['E♭', 'C', 'G'], label: 'Motif', caption: 'Three notes. Move the first attack.' },
      { notes: ['G', 'B', 'D', 'F', 'A♭'], label: 'G7(♭9)', caption: 'A♭ is the sting. B is the third of the door home.' },
    ],
    bars: [
      ['Cm7', 'A♭maj7', 'Fm7', 'G7(♭9)'],
      ['Cm7', 'A♭maj7', 'Fm7 → G7', 'Cm'],
    ],
    chartTitle: 'Letter on Beat Three — original miniature',
  },
  {
    id: 'work-of-art',
    page: 28,
    part: 'Paired score study',
    title: 'Why the chorus turns here',
    claim: 'Jones and Farmer, Work of Art: B♭m6 → C7 keeps G and B♭ while D♭ falls to C and F falls to E. Then the pair drops a whole tone. Cory’s E9 → Gm6 → D/F♯ can carry the same two falling lines.',
    hear: [
      'Play B♭m6 → C7. Keep G and B♭. Lower D♭ to C and F to E.',
      'Move both chords a whole tone down: A♭m6 → B♭7.',
      'On the studio chart, E9 → Gm6 → D/F♯: two descending voices G♯–G–F♯ and B–B♭–A. If E sustains, it becomes the root, the sixth, then the added ninth.',
    ],
    play: [
      'Play the three studio chords twice, changing Gm6 to G6 just once. Ask a listener to sing the note that made home feel near. If they sing B♭, put it in the melody of your next version.',
    ],
    compose: 'Compose two new chords with two common tones and two half-step lines. Transpose the pair in one ending. Change its bass destination in another.',
    keys: [
      { notes: ['B♭', 'D♭', 'F', 'G'], label: 'B♭m6', caption: 'Work of Art pair, first chord. Buy the Jones–Farmer paper.' },
      { notes: ['C', 'E', 'G', 'B♭'], label: 'C7', caption: 'G and B♭ stayed. D♭ and F fell.' },
      { notes: ['E', 'G♯', 'B', 'D', 'F♯'], label: 'E9', caption: 'Studio bar 20.' },
      { notes: ['G', 'B♭', 'D', 'E'], label: 'Gm6', caption: 'Bar 21. Same door Cory already wrote seven times.' },
      { notes: ['F♯', 'A', 'D'], label: 'D/F♯', caption: 'Bar 22. Home in inversion.' },
    ],
    listen: 'Quincy Jones and Art Farmer, Work of Art. Score study of the printed chord symbols — do not reprint the head.',
    artistHref: '#/jazz/cory',
    nextHref: '#/jazz/jury',
  },
  {
    id: 'gryce-bass',
    page: 41,
    part: 'Paired score study',
    title: 'Gryce — how a bass figure holds a form',
    claim: 'Up in Quincy’s Room: a two-bar bass figure makes the introduction recognizable if the right hand drops out. After the second ending the bass returns and the right hand waits four bars.',
    hear: [
      'Play the opening with the left hand alone. A partner plays only the long upper chords and the short attacks. Which player keeps the introduction?',
      'The first A phrase rises E♭ to C, a major sixth, then falls a semitone to B. Play it with all three notes short, then restore the long B.',
    ],
    play: [
      'Map one chorus from the paper you bought: A1 1–8, A2 9–16, B 17–24, A3 25–32. Chorus numbers begin after the introduction.',
      'In A1 the B sustained in bar 3 is the eleventh of F♯m7, then the root of B7 when the bass changes. Sing that B on one breath.',
    ],
    compose: 'Write a twelve-bar introduction that is only a bass figure plus two kinds of right-hand attack: long, then short, then silence. The bass must survive without the right hand.',
    listen: 'Gigi Gryce, Up In Quincy’s Room (American Academy of Music, 1953). Buy the paper. This page is the bass-and-form operation.',
    artistHref: '#/jazz/artist/gryce',
    prevHref: '#/jazz/atlas',
  },
  {
    id: 'gryce-fifth',
    page: 42,
    part: 'Paired score study',
    title: 'Where does the altered fifth go?',
    claim: 'Two cadences from Gryce’s A section. The altered fifth becomes the third of the next chord. Sing it across the bar line before you name either chord.',
    hear: [
      'B7(♭5) → Dm7: F and A stay. B rises to C as D♯ falls to D. The first altered fifth becomes the third of Dm7.',
      'G7(♯5) → Cm: the printed +5 raises D to D♯, which is E♭, the third of Cm. Hold the black key as B rises to C, then release it for a breath and compare.',
    ],
    play: [
      'Play each change with the keyboard out of the student’s view. They sing the altered fifth across the bar line and name the destination thirds — F and E♭ — before naming the chords.',
    ],
    compose: 'Write two cadences in another key where an altered fifth of V becomes the third of the next chord. One destination minor, one minor seventh.',
    keys: [
      { notes: ['B', 'D♯', 'F', 'A'], label: 'B7(♭5)', caption: 'D♯ is the altered fifth. It wants D.' },
      { notes: ['D', 'F', 'A', 'C'], label: 'Dm7', caption: 'F stayed. D♯ became D, the third.' },
      { notes: ['G', 'B', 'D♯', 'F'], label: 'G7(♯5)', caption: 'D♯ is also E♭. The ear can arrive early.' },
      { notes: ['C', 'E♭', 'G'], label: 'Cm', caption: 'The black key is now the third of home.' },
    ],
    listen: 'Gryce, Up In Quincy’s Room, A-section cadences. Keyboard maps are pitch classes; the octave voicings in the paper are realizations.',
    artistHref: '#/jazz/artist/gryce',
  },
  {
    id: 'gryce-pair',
    page: 43,
    part: 'Paired score study',
    title: 'Move the pair, choose the landing',
    claim: 'Gryce changes the expected destination of a ii–V. Jones and Farmer move a different pair down a whole tone. Try both exits on the studio chorus.',
    hear: [
      'Gryce bridge 21–24: A♭m7 D♭9 | E♭m7 A♭7 | D♭m7 G♭7 | Bm7 E7. A♭m7 → D♭9 suggests G♭. The next downbeat is E♭m7 instead.',
      'Stop on A♭7. Supply D♭maj7, then take Gryce’s D♭m7. Sing F on the first arrival and F♭ on the second.',
    ],
    play: [
      'Jones–Farmer: B♭m6 → C7, then A♭m6 → B♭7. Sing either falling line through both bars.',
      'On Gmaj9 | D/F♯ | Aadd9 | E9: Gryce-inspired exit E9 then Am7 → D7, then Gm7 → C7. Jones–Farmer-inspired: E9 then Gm6 → A7, then Fm6 → G7. Same melody rhythm. Where does the singer re-enter?',
    ],
    compose: 'Write two eight-bar endings of the studio chorus. One denies the expected major tonic of a ii–V. One transposes a two-chord pair. Mark the downbeat you would bring a singer back in.',
    keys: [
      { notes: ['D♭', 'F', 'A♭', 'C'], label: 'Expected D♭maj7', caption: 'The door Gryce does not take.' },
      { notes: ['D♭', 'F♭', 'A♭', 'C♭'], label: 'Written D♭m7', caption: 'Third and seventh both lowered. Another ii–V begins.' },
    ],
    listen: 'Gryce, bridge of Up In Quincy’s Room. Jones and Farmer, Work of Art, the pair that drops a whole tone.',
    artistHref: '#/jazz/artist/gryce',
  },
  {
    id: 'two-ways',
    page: 44,
    part: 'Original study',
    title: 'Two ways to hold a note',
    claim: 'An original four-bar piano study. In bar 2 the answer moves down a semitone. In bar 4 the answer lands on the same piano key. Moderate, quarter = 94.',
    hear: [
      'Sing E♯–E across bars 1–2, then E♯–F across bars 3–4.',
      'First change: the major third of C♯7(♭5) falls to the root of Em7. Second: the raised fifth of A7 becomes the minor third of Dm6.',
    ],
    play: [
      'Rearticulate F in bar 4 as written. On the repeat, hold it across the bar line and compare the two endings.',
      'Light left hand. Steady four. The two-beat high note in each odd bar asks the same question.',
    ],
    compose:
      'Arrange eight bars: extend the study with a four-bar answer. Keep the initial eighth rest. Move the left-hand dyad to the “and” of two, then to beat three. Then compose an independent miniature in another minor key: two-bar bass, three-note melody, eight of A and eight of B. Give the opening of B two ii–V pairs with different destinations. Bring A back once. Let the bass introduce a two-bar coda. Mark a note that stays put while its chord function changes.',
    keys: [
      { notes: ['C♯', 'E♯', 'G', 'B'], label: 'C♯7(♭5)', caption: 'E♯ is F on the keyboard. Spell it as the third of C♯.' },
      { notes: ['E', 'G', 'B', 'D'], label: 'Em7', caption: 'E♯ fell to E, now the root.' },
    ],
  },
]

export const JURY = {
  title: 'Can you write it alone?',
  claim: 'One arrangement and one original composition. If independence scores 2 or below, retest with a fresh motif.',
  tasks: [
    {
      title: 'Arrange sixteen bars',
      body: 'Write out the four-bar starting point of a familiar tune. Arrange sixteen bars. Mark one feature kept in A and two changed in B. Identify the source passage and your corresponding measures.',
    },
    {
      title: 'Compose twenty-four to thirty-two bars',
      body: 'Close the model. Sing and record a new two-bar motif. Write A, then begin B on A’s last note. Change one note or beat in the returning A. Mark the harmonic arrival and the end of the melodic phrase separately.',
    },
  ],
  areas: [
    { id: 'score', title: 'Score reading', body: 'Identify the edition and demonstrate the feature in a specific passage.' },
    { id: 'arr', title: 'Arrangement', body: 'Play the original and its revision so a listener can hear what you kept.' },
    { id: 'motif', title: 'Motif and form', body: 'Transform the new motif at least twice and prepare a chorus entrance.' },
    { id: 'voices', title: 'Voices and touch', body: 'Sing the bass, inner voice and melody, then balance them at the keyboard.' },
    { id: 'indep', title: 'Independence', body: 'Demonstrate the operation with a new motif in a new key and explain a pitch choice.' },
  ],
  scale: [
    '0 — no demonstration',
    '1 — reproducing the model',
    '2 — supported application',
    '3 — independent application',
    '4 — demonstrating the effect of an alternative',
  ],
}

export const MONK_INDEX_NOTE =
  'Seventy titles live in the published Hal Leonard Thelonious Monk Fake Book, C Edition. This volume studies five heads: Blue Monk; Straight, No Chaser; Misterioso; Well You Needn’t; Epistrophy. Buy that book. The pages here are operations, not lead sheets.'

export const PARTS = [
  'Start at the keyboard',
  'Monk studies',
  'Comparative listening',
  'Shared chorus',
  'Artist workshops',
  'Independent miniature',
  'Paired score study',
  'Original study',
] as const

export function lessonsByPart(part: string): VolLesson[] {
  return LESSONS.filter((l) => l.part === part)
}
