import { Keyboard } from '../components/Keyboard'
import {
  BOTTLENECKS,
  BOULANGER,
  CORY_WEEK,
  OTHER_DESKS,
  PILLARS,
  QUESTIONS,
  SALON,
} from '../data/boulanger'

export function StudioMethod() {
  return (
    <article>
      <p className="kicker">{BOULANGER.kicker}</p>
      <h1>{BOULANGER.title}</h1>
      <p className="lede">{BOULANGER.thesis}</p>
      <p>{BOULANGER.piazzolla}</p>
      <p className="note">{BOULANGER.address}</p>

      <div className="card">
        <h2>This studio</h2>
        <p>
          Violin, piano, jazz harmony. Students from beginners to a 17-year-old writing a 72-bar ballad. The method is
          one desk: Boulanger for craft and voice, DeLay for the question, Wolpe–Friedman for contact. We do not
          impersonate 36 rue Ballu. We keep the law.
        </p>
        <div className="row">
          <a className="btn" href="#/jazz/cory">
            Cory’s ballad
          </a>
          <a className="btn ghost" href="#/practice">
            Tuner & drone
          </a>
          <a className="btn ghost" href="#/piano">
            Piano desk
          </a>
        </div>
      </div>

      {PILLARS.map((p) => (
        <section key={p.id} id={p.id} className="card">
          <p className="kicker">
            Pillar {p.n} / {PILLARS.length}
          </p>
          <h2>{p.title}</h2>
          <p>{p.claim}</p>
          {p.keys.map((k) => (
            <Keyboard key={k.label} highlight={k.notes} label={k.label} caption={k.caption} />
          ))}
          <ol className="steps">
            {p.how.map((line) => (
              <li key={line}>{line}</li>
            ))}
          </ol>
          <p>
            <strong>This week.</strong> {p.drill}
          </p>
        </section>
      ))}

      <div className="card">
        <h2>The four questions — no autopilot</h2>
        <p>A beginner’s Gm6 gets the same questions as a symphony. Reciting the analysis page is not an answer.</p>
        <ol className="steps">
          {QUESTIONS.map((q) => (
            <li key={q}>{q}</li>
          ))}
        </ol>
        <p className="quote">I cannot give you talent. I can give you the tools to use it.</p>
        <p className="note">The tools, here: solfège, keyboard harmony, Bach at the score, one honest sentence a week.</p>
      </div>

      <div className="card">
        <h2>Spot the real bottleneck</h2>
        <p className="note">Assign to the root. A denser chart will not fix a closed ear, and a fugue will not fix shame about a ballad.</p>
        {BOTTLENECKS.map((b) => (
          <div key={b.id} className="bottleneck">
            <h3>{b.name}</h3>
            <p>
              <strong>Signs.</strong> {b.signs}
            </p>
            <p>
              <strong>Assign.</strong> {b.assign}
            </p>
          </div>
        ))}
      </div>

      <div className="card">
        <h2>Cory — three hours, this week</h2>
        <p className="note">Age 17. Composer at the piano. Jazz-pop ballad in D. Grammar is already on the page.</p>
        {CORY_WEEK.map((h) => (
          <div key={h.hour}>
            <p className="kicker">{h.hour}</p>
            <h3>{h.title}</h3>
            <ol className="steps">
              {h.do.map((line) => (
                <li key={line}>{line}</li>
              ))}
            </ol>
          </div>
        ))}
        <p>
          Full chart and keyboards: <a href="#/jazz/cory">Cory — Ballad in D</a>.
        </p>
      </div>

      <div className="card">
        <h2>
          {SALON.title} · {SALON.minutes} minutes
        </h2>
        <p className="note">{SALON.after}</p>
        <table className="table">
          <thead>
            <tr>
              <th>Time</th>
              <th>In the room</th>
            </tr>
          </thead>
          <tbody>
            {SALON.agenda.map((a) => (
              <tr key={a.t}>
                <td>{a.t}</td>
                <td>{a.w}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="card">
        <h2>The other desks</h2>
        {OTHER_DESKS.map((d) => (
          <p key={d.who}>
            <strong>{d.who}.</strong> {d.apply}
          </p>
        ))}
      </div>

      <p className="no-print">
        <button className="btn" type="button" onClick={() => window.print()}>
          Print the desk
        </button>
      </p>
      <div className="row">
        <a className="btn ghost" href="#/">
          Studio
        </a>
        <a className="btn ghost" href="#/jazz/cory">
          Cory
        </a>
        <a className="btn ghost" href="#/jazz/compose">
          Lab
        </a>
      </div>
    </article>
  )
}
