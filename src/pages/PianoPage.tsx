import { PIANO_BUY, PIANO_LINEAGE, PIANO_PATH } from '../data/piano'

export function PianoPage() {
  return (
    <article>
      <p className="kicker">Keyboard desk</p>
      <h1>Piano</h1>
      <p className="lede">{PIANO_LINEAGE.lineage}</p>
      <p>{PIANO_LINEAGE.names}</p>
      <p className="quote">{PIANO_LINEAGE.delay}</p>
      <p>
        Keyboard harmony and chorales live on <a href="#/method">the Boulanger desk</a> — same bench, another law:
        sing it, then play it.
      </p>
      <div className="card">
        <h2>The climb that steals the breath</h2>
        <p>
          A rising scale is usually escape. Breathlessness is the opposite contract: stretto, density, delayed
          resolution — not crescendo alone.
        </p>
        <a className="btn" href="#/piano/breath">
          Open the climb
        </a>
      </div>
      {PIANO_PATH.map((b) => (
        <section className="card" key={b.n}>
          <p className="kicker">Block {b.n}</p>
          <h2>{b.title}</h2>
          <ol className="steps">
            {b.how.map((line) => (
              <li key={line}>{line}</li>
            ))}
          </ol>
        </section>
      ))}
      <div className="card">
        <h2>Buy</h2>
        <ul className="plain">
          {PIANO_BUY.map((b) => (
            <li key={b.title}>
              <strong>{b.title}.</strong> {b.why}
            </li>
          ))}
        </ul>
      </div>
    </article>
  )
}
