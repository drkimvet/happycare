import { JURY, MONK_INDEX_NOTE, VOLUME } from '../data/volume1'

export function JazzJury() {
  return (
    <article>
      <p className="kicker">
        {VOLUME.studio} · Studio jury · p. 29
      </p>
      <h1>{JURY.title}</h1>
      <p className="lede">{JURY.claim}</p>
      {JURY.tasks.map((t) => (
        <div className="card" key={t.title}>
          <h2>{t.title}</h2>
          <p>{t.body}</p>
        </div>
      ))}
      <div className="card">
        <h2>Five areas, 0–4</h2>
        <ol className="steps">
          {JURY.areas.map((a) => (
            <li key={a.id}>
              <strong>{a.title}.</strong> {a.body}
            </li>
          ))}
        </ol>
        <p className="muted">{JURY.scale.join(' · ')}</p>
        <p>
          Name one clear measure to keep and one to revise. Record both takes. If independence is 2
          or below, retest with a fresh motif in a new key.
        </p>
      </div>
      <div className="card">
        <h2>Monk repertoire</h2>
        <p>{MONK_INDEX_NOTE}</p>
      </div>
      <div className="row">
        <a className="btn ghost" href="#/jazz/v/work-of-art">
          ← p. 28
        </a>
        <a className="btn ghost" href="#/jazz/atlas">
          Atlas →
        </a>
        <a className="btn" href="#/jazz/compose">
          Song lab
        </a>
      </div>
    </article>
  )
}
