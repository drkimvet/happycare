import { ChordBars, Keyboard } from '../components/Keyboard'
import { GRAMMAR } from '../data/jazzGrammar'

export function JazzGrammar({ id }: { id: string }) {
  const ch = GRAMMAR.find((g) => g.id === id)
  if (!ch) {
    return (
      <article>
        <h1>Missing chapter</h1>
        <p>
          <a href="#/jazz">Back to Artist Harmony</a>
        </p>
      </article>
    )
  }
  const prev = GRAMMAR.find((g) => g.n === ch.n - 1)
  const next = GRAMMAR.find((g) => g.n === ch.n + 1)
  return (
    <article>
      <p className="kicker">
        Grammar {ch.n} / {GRAMMAR.length}
      </p>
      <h1>{ch.title}</h1>
      <p className="lede">{ch.goal}</p>
      {ch.keys.map((k) => (
        <Keyboard key={k.label} highlight={k.notes} label={k.label} caption={k.caption} />
      ))}
      <div className="card">
        <h2>How</h2>
        <ol className="steps">
          {ch.how.map((line) => (
            <li key={line}>{line}</li>
          ))}
        </ol>
      </div>
      <div className="card">
        <h2>This week</h2>
        <p>{ch.drill}</p>
      </div>
      {ch.id === 'forms' ? (
        <ChordBars
          title="Jazz blues floor in C — furniture, not a head"
          bars={[
            ['C7', 'F7', 'C7', 'C7'],
            ['F7', 'F7', 'C7', 'A7'],
            ['D-7', 'G7', 'C7 A7', 'D-7 G7'],
          ]}
        />
      ) : null}
      <div className="row">
        <a className="btn ghost" href="#/jazz">
          Contents
        </a>
        {prev ? (
          <a className="btn ghost" href={`#/jazz/grammar/${prev.id}`}>
            ← {prev.n}
          </a>
        ) : null}
        {next ? (
          <a className="btn ghost" href={`#/jazz/grammar/${next.id}`}>
            {next.n} →
          </a>
        ) : null}
      </div>
    </article>
  )
}
