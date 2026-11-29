export type Bowing = {
  id: string
  name: string
  french: string
  onString: boolean
  family: 'foundation' | 'consonant' | 'off-string' | 'thrown'
  gist: string
  how: string[]
  not: string
  delay: string
}

export const BOWINGS: Bowing[] = [
  {
    id: 'detache',
    name: 'Détaché',
    french: 'separated, not stopped',
    onString: true,
    family: 'foundation',
    gist: 'One bow per note, even speed, no pinch and no gap. The mother stroke. Everything else is a change of start, stop, or contact.',
    how: [
      'Place the hair. Feel the string resist. Then move. Do not bounce to “start.”',
      'Keep the sounding point still. If the tone thins, you are walking toward the fingerboard without knowing it.',
      'The bow is a straight line as seen from above; the arm is a changing set of hinges, not a locked stick.',
      'Listen for a vowel: ah, not t-ah. If you hear a click at each change, you are adding martelé by accident.',
    ],
    not: 'Détaché is not “disconnected.” Galamian: separate bows, no break, no pressure change unless the music asks.',
    delay: 'What is your concept of a completely even bow?',
  },
  {
    id: 'martele',
    name: 'Martelé',
    french: 'hammered',
    onString: true,
    family: 'consonant',
    gist: 'On the string. Pinch, then release into a fast stroke, then stop. There is always a rest between notes. Any bow length, any part of the bow.',
    how: [
      'Before the sound: add weight until the hair bites. You should see the stick dip slightly.',
      'Release the pinch and send the bow. The consonant is only at the attack. The rest of the note is a fast détaché.',
      'Stop the bow with weight, not with a scrape. The next pinch is the next consonant.',
      'Fingers and wrist are springs. A stiff wrist makes a crunch, not a hammer.',
    ],
    not: 'Martelé does not leave the string. If you lift, you have started to invent collé. Martelé can be long; collé cannot pretend to be a whole bow.',
    delay: 'Where, exactly, does the consonant live — and when does it die?',
  },
  {
    id: 'colle',
    name: 'Collé',
    french: 'stuck / glued',
    onString: false,
    family: 'consonant',
    gist: 'From the air. Fingers place, pinch, and lift. Galamian: a pizzicato with the bow. Short. Finger-led. The hinge between martelé and spiccato.',
    how: [
      'Start near the frog. Hover. Place the hair. Pinch lightly but sharply. Sound and lift are almost the same instant.',
      'The fingers do the work: they fold the bow into the string and unfold it off. The arm does not paint a long stroke.',
      'Train it from a tiny on-string martelé (about a thumb’s length of hair). After each note, lift. Shorten the wait until place–pinch–lift is one gesture.',
      'At the frog, collé can stand in for a light martelé at the point when the tempo is too fast for a true hammer.',
    ],
    not: 'Collé is not a short martelé that happens to leave the string. Martelé prepares on the string and stays. Collé arrives from the air and leaves. If the arm draws a stroke, it is not collé.',
    delay: 'Can you make the beginning and the ending of the note the same event?',
  },
  {
    id: 'staccato',
    name: 'Staccato (on-string)',
    french: 'detached, stopped',
    onString: true,
    family: 'consonant',
    gist: 'A chain of stopped notes in one bow direction. Each note is a small martelé; the bow does not lift.',
    how: [
      'One pinch per note. Stop completely. Then pinch again, same direction.',
      'Firm staccato lives in the lower half and the middle; flying staccato is a later, off-string cousin.',
      'The left hand must be early. A late finger turns staccato into a smear.',
    ],
    not: 'Written dots are not automatically off-string. Ask whether the composer wanted a hammer or a bounce.',
    delay: 'What stops the bow — weight, or panic?',
  },
  {
    id: 'spiccato',
    name: 'Spiccato',
    french: 'thrown / bouncing, controlled',
    onString: false,
    family: 'off-string',
    gist: 'A controlled bounce. You throw; the stick’s camber returns the hair. Height and place in the bow set the character.',
    how: [
      'Find the balance point. Drop from a small height. Let the stick rebound. Do not pump every note from the shoulder.',
      'Slower, heavier spiccato is closer to the frog and higher. Faster, lighter spiccato walks toward the middle and gets smaller.',
      'Collé is the slow-motion teacher of spiccato: place, pinch, lift — then let gravity take the place of the lift.',
    ],
    not: 'Spiccato is not a scratchy détaché that happens to bounce. If there is no travel in the air, it is still on-string.',
    delay: 'Who is bouncing — you, or the bow?',
  },
  {
    id: 'sautille',
    name: 'Sautillé',
    french: 'leaping, from the stick',
    onString: false,
    family: 'off-string',
    gist: 'The stick bounces because of speed and a springy hand, not because you throw each note. Usually at the balance point, small, fast.',
    how: [
      'Start with a tiny on-string détaché at the balance point. Add speed until the stick chatters by itself.',
      'The hand is alive; the upper arm is quiet. If the shoulder pulses, you will never find the spring.',
      'Too much hair, too much weight, or too near the frog: it will not leap. Too little: it becomes air.',
    ],
    not: 'Sautillé is not “fast spiccato.” Spiccato is a thrown stroke you time. Sautillé is a stick-resonance you allow.',
    delay: 'What happens if you do less?',
  },
  {
    id: 'ricochet',
    name: 'Ricochet / jeté',
    french: 'thrown, several bounces per throw',
    onString: false,
    family: 'thrown',
    gist: 'One throw, several rebounds. You set the first contact; the remaining notes are the stick talking.',
    how: [
      'Throw from above, usually down-bow, mid-to-upper half. Count the bounces you want before you throw.',
      'More height and less weight: more bounces. Flatten the hair slightly if it skitters.',
      'The left hand is a machine. Uneven fingers destroy an even ricochet.',
    ],
    not: 'Do not “play” each rebound. If you pulse every note, it is spiccato in disguise.',
    delay: 'How few motions can produce those notes?',
  },
  {
    id: 'legato',
    name: 'Legato',
    french: 'bound',
    onString: true,
    family: 'foundation',
    gist: 'Several notes in one bow, one continuous column of air. Changes of string and finger must not punch the line.',
    how: [
      'Plan the bow: how much hair for the last note, not only the first.',
      'String crossings are a vertical hinge in the arm, not a new attack. Keep the sound on.',
      'Portato is legato with a pulse: a swell inside a still-connected bow. It is not martelé.',
    ],
    not: 'A connected bow with a bitten start is martelé pretending to be a line.',
    delay: 'Where does the phrase breathe if the bow never stops?',
  },
]

export const COLLE_VS_MARTELE = {
  title: 'Collé vs martelé',
  rows: [
    { dim: 'Start', martele: 'On the string. Weight first.', colle: 'From the air. Place, then pinch.' },
    { dim: 'Motion', martele: 'Arm draws a stroke of any length.', colle: 'Fingers fold and unfold. Almost no travel.' },
    { dim: 'End', martele: 'Bow stays on the string and stops.', colle: 'Bow leaves the string at once.' },
    { dim: 'Sound', martele: 'Hammered consonant, then a sung vowel.', colle: 'Pizzicato with the bow. Consonant only.' },
    { dim: 'Tempo', martele: 'Needs time to pinch between notes.', colle: 'Replaces martelé when the tempo is too fast.' },
    { dim: 'Job in the lab', martele: 'Clarity, speech, the consonant.', colle: 'Finger control; the bridge into spiccato.' },
  ],
}
