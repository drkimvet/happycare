import { ChordBars, Keyboard } from '../components/Keyboard'
import { ARTISTS } from '../data/jazzArtists'

export function JazzArtist({ id }: { id: string }) {
  const a = ARTISTS.find((x) => x.id === id)
  if (!a) {
    return (
      <article>
        <h1>Missing artist</h1>
        <p>
          <a href="#/jazz">Back to Artist Harmony</a>
        </p>
      </article>
    )
  }
  const i = ARTISTS.findIndex((x) => x.id === id)
  const prev = ARTISTS[i - 1]
  const next = ARTISTS[i + 1]
  return (
    <article>
      <p className="kicker">{a.role}</p>
      <h1>{a.name}</h1>
      <p className="lede">{a.thesis}</p>
      <p>{a.lineage}</p>
      <div className="card">
        <h2>Signature devices</h2>
        <ul className="plain">
          {a.devices.map((d) => (
            <li key={d.name}>
              <strong>{d.name}.</strong> {d.what}
            </li>
          ))}
        </ul>
      </div>
      <Keyboard highlight={a.keys.notes} label={a.keys.label} caption={a.keys.caption} />
      {a.role.startsWith('Stand') ? (
        <p className="quote">The licensed paper stays on the stand. The etude below is original. If it sounds like the photograph, rewrite.</p>
      ) : null}
      <div className="card">
        <h2>Listen (buy the record)</h2>
        <ul className="plain">
          {a.listen.map((l) => (
            <li key={l.title}>
              <strong>{l.title}.</strong> {l.why}
            </li>
          ))}
        </ul>
      </div>
      <ChordBars title={a.skeleton.label} bars={a.skeleton.bars} />
      <div className="card">
        <h2>Angular melody</h2>
        <p>{a.angular.claim}</p>
        <p>
          <strong>Intervals:</strong> {a.angular.intervals}
        </p>
        <p>
          <strong>Studio cell:</strong> {a.angular.cell}
        </p>
        <p className="quote">{a.angular.write}</p>
      </div>
      <div className="card">
        <h2>{a.etude.title}</h2>
        <p className="note">{a.etude.feel}</p>
        <ChordBars bars={a.etude.bars} />
      </div>
      <div className="card">
        <h2>Compose</h2>
        <p>{a.compose}</p>
        <h2>Arrange</h2>
        <p>{a.arrange}</p>
      </div>
      <div className="row">
        <a className="btn ghost" href="#/jazz">
          Contents
        </a>
        {prev ? (
          <a className="btn ghost" href={`#/jazz/artist/${prev.id}`}>
            ← {prev.name.split(' / ')[0].split(' (')[0]}
          </a>
        ) : null}
        {next ? (
          <a className="btn ghost" href={`#/jazz/artist/${next.id}`}>
            {next.name.split(' / ')[0].split(' (')[0]} →
          </a>
        ) : null}
      </div>
    </article>
  )
}
