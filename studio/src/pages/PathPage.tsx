import { useState } from 'react'
import { CHAPTERS, PARTS } from '../data/chapters'
import { loadDone } from '../lib/progress'

export function PathPage() {
  const [done] = useState(loadDone)
  return (
    <article>
      <p className="kicker">36 chapters · in order</p>
      <h1>The path</h1>
      <p className="lede">
        Built like a barre. You do not skip to Kreutzer because a cousin’s child “already did Kreutzer.” Each chapter
        unlocks a body skill. Buy the named books. Do not photocopy them into this sequence.
      </p>
      <p className="progress">
        Marked done on this phone: {done.length} / 36
      </p>
      {PARTS.map((part) => (
        <section key={part.id}>
          <p className="kicker" style={{ marginTop: '1.2rem' }}>
            Part {part.id}
          </p>
          <h2>{part.title}</h2>
          {CHAPTERS.filter((c) => c.n >= part.range[0] && c.n <= part.range[1]).map((c) => (
            <a className="list-link" key={c.n} href={`#/chapter/${c.n}`}>
              <span className="note">Chapter {c.n} · {c.minutes} min</span>
              <br />
              <strong>{c.title}</strong>
              {done.includes(c.n) ? (
                <>
                  {' '}
                  <span className="done">done</span>
                </>
              ) : null}
            </a>
          ))}
        </section>
      ))}
    </article>
  )
}
