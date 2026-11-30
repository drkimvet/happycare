import type { ReactNode } from 'react'
import { ChordBars, Keyboard } from '../components/Keyboard'
import { ATLAS, ATLAS_GROUPS, ATLAS_KEYS } from '../data/harmonyAtlas'
import { BOULANGER } from '../data/boulanger'
import { CORY_DEVICES, CORY_META, CORY_PAGES, CORY_QUESTIONS, CORY_SECTIONS } from '../data/coryBallad'
import { FAIL, FINALS, HOW_THEY_BUILD, HOW_YOU, SONG } from '../data/songCraft'
import { JURY, LESSONS, MONK_INDEX_NOTE, SHARED_CHORUS, VOLUME, type VolLesson } from '../data/volume1'

function Leaf({
  running,
  folio,
  children,
}: {
  running: string
  folio: string | number
  children: ReactNode
}) {
  return (
    <section className="book-leaf">
      <p className="book-running">{running}</p>
      {children}
      <p className="book-folio">{folio}</p>
    </section>
  )
}

function LessonPage({ lesson }: { lesson: VolLesson }) {
  const running = lesson.workshopN
    ? `${VOLUME.studio} / Artist workshop ${lesson.workshopN} of 13`
    : `${VOLUME.studio} / ${lesson.part}`
  return (
    <Leaf running={running} folio={lesson.page}>
      <p className="kicker">
        {lesson.workshopN ? `Workshop ${lesson.workshopN}` : lesson.part}
      </p>
      <h1>{lesson.title}</h1>
      <p className="lede">{lesson.claim}</p>
      {lesson.keys?.length ? (
        <div className={lesson.keys.length > 1 ? 'book-keys' : undefined}>
          {lesson.keys.map((k) => (
            <Keyboard key={k.label} highlight={k.notes} label={k.label} caption={k.caption} />
          ))}
        </div>
      ) : null}
      {lesson.bars ? <ChordBars title={lesson.chartTitle || 'Chart'} bars={lesson.bars} /> : null}
      <div className="book-cols">
        <div>
          <h2>Hear</h2>
          <ol className="steps">
            {lesson.hear.map((line) => (
              <li key={line}>{line}</li>
            ))}
          </ol>
        </div>
        <div>
          <h2>Play</h2>
          <ol className="steps">
            {lesson.play.map((line) => (
              <li key={line}>{line}</li>
            ))}
          </ol>
        </div>
      </div>
      <h2>Compose</h2>
      <p>{lesson.compose}</p>
      {lesson.listen ? (
        <>
          <h2>Buy, listen, transcribe</h2>
          <p>{lesson.listen}</p>
        </>
      ) : null}
    </Leaf>
  )
}

export function JazzBook() {
  const beforeChorus = LESSONS.filter((l) => l.page <= 13)
  const workshops = LESSONS.filter((l) => l.workshopN)
  const letter = LESSONS.find((l) => l.id === 'letter')
  const work = LESSONS.find((l) => l.id === 'work-of-art')
  const gryce = LESSONS.filter((l) => l.page >= 41)
  return (
    <div className="book">
      <div className="book-toolbar no-print">
        <p>
          This is the book. Print it, or save as PDF from the print dialog. It is not a video and not a
          website tour.
        </p>
        <div className="row">
          <button className="btn" type="button" onClick={() => window.print()}>
            Print this book
          </button>
          <a className="btn" href="./when-one-note-moves-vol1.pdf">
            Download the PDF
          </a>
          <a className="btn ghost" href="#/jazz">
            Desk
          </a>
        </div>
      </div>

      <Leaf running={`${VOLUME.studio} / ${VOLUME.volume}`} folio="">
        <p className="kicker">{VOLUME.studio}</p>
        <h1 className="book-title">{VOLUME.title}</h1>
        <p className="lede">{VOLUME.subtitle}</p>
        <p className="book-volume">{VOLUME.volume}</p>
        <p className="lede">{VOLUME.claim}</p>
        <p>
          A course at the piano. Hear one note move. Keep four bars. Write your own song. Famous
          recordings are named so you will buy them and transcribe them. The playable pages are
          original studio etudes. Do not copy the heads.
        </p>
      </Leaf>

      <Leaf running={`${VOLUME.studio} / How to use this book`} folio="i">
        <h1>How to use this book</h1>
        <p className="lede">
          Harmony is not a stack of names. It is a note that stays, a note that walks, and a wait you
          can hear.
        </p>
        <ol className="steps">
          <li>
            Sit at a piano. If you cannot sing the moving voice, the symbol is a costume. Close the
            laptop. Open the lid.
          </li>
          <li>
            Pages 2–5 teach one-note motion. Pages 6–10 are five Monk operations. Pages 11–12 compare
            exits from a loop. Page 13 is one chorus: {SHARED_CHORUS.symbols}.
          </li>
          <li>
            Pages 14–26 run thirteen documented choices through those four bars. Arrange, then close
            the model and compose.
          </li>
          <li>
            Cory’s 72-bar ballad in D is the studio chorus in full. Gm6 seven times is the same door.
            After the workshops, write melody and voicing — not denser chords.
          </li>
          <li>
            The jury on page 29 decides whether you can write it alone. If independence is 2 or below,
            retest with a fresh motif in a new key. Do not collect more artists.
          </li>
          <li>
            Buy the papers this volume names. The Hal Leonard Monk C Edition, Gryce, Jones and Farmer,
            Joplin in the public domain. These pages do not reprint those heads.
          </li>
        </ol>
      </Leaf>

      <Leaf running={`${VOLUME.studio} / Contents`} folio="iii">
        <h1>Contents</h1>
        <ol className="book-toc">
          <li>
            <span>Start at the keyboard</span>
            <span>2</span>
          </li>
          <li>
            <span>Monk studies</span>
            <span>6</span>
          </li>
          <li>
            <span>Comparative listening</span>
            <span>11</span>
          </li>
          <li>
            <span>Shared chorus — four bars, thirteen choices</span>
            <span>13</span>
          </li>
          <li>
            <span>The studio chorus in full — Cory, Ballad in D</span>
            <span>13a</span>
          </li>
          <li>
            <span>Artist workshops 1–13</span>
            <span>14</span>
          </li>
          <li>
            <span>Independent miniature — Letter on Beat Three</span>
            <span>27</span>
          </li>
          <li>
            <span>Paired score study — Work of Art</span>
            <span>28</span>
          </li>
          <li>
            <span>Studio jury</span>
            <span>29</span>
          </li>
          <li>
            <span>Harmony atlas — 50 progressions</span>
            <span>30</span>
          </li>
          <li>
            <span>Monk repertoire</span>
            <span>40</span>
          </li>
          <li>
            <span>Gryce, Jones and Farmer at the piano</span>
            <span>41</span>
          </li>
          <li>
            <span>Two ways to hold a note</span>
            <span>44</span>
          </li>
          <li>
            <span>Not a mutation — a voice</span>
            <span>45</span>
          </li>
          <li>
            <span>The desk — Nadia Boulanger</span>
            <span>47</span>
          </li>
        </ol>
      </Leaf>

      {beforeChorus.map((l) => (
        <LessonPage key={l.id} lesson={l} />
      ))}

      <Leaf running={`${VOLUME.studio} / The studio chorus in full`} folio="13a">
        <p className="kicker">
          {CORY_META.student} · {CORY_META.title} · {CORY_META.key} · {CORY_META.meter}
        </p>
        <h1>Seventy-two bars in D major</h1>
        <p className="lede">
          Form {CORY_META.form}. Gm6 at mm. {CORY_META.gm6.join(', ')}. The piece is already enough: do
          not add chords. Make the ones you wrote speak.
        </p>
        <p>
          Volume I uses bars 17–20 as the shared chorus for thirteen workshops. This is that chorus
          inside the song it came from. After the four-bar experiment, come back here for voicing and
          melody.
        </p>
        <p>
          Four questions, not denser symbols: {CORY_QUESTIONS.join(' ')}
        </p>
      </Leaf>

      {CORY_PAGES.map((p) => (
        <Leaf key={p.n} running={`${VOLUME.studio} / ${CORY_META.title} · chart`} folio={`13.${p.n}`}>
          <p className="kicker">{p.label}</p>
          <h1>
            {CORY_META.title} — page {p.n}
          </h1>
          {CORY_SECTIONS.filter((s) => s.page === p.n).map((s) => (
            <div key={s.id}>
              <h2>
                {s.letter}. {s.name} · mm. {s.start}–{s.end}
              </h2>
              <ChordBars bars={s.bars} start={s.start} />
              <p className="note">{s.teach}</p>
            </div>
          ))}
        </Leaf>
      ))}

      <Leaf running={`${VOLUME.studio} / ${CORY_META.title}`} folio="13.4">
        <h1>What the ballad is made of</h1>
        <p className="lede">Take the operation. Leave the song.</p>
        <ul className="plain">
          {CORY_DEVICES.map((d) => (
            <li key={d.name}>
              <strong>{d.name}.</strong> {d.example}
            </li>
          ))}
        </ul>
      </Leaf>

      {workshops.map((l) => (
        <LessonPage key={l.id} lesson={l} />
      ))}

      {letter ? <LessonPage lesson={letter} /> : null}
      {work ? <LessonPage lesson={work} /> : null}

      <Leaf running={`${VOLUME.studio} / Studio jury`} folio={29}>
        <p className="kicker">Studio jury</p>
        <h1>{JURY.title}</h1>
        <p className="lede">{JURY.claim}</p>
        {JURY.tasks.map((t) => (
          <div key={t.title}>
            <h2>{t.title}</h2>
            <p>{t.body}</p>
          </div>
        ))}
        <h2>Five areas, 0–4</h2>
        <ol className="steps">
          {JURY.areas.map((a) => (
            <li key={a.id}>
              <strong>{a.title}.</strong> {a.body}
            </li>
          ))}
        </ol>
        <p>{JURY.scale.join(' · ')}</p>
        <p>
          Name one clear measure to keep and one to revise. Record both takes. If independence is 2 or
          below, retest with a fresh motif in a new key.
        </p>
      </Leaf>

      {ATLAS_GROUPS.map((g, gi) => (
        <Leaf key={g.id} running={`${VOLUME.studio} / Harmony atlas`} folio={30 + gi}>
          <p className="kicker">
            {String(g.from).padStart(2, '0')}–{String(g.to).padStart(2, '0')} / {g.title}
          </p>
          <h1>50 jazz and cabaret chord progressions</h1>
          {gi === 0 ? (
            <p className="lede">
              C major or C minor as home. Each arrow is a chord change. Sing the bass first. Choose one
              upper voice to follow. These are teaching cadences, not songs.
            </p>
          ) : (
            <p className="lede">{g.title}. Sing the bass first.</p>
          )}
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
            return (
              <Keyboard
                key={a.n}
                highlight={k.notes}
                label={`${String(a.n).padStart(2, '0')} · ${k.label}`}
                caption={k.caption}
              />
            )
          })}
        </Leaf>
      ))}

      <Leaf running={`${VOLUME.studio} / Repertoire`} folio={40}>
        <p className="kicker">Thelonious Monk</p>
        <h1>Repertoire</h1>
        <p className="lede">{MONK_INDEX_NOTE}</p>
        <p>
          The five heads in this volume: Blue Monk; Straight, No Chaser; Misterioso; Well You Needn’t;
          Epistrophy. Study the published lead sheets for the full themes. The pages here are
          operations.
        </p>
      </Leaf>

      {gryce.map((l) => (
        <LessonPage key={l.id} lesson={l} />
      ))}

      <Leaf running={`${VOLUME.studio} / Own voice`} folio={45}>
        <p className="kicker">{SONG.kicker}</p>
        <h1>{SONG.title}</h1>
        <p className="lede">{SONG.thesis}</p>
        <p>{SONG.boulanger}</p>
        <h2>How they build a song — tools, not costumes</h2>
        {HOW_THEY_BUILD.map((h) => (
          <div key={h.id}>
            <h3>
              {h.who} · {h.paper}
            </h3>
            <p>
              <strong>Feeling.</strong> {h.feeling}
            </p>
            <p>
              <strong>Take.</strong> {h.take} <strong>Leave.</strong> {h.leave}
            </p>
          </div>
        ))}
      </Leaf>

      <Leaf running={`${VOLUME.studio} / Own voice`} folio={46}>
        <h1>How you build a song</h1>
        <ol className="steps">
          {HOW_YOU.map((h) => (
            <li key={h.n}>
              <strong>{h.title}.</strong> {h.do}
            </li>
          ))}
        </ol>
        <h2>This fails</h2>
        <ul className="plain">
          {FAIL.map((f) => (
            <li key={f}>{f}</li>
          ))}
        </ul>
        <h2>Two finals</h2>
        {FINALS.map((f) => (
          <p key={f.id}>
            <strong>{f.name}.</strong> {f.what}
          </p>
        ))}
      </Leaf>

      <Leaf running={`${VOLUME.studio} / The desk`} folio={47}>
        <p className="kicker">{BOULANGER.kicker}</p>
        <h1>{BOULANGER.title}</h1>
        <p className="lede">{BOULANGER.thesis}</p>
        <p>{BOULANGER.piazzolla}</p>
        <p className="note">{BOULANGER.address}</p>
        <p>
          The volume ends where the student begins: one moving voice, one chorus, one song that would
          still be theirs if the jury hated jazz.
        </p>
      </Leaf>
    </div>
  )
}
