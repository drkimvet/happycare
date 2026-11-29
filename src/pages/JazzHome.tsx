import { ARTISTS } from '../data/jazzArtists'
import { GRAMMAR } from '../data/jazzGrammar'

export function JazzHome() {
  return (
    <article>
      <p className="kicker">Artist Harmony · student book</p>
      <h1>The languages. One keyboard.</h1>
      <p className="lede">
        Berklee already teaches the grammar (Harmony 2–4, chord-scale voicings, jazz composition). This book is the missing
        studio: after you can name a ii–V, you learn how the gods — and Miles’s famous students — each speak it. Then you
        write.
      </p>
      <div className="card">
        <h2>The desk behind the book</h2>
        <p className="note">
          Boulanger: fluency first, then the voice that is actually there. Artist Harmony is the grammar and the
          languages. Cory’s ballad is the Piazzolla test — do not upgrade him out of the song.
        </p>
        <a className="list-link" href="#/method">
          <strong>Studio method — Nadia Boulanger</strong>
          <br />
          <span className="note">Four pillars · bottleneck diagnosis · Wednesday salon · Cory’s three hours</span>
        </a>
      </div>
      <div className="card">
        <h2>How this book is used</h2>
        <ol className="steps">
          <li>Grammar first. If you skip to Hancock, you will steal shapes and call them thoughts.</li>
          <li>Each artist chapter: listen (buy the record), skeleton, angular melody, original etude, compose, arrange.</li>
          <li>
            We name the famous tunes so you know what to study. We do not reprint those lead sheets. You buy licensed
            charts or transcribe. The playable charts here are studio etudes — original, in the language.
          </li>
          <li>
            Pass test: you can arrange a blues and write eight bars of original tune that a teacher can identify as Monk,
            Evans, Gryce, Waller, or Jobim without you announcing it.
          </li>
        </ol>
      </div>
      <div className="card">
        <h2>Part I — Grammar</h2>
        {GRAMMAR.map((g) => (
          <a className="list-link" key={g.id} href={`#/jazz/grammar/${g.id}`}>
            <span className="note">Chapter {g.n}</span>
            <br />
            <strong>{g.title}</strong>
          </a>
        ))}
      </div>
      <div className="card">
        <h2>Part II — Pantheon</h2>
        <p className="note">The languages the students inherited, refused, or blessed.</p>
        {ARTISTS.filter((a) => a.role.startsWith('Pantheon')).map((a) => (
          <a className="list-link" key={a.id} href={`#/jazz/artist/${a.id}`}>
            <strong>{a.name}</strong>
            <br />
            <span className="note">{a.role}</span>
          </a>
        ))}
      </div>
      <div className="card">
        <h2>Part III — Famous students who became gods</h2>
        <p className="note">Miles’s classroom, Coltrane’s pianist, Evans’s hallway. This is the book that did not exist: harmony as apprenticeship.</p>
        {ARTISTS.filter((a) => a.role.startsWith('Famous')).map((a) => (
          <a className="list-link" key={a.id} href={`#/jazz/artist/${a.id}`}>
            <strong>{a.name}</strong>
            <br />
            <span className="note">{a.role}</span>
          </a>
        ))}
      </div>
      <div className="card">
        <h2>Part IV — Scores on the stand</h2>
        <p className="note">
          The paper you photographed stays on the piano. Copyrighted 1935–1953. This book names the devices and writes
          original etudes. It does not typeset those pages.
        </p>
        {ARTISTS.filter((a) => a.role.startsWith('Stand')).map((a) => (
          <a className="list-link" key={a.id} href={`#/jazz/artist/${a.id}`}>
            <strong>{a.name}</strong>
            <br />
            <span className="note">{a.role}</span>
          </a>
        ))}
      </div>
      <div className="card">
        <h2>Part V — Live student score</h2>
        <p className="note">
          The book is not finished until a student writes. Cory’s 72-bar ballad in D is the first full case: modal
          interchange, secondary dominants, chromatic passing, extended harmony — then melody, not more chords.
        </p>
        <a className="list-link" href="#/jazz/cory">
          <strong>Cory — Ballad in D</strong>
          <br />
          <span className="note">72 bars · three-page chart · studio voicings · melody lab · Gm6 seven times</span>
        </a>
      </div>
      <div className="row">
        <a className="btn" href="#/jazz/cory">
          Open Cory’s lesson
        </a>
        <a className="btn ghost" href="#/jazz/compose">
          Compose lab
        </a>
      </div>
    </article>
  )
}
