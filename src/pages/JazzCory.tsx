import { ChordBars, Keyboard } from '../components/Keyboard'
import {
  CORY_CHORUS_DOOR,
  CORY_D69_TONES,
  CORY_DEVICES,
  CORY_LEXICON,
  CORY_MELODY,
  CORY_META,
  CORY_PAGES,
  CORY_QUESTIONS,
  CORY_SECTIONS,
  CORY_VOICINGS,
} from '../data/coryBallad'

function jump(id: string) {
  document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

export function JazzCory({ mode }: { mode?: 'print' }) {
  if (mode === 'print') {
    return (
      <article className="score-print">
        <p className="kicker">
          {CORY_META.student} · {CORY_META.title} · {CORY_META.key} · {CORY_META.meter} · 72 bars
        </p>
        <h1>Three-page chart</h1>
        <p className="note">Original student changes. Studio analysis lives on the lesson page. Do not add chords.</p>
        {CORY_PAGES.map((p) => (
          <ScorePage key={p.n} n={p.n} label={p.label} />
        ))}
        <div className="row no-print">
          <button className="btn" type="button" onClick={() => window.print()}>
            Print three pages
          </button>
          <a className="btn ghost" href="#/jazz/cory">
            Back to the lesson
          </a>
        </div>
      </article>
    )
  }

  return (
    <article>
      <p className="kicker">Volume I · studio chorus in full · age 17</p>
      <h1>
        {CORY_META.student} — {CORY_META.title}
      </h1>
      <p className="lede">
        Seventy-two bars in D major. Jazz-ballad and pop form. Romantic color. The piece is already enough: do not add
        chords. Make the ones you wrote speak.
      </p>
      <p>
        Volume I uses bars 17–20 — Gmaj9 | D/F♯ | Aadd9 | E9 — as the shared chorus for thirteen artist workshops. Gm6
        at bar 21 is the next door. Work the four bars first, then come back here for voicing and melody.
      </p>
      <p>
        Key {CORY_META.key}. {CORY_META.meter}. {CORY_META.pages} pages. Form {CORY_META.form}. Language:{' '}
        {CORY_META.language.toLowerCase()}.
      </p>
      <div className="row no-print">
        <a className="btn ghost" href="#/jazz/v/chorus">
          Four bars, thirteen choices
        </a>
        <a className="btn" href="#/jazz/cory/print">
          Three-page chart
        </a>
        <button className="btn ghost" type="button" onClick={() => jump('score')}>
          Score
        </button>
        <button className="btn ghost" type="button" onClick={() => jump('voicings')}>
          Voicings
        </button>
        <button className="btn ghost" type="button" onClick={() => jump('melody')}>
          Melody
        </button>
      </div>

      <div className="card">
        <h2>Form</h2>
        <p className="note">Tap a letter to jump. Each block is eight bars.</p>
        <div className="form-map">
          {CORY_SECTIONS.map((s) => (
            <button type="button" className="form-cell" key={s.id} onClick={() => jump(s.id)}>
              <span className="kicker">
                {s.letter} · p.{s.page}
              </span>
              <strong>{s.name}</strong>
              <span className="note">
                mm. {s.start}–{s.end}
              </span>
            </button>
          ))}
        </div>
      </div>

      <div id="score">
        <h2>The three-page chart</h2>
        <p className="note">
          72 bars, eight per system. Print this as a bag copy:{' '}
          <a href="#/jazz/cory/print">three-page chart</a>.
        </p>
        {CORY_PAGES.map((p) => (
          <ScorePage key={p.n} n={p.n} label={p.label} />
        ))}
      </div>

      <div id="gm6">
        <h2>Teach this first: Gm6</h2>
        <p>
          In D major the diatonic IV is G major. Borrow iv from the parallel minor (D minor) and you have G minor. Add
          the sixth: <strong>Gm6</strong>. It is not jewelry. It is the thesis. It appears at mm.{' '}
          {CORY_META.gm6.join(', ')} — seven times. A one-bar color would be a souvenir. Seven statements is unity.
        </p>
        <div className="grid-2">
          <Keyboard
            highlight={['G', 'B', 'D', 'F♯']}
            label="Gmaj7 — diatonic IVmaj7"
            caption="G–B–D–F♯. The porch light of D major."
          />
          <Keyboard
            highlight={['G', 'B♭', 'D', 'E']}
            label="Gm6 — borrowed iv(add6)"
            caption="G–B♭–D–E. B♭ is the borrowed pitch. E is the sixth — it is also the root of Eø7."
          />
        </div>
        <p>
          Same four pitch classes, two names. <strong>Gm6 = Em7♭5/G = Eø7/G</strong>. The half-diminished seventh you
          already studied is inside this ballad. Root and function change; the keys do not.
        </p>
        <div className="grid-2">
          <Keyboard
            highlight={['G', 'B♭', 'D', 'E']}
            label="Gm6 from G"
            caption="Bass G: subdominant color from D minor."
          />
          <Keyboard
            highlight={['E', 'G', 'B♭', 'D']}
            label="Eø7 (Em7♭5) from E"
            caption="Bass E: iiø of D. Identical keys, other sentence."
          />
        </div>
        <p>
          <a href="#/jazz/grammar/modal-interchange">Grammar 5 — modal interchange</a>
          {' · '}
          <a href="#/jazz/grammar/secondary">Grammar 6 — secondary / diminished</a>
        </p>
      </div>

      <div className="card">
        <h2>Lexicon in D major</h2>
        <p className="note">
          E11 is listed with its theoretical third (G♯). In jazz voicings that third is often omitted so the 11th does
          not grind.
        </p>
        <table className="table">
          <thead>
            <tr>
              <th>Chord</th>
              <th>Tones</th>
              <th>In D</th>
            </tr>
          </thead>
          <tbody>
            {CORY_LEXICON.map((c) => (
              <tr key={c.chord}>
                <td>
                  <strong>{c.chord}</strong>
                </td>
                <td>{c.tones}</td>
                <td>{c.roman}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <h2>Page 1</h2>
      {CORY_SECTIONS.filter((s) => s.page === 1).map((s) => (
        <SectionBlock key={s.id} s={s} />
      ))}

      <Keyboard
        highlight={['E', 'G', 'B', 'C♯', 'F♯']}
        label="Em6/9 — all five tones live in D major (m. 12)"
        caption="E G B C♯ F♯. A dense symbol is not a foreign chord. Complexity is not the same as chromaticism."
      />
      <Keyboard
        highlight={['D♯', 'F♯', 'A', 'C']}
        label="D♯°7 — vii°7/ii (m. 1)"
        caption="Points at Em7. The root line D–D♯–E is the climb. Tension is the staircase, not the crash. If the climb feels like escape, read The climb that steals the breath."
      />
      <Keyboard
        highlight={['E', 'A', 'D', 'F♯', 'B']}
        label="E11 without the third (m. 6)"
        caption="E–A–D–F♯–B. G♯ omitted. Could resolve to A. Here it walks into F♯m7 — deceptive, on purpose."
      />

      <h2>The chorus sentence — mm. 20–22</h2>
      <p>
        Secondary dominant, then borrowed iv, then tonic in first inversion. Complexity is not the point. The
        relationship is.
      </p>
      <Keyboard highlight={['E', 'G♯', 'B', 'D', 'F♯']} label="m. 20  E9  — V9/V" caption="G♯ and B are the moving teeth." />
      <Keyboard highlight={['G', 'B♭', 'D', 'E']} label="m. 21  Gm6  — iv(add6)" caption="G♯ fell to G. B fell to B♭. D stayed." />
      <Keyboard
        highlight={['F♯', 'A', 'D']}
        label="m. 22  D/F♯  — I⁶"
        caption="G fell to F♯. B♭ fell to A. D still the common tone. Bass F♯ sings the third."
      />
      <div className="card">
        <h3>Possible three-voice leading (voicing not yet on the chart)</h3>
        <table className="table voice-lead">
          <thead>
            <tr>
              <th></th>
              <th>E9</th>
              <th>Gm6</th>
              <th>D/F♯</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Upper</td>
              <td>G♯</td>
              <td>G</td>
              <td>F♯</td>
            </tr>
            <tr>
              <td>Inner</td>
              <td>B</td>
              <td>B♭</td>
              <td>A</td>
            </tr>
            <tr>
              <td>Common</td>
              <td>D</td>
              <td>D</td>
              <td>D</td>
            </tr>
            <tr>
              <td>Bass</td>
              <td>E</td>
              <td>G</td>
              <td>F♯</td>
            </tr>
          </tbody>
        </table>
        <p className="note">Write this in closed position on the piano. Then write it open. Same letters, other costume.</p>
      </div>

      <h2>Page 2</h2>
      {CORY_SECTIONS.filter((s) => s.page === 2).map((s) => (
        <SectionBlock key={s.id} s={s} />
      ))}

      <h2>Page 3</h2>
      {CORY_SECTIONS.filter((s) => s.page === 3).map((s) => (
        <SectionBlock key={s.id} s={s} />
      ))}

      <div className="card">
        <h3>The last chord of the chorus is the door</h3>
        <table className="table">
          <thead>
            <tr>
              <th>Where</th>
              <th>Chord</th>
              <th>Function</th>
              <th>What it does</th>
            </tr>
          </thead>
          <tbody>
            {CORY_CHORUS_DOOR.map((r) => (
              <tr key={r.where}>
                <td>{r.where}</td>
                <td>{r.chord}</td>
                <td>{r.roman}</td>
                <td>{r.next}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <Keyboard
        highlight={['B', 'D♯', 'F♯', 'A']}
        label="m. 64  B7 — V7/ii"
        caption="D♯ wants E. That is how a repeated chorus becomes a coda without a new tune."
      />
      <Keyboard
        highlight={['F♯', 'A', 'C♯', 'E']}
        label="m. 69  F♯m7"
        caption="iii7. The next step is not Em7 yet — a passing °7 sits on F."
      />
      <Keyboard
        highlight={['F', 'A♭', 'B', 'D']}
        label="m. 69  F°7 (F–A♭–C♭–E𝄫)"
        caption="C♭ = B, E𝄫 = D. Roots F♯ → F → E. Chromatic passing, then the ii–V."
      />
      <Keyboard
        highlight={['D', 'F♯', 'A', 'B', 'E']}
        label="mm. 71–72  D6/9, fermata"
        caption="No C♯. 6 and 9 (B, E) leave the door open. A maj7 would click shut."
      />
      <div className="card">
        <h3>Why D6/9, not Dmaj7</h3>
        <table className="table">
          <thead>
            <tr>
              <th>Tone</th>
              <th>Role</th>
            </tr>
          </thead>
          <tbody>
            {CORY_D69_TONES.map((t) => (
              <tr key={t.tone}>
                <td>
                  <strong>{t.tone}</strong>
                </td>
                <td>{t.role}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div id="voicings">
        <h2>Studio voicings — connect what you wrote</h2>
        <p>
          The student chart does not specify voicings. These are studio sketches so Cory can hear the inner voices. They
          are not his unpublished arrangement. Play them. Then write his own. Same letters, other costume.
        </p>
        {CORY_VOICINGS.map((v) => (
          <VoicingBlock key={v.id} v={v} />
        ))}
      </div>

      <div id="melody" className="card">
        <h2>Melody lab — the piece is not finished</h2>
        <p>{CORY_MELODY.claim}</p>
        <ol className="steps">
          {CORY_MELODY.rules.map((line) => (
            <li key={line}>{line}</li>
          ))}
        </ol>
        <p className="quote">B♭ belongs to Gm6. If it shows up on Gmaj7, you mixed costumes.</p>
      </div>

      <div className="card">
        <h2>What the chart already contains</h2>
        <table className="table">
          <thead>
            <tr>
              <th>Device</th>
              <th>In this piece</th>
            </tr>
          </thead>
          <tbody>
            {CORY_DEVICES.map((d) => (
              <tr key={d.name}>
                <td>
                  <strong>{d.name}</strong>
                </td>
                <td>{d.example}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="card">
        <h2>Cory — four questions, every chord</h2>
        <p>
          Boulanger’s active attention: a beginner’s exercise gets the same seriousness as a symphony.{' '}
          <a href="#/method">The desk</a>. Do not memorize the symbols. Answer these out loud at the piano.
        </p>
        <ol className="steps">
          {CORY_QUESTIONS.map((q) => (
            <li key={q}>{q}</li>
          ))}
        </ol>
        <p className="quote">
          The harmony is college-level jazz grammar used with taste. The chart is still only changes. Melody, real
          voicings, rhythm, and motive will decide whether this is a complete piece. Next lesson: connect what you
          already wrote. Do not pile on more chords.
        </p>
      </div>

      <div className="card">
        <h2>Next studio hour</h2>
        <ol className="steps">
          <li>Write a 4–8 note melody cell for Verse 1. Repeat it on the pre-chorus with one break.</li>
          <li>Voice mm. 20–22 in four parts. Show the two falling half steps and the held D.</li>
          <li>On the repeated pre-chorus and chorus, change only touch and register — not the changes.</li>
          <li>Bridge: new melody or old melody an octave away. No extra alterations.</li>
          <li>Coda: play F♯m7–F°7–Em7–A7–D6/9 until the descent is a sentence, not a trick.</li>
          <li>
            The climb only: stretto the D–D♯–E–F♯–G rise so it steals air — then let the rest of the ballad breathe.{' '}
            <a href="#/piano/breath">The climb that steals the breath</a>.
          </li>
        </ol>
      </div>

      <p className="no-print">
        <button className="btn" type="button" onClick={() => window.print()}>
          Print the lesson
        </button>
      </p>
      <div className="row">
        <a className="btn ghost" href="#/jazz">
          Contents
        </a>
        <a className="btn ghost" href="#/jazz/compose">
          Compose lab
        </a>
        <a className="btn ghost" href="#/jazz/grammar/modal-interchange">
          Grammar 5
        </a>
        <a className="btn ghost" href="#/method">
          Method
        </a>
        <a className="btn ghost" href="#/piano/breath">
          Climb
        </a>
      </div>
    </article>
  )
}

function ScorePage({ n, label }: { n: number; label: string }) {
  return (
    <div className="score-page">
      <p className="kicker">
        Page {n} of 3 · mm.{' '}
        {CORY_PAGES[n - 1].start}–{CORY_PAGES[n - 1].end}
      </p>
      <h2>{label}</h2>
      {CORY_SECTIONS.filter((s) => s.page === n).map((s) => (
        <ChordBars key={s.id} title={`${s.letter} · ${s.name}`} bars={s.bars} start={s.start} />
      ))}
    </div>
  )
}

function VoicingBlock({ v }: { v: (typeof CORY_VOICINGS)[number] }) {
  return (
    <div className="card">
      <h3>{v.title}</h3>
      <p>{v.why}</p>
      <table className="table voice-lead">
        <thead>
          <tr>
            <th>mm.</th>
            <th>Chord</th>
            <th>LH</th>
            <th>RH</th>
            <th>What moves</th>
          </tr>
        </thead>
        <tbody>
          {v.cols.map((c) => (
            <tr key={c.mm}>
              <td>{c.mm}</td>
              <td>{c.chord}</td>
              <td>{c.lh}</td>
              <td>{c.rh}</td>
              <td className="note">{c.move}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

function SectionBlock({ s }: { s: (typeof CORY_SECTIONS)[number] }) {
  return (
    <div id={s.id} className="card">
      <p className="kicker">
        {s.letter} · {s.name} · page {s.page} · mm. {s.start}–{s.end}
      </p>
      <ChordBars bars={s.bars} start={s.start} />
      <table className="table">
        <thead>
          <tr>
            <th>mm.</th>
            <th>Chord</th>
            <th>Analysis</th>
          </tr>
        </thead>
        <tbody>
          {s.rows.map((r) => (
            <tr key={r.mm}>
              <td>{r.mm}</td>
              <td>{r.chord}</td>
              <td>{r.roman}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <p>{s.teach}</p>
    </div>
  )
}
