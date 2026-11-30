import { ChordBars, Keyboard } from '../components/Keyboard'
import { LESSONS, VOLUME } from '../data/volume1'

export function JazzLesson({ id }: { id: string }) {
  const lesson = LESSONS.find((l) => l.id === id)
  if (!lesson) {
    return (
      <article>
        <h1>Missing lesson</h1>
        <p>
          <a href="#/jazz">Back to {VOLUME.title}</a>
        </p>
      </article>
    )
  }
  const i = LESSONS.findIndex((l) => l.id === id)
  const prev = LESSONS[i - 1]
  const next = LESSONS[i + 1]
  const kicker = lesson.workshopN
    ? `${VOLUME.studio} · Workshop ${lesson.workshopN} / 13 · p. ${lesson.page}`
    : `${VOLUME.studio} · ${lesson.part} · p. ${lesson.page}`
  return (
    <article>
      <p className="kicker">{kicker}</p>
      <h1>{lesson.title}</h1>
      <p className="lede">{lesson.claim}</p>
      {lesson.keys?.map((k) => (
        <Keyboard key={k.label} highlight={k.notes} label={k.label} caption={k.caption} />
      ))}
      {lesson.bars ? <ChordBars title={lesson.chartTitle || 'Chart'} bars={lesson.bars} /> : null}
      <div className="card">
        <h2>Hear</h2>
        <ol className="steps">
          {lesson.hear.map((line) => (
            <li key={line}>{line}</li>
          ))}
        </ol>
      </div>
      <div className="card">
        <h2>Play</h2>
        <ol className="steps">
          {lesson.play.map((line) => (
            <li key={line}>{line}</li>
          ))}
        </ol>
      </div>
      <div className="card">
        <h2>Compose</h2>
        <p>{lesson.compose}</p>
      </div>
      {lesson.listen ? (
        <div className="card">
          <h2>Buy, listen, transcribe</h2>
          <p>{lesson.listen}</p>
        </div>
      ) : null}
      <div className="row">
        <a className="btn ghost" href="#/jazz">
          Contents
        </a>
        {lesson.prevHref ? (
          <a className="btn ghost" href={lesson.prevHref}>
            ← Atlas
          </a>
        ) : prev ? (
          <a className="btn ghost" href={`#/jazz/v/${prev.id}`}>
            ← p. {prev.page}
          </a>
        ) : null}
        {lesson.nextHref ? (
          <a className="btn ghost" href={lesson.nextHref}>
            Jury →
          </a>
        ) : next ? (
          <a className="btn ghost" href={`#/jazz/v/${next.id}`}>
            p. {next.page} →
          </a>
        ) : null}
        {lesson.artistHref ? (
          <a className="btn ghost" href={lesson.artistHref}>
            Deeper
          </a>
        ) : null}
      </div>
    </article>
  )
}
