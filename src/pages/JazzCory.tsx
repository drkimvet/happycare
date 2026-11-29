import { ChordBars, Keyboard } from '../components/Keyboard'
import {
  CORY_DEVICES,
  CORY_LEXICON,
  CORY_META,
  CORY_QUESTIONS,
  CORY_SECTIONS,
} from '../data/coryBallad'

function jump(id: string) {
  document.getElementById(id)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

export function JazzCory() {
  return (
    <article>
      <p className="kicker">Part IV · student case study · age 17</p>
      <h1>
        {CORY_META.student} — {CORY_META.title}
      </h1>
      <p className="lede">
        Seventy-two bars in D major. Jazz-ballad and pop form. Romantic color. The piece is already enough: do not add
        chords. Make the ones you wrote speak.
      </p>
      <p>
        Key {CORY_META.key}. {CORY_META.meter}. {CORY_META.pages} pages. Form {CORY_META.form}. Language:{' '}
        {CORY_META.language.toLowerCase()}.
      </p>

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
        highlight={['D♯', 'F♯', 'A', 'C']}
        label="D♯°7 — vii°7/ii (m. 1)"
        caption="Points at Em7. The root line D–D♯–E is the climb. Tension is the staircase, not the crash."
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
      </div>
    </article>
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
