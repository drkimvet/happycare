import { Keyboard } from '../components/Keyboard'
import { ATLAS, ATLAS_GROUPS, ATLAS_KEYS } from '../data/harmonyAtlas'
import { VOLUME } from '../data/volume1'

export function JazzAtlas() {
  return (
    <article>
      <p className="kicker">
        {VOLUME.studio} · Harmony atlas · pp. 30–39
      </p>
      <h1>50 jazz and cabaret chord progressions</h1>
      <p className="lede">
        C major or C minor as home. Each arrow is a chord change. Sing the bass first. Choose one
        upper voice to follow. These are teaching cadences, not songs.
      </p>
      {ATLAS_GROUPS.map((g) => (
        <section key={g.id} className="card">
          <h2>
            {String(g.from).padStart(2, '0')}–{String(g.to).padStart(2, '0')} / {g.title}
          </h2>
          <ol className="atlas-list">
            {ATLAS.filter((a) => a.n >= g.from && a.n <= g.to).map((a) => (
              <li key={a.n}>
                <strong>
                  {String(a.n).padStart(2, '0')}. {a.title}.
                </strong>{' '}
                {a.symbols}
                <span className="muted"> {a.hear}</span>
              </li>
            ))}
          </ol>
          {ATLAS.filter((a) => a.n >= g.from && a.n <= g.to && ATLAS_KEYS[a.n]).map((a) => {
            const k = ATLAS_KEYS[a.n]
            return <Keyboard key={a.n} highlight={k.notes} label={`${String(a.n).padStart(2, '0')} · ${k.label}`} caption={k.caption} />
          })}
        </section>
      ))}
      <p>
        After you can sing any five of these with one moving voice, return to the{' '}
        <a href="#/jazz/v/chorus">shared chorus</a> and steal only the operation you need.
      </p>
      <div className="row">
        <a className="btn ghost" href="#/jazz/jury">
          ← Jury
        </a>
        <a className="btn" href="#/jazz/v/gryce-bass">
          Gryce p. 41 →
        </a>
      </div>
    </article>
  )
}
