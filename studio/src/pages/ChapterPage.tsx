import { useState } from 'react'
import { FrameDiagram, SoundingPointDiagram } from '../components/Diagrams'
import { CHAPTERS } from '../data/chapters'
import { loadDone, toggleDone } from '../lib/progress'

export function ChapterPage({ n }: { n: number }) {
  const ch = CHAPTERS.find((c) => c.n === n)
  const [done, setDone] = useState(() => loadDone())
  if (!ch) {
    return (
      <article>
        <h1>Missing chapter</h1>
        <p>
          <a href="#/path">Back to the path</a>
        </p>
      </article>
    )
  }
  const marked = done.includes(ch.n)
  const prev = CHAPTERS.find((c) => c.n === ch.n - 1)
  const next = CHAPTERS.find((c) => c.n === ch.n + 1)

  return (
    <article>
      <p className="kicker">
        Chapter {ch.n} · Part {ch.part} · {ch.minutes} minutes
      </p>
      <h1>{ch.title}</h1>
      <p className="lede">{ch.goal}</p>
      {ch.n === 3 ? <SoundingPointDiagram /> : null}
      {ch.n === 7 || ch.n === 9 ? (
        <div style={{ margin: '0.8rem 0' }}>
          <FrameDiagram />
        </div>
      ) : null}
      <div className="card">
        <h2>How</h2>
        <ol className="steps">
          {ch.how.map((line) => (
            <li key={line}>{line}</li>
          ))}
        </ol>
      </div>
      <p className="quote">{ch.delay}</p>
      <div className="card">
        <h2>Menuhin</h2>
        <p>{ch.menuhin}</p>
      </div>
      <div className="card">
        <h2>This week</h2>
        <p>{ch.assignment}</p>
        <p className="note">Companion: {ch.companion}</p>
        <button
          className={marked ? 'btn ghost' : 'btn'}
          type="button"
          onClick={() => setDone(toggleDone(ch.n))}
        >
          {marked ? 'Unmark' : 'Mark this chapter done on this device'}
        </button>
      </div>
      <div className="row">
        {prev ? (
          <a className="btn ghost" href={`#/chapter/${prev.n}`}>
            ← {prev.n}
          </a>
        ) : null}
        <a className="btn ghost" href="#/path">
          Path
        </a>
        {next ? (
          <a className="btn ghost" href={`#/chapter/${next.n}`}>
            {next.n} →
          </a>
        ) : null}
      </div>
    </article>
  )
}
