import { ChordBars, Keyboard, StrettoMap } from '../components/Keyboard'
import {
  BREATH,
  CORY_CLIMB,
  DONT,
  ETUDE,
  EXPERIMENTS,
  FOUR_PLAYS,
  KINDS,
  STRETTO_MAPS,
  TOOLS,
  WHY_ASCENT,
} from '../data/breathAscent'

export function PianoBreath() {
  return (
    <article>
      <p className="kicker">{BREATH.kicker}</p>
      <h1>{BREATH.title}</h1>
      <p className="lede">{BREATH.thesis}</p>
      <p>{BREATH.choice}</p>

      <Keyboard
        highlight={['C', 'D', 'E', 'F', 'G', 'A', 'B']}
        label="The shape — C major, two octaves in the mind (C4 to C6)"
        caption="Fixed-do: Do Re Mi Fa Sol La Ti Do. Height is not the meaning. What happens to the air around it is the meaning."
      />

      <div className="card">
        <h2>Why a rising scale can choke</h2>
        <p className="note">Ordinary ascent promises escape. Reverse the contract.</p>
        <ul className="plain">
          {WHY_ASCENT.map((w) => (
            <li key={w.name}>
              <strong>{w.name}.</strong> {w.what}
            </li>
          ))}
        </ul>
      </div>

      <div className="card">
        <h2>Four ways to play the climb</h2>
        <ol className="steps">
          {FOUR_PLAYS.map((p) => (
            <li key={p.n}>
              <strong>{p.title}.</strong> {p.what}
            </li>
          ))}
        </ol>
      </div>

      <h2>Four different suffocations — pick one, or layer two on purpose</h2>
      {KINDS.map((k) => (
        <div className="card" key={k.id} id={k.id}>
          <p className="kicker">{k.id}</p>
          <h3>{k.name}</h3>
          <p>
            <strong>Feel.</strong> {k.feel}
          </p>
          <p>
            <strong>Sound.</strong> {k.sound}
          </p>
        </div>
      ))}

      <div className="card">
        <h2>Three tools that are not the same word</h2>
        <table className="table">
          <thead>
            <tr>
              <th>Technique</th>
              <th>Musical effect</th>
              <th>Breath</th>
            </tr>
          </thead>
          <tbody>
            {TOOLS.map((t) => (
              <tr key={t.name}>
                <td>
                  <strong>{t.name}</strong>
                </td>
                <td>{t.effect}</td>
                <td>{t.breath}</td>
              </tr>
            ))}
          </tbody>
        </table>
        <p className="quote">
          Stretto is a second voice entering before the first has finished the subject. Faster notes are not stretto.
          Louder notes are not stretto.
        </p>
      </div>

      <h2>Recommended design: stretto + packing + delayed resolution</h2>
      <p>
        Right hand climbs. Left hand imitates the same figure before the right hand is done. Then the gap shrinks.
        Harmony does not cadence at the top. Pedal leaves residue. That is panic inside a room with no door.
      </p>
      {STRETTO_MAPS.map((m) => (
        <StrettoMap key={m.id} title={m.title} caption={m.caption} rows={m.rows} />
      ))}

      <h2>Bench experiments (C major — not a piece, a sensation)</h2>
      {EXPERIMENTS.map((e) => (
        <div className="card" key={e.id}>
          <h3>{e.title}</h3>
          <p className="note">{e.scale}</p>
          <Keyboard highlight={e.notes} label={e.title} />
          <ol className="steps">
            {e.how.map((line) => (
              <li key={line}>{line}</li>
            ))}
          </ol>
        </div>
      ))}

      <ChordBars title={ETUDE.title} bars={ETUDE.bars} start={1} />
      <p className="note">{ETUDE.feel}</p>

      <div className="card">
        <h2>{CORY_CLIMB.title}</h2>
        <p>{CORY_CLIMB.what}</p>
        <Keyboard
          highlight={['D', 'D♯', 'E', 'F♯', 'G']}
          label="mm. 1–4 roots — failed escape into Gm6"
          caption="D–D♯–E–F♯–G. If this feels like sunrise, play it again until it does not. Then stretto it."
        />
        <ol className="steps">
          {CORY_CLIMB.do.map((line) => (
            <li key={line}>{line}</li>
          ))}
        </ol>
        <p>
          Chart and voicings: <a href="#/jazz/cory">Cory — Ballad in D</a>. The ballad also needs rooms with air. Choke
          the climb. Do not choke the whole song.
        </p>
      </div>

      <div className="card">
        <h2>Do not</h2>
        <ul className="plain">
          {DONT.map((d) => (
            <li key={d}>{d}</li>
          ))}
        </ul>
      </div>

      <div className="card">
        <h2>Boulanger at this bench</h2>
        <p>
          Why this delay. Where the tension refuses to resolve. How the left hand steals the right hand’s air. What
          feeling the harmony makes — panic, pressure, weep, or no-exit. If you cannot name which, you are decorating.{' '}
          <a href="#/method">The desk</a>.
        </p>
      </div>

      <p className="no-print">
        <button className="btn" type="button" onClick={() => window.print()}>
          Print the climb
        </button>
      </p>
      <div className="row">
        <a className="btn ghost" href="#/piano">
          Piano
        </a>
        <a className="btn ghost" href="#/jazz/cory">
          Cory
        </a>
        <a className="btn ghost" href="#/method">
          Method
        </a>
      </div>
    </article>
  )
}
