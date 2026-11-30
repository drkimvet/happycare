import { ARTISTS } from '../data/jazzArtists'
import { FAIL, FINALS, HOW_THEY_BUILD, HOW_YOU, SONG } from '../data/songCraft'

export function JazzCompose() {
  return (
    <article>
      <p className="kicker">{SONG.kicker}</p>
      <h1>{SONG.title}</h1>
      <p className="lede">{SONG.thesis}</p>
      <p>{SONG.boulanger}</p>
      <p>
        After the thirteen workshops, this is the desk where you close the models. The{' '}
        <a href="#/jazz/jury">studio jury</a> scores whether you can write it alone.
      </p>

      <div className="card">
        <h2>Debussy, Piazzolla, Cory</h2>
        <p>
          A teacher who is actually a teacher does not say “sound like Debussy.” They make you fluent enough that if you
          are Debussy, the color survives. Boulanger did not turn Piazzolla into a European homework. She heard the tango
          and kept it. This studio does not turn Cory into Gryce because Gryce is on the stand this week.
        </p>
        <p className="quote">Take how they build a song. Leave the song. Write the one you would keep.</p>
      </div>

      <h2>How they build a song — tools, not costumes</h2>
      {HOW_THEY_BUILD.map((h) => (
        <div className="card" id={h.id} key={h.id}>
          <p className="kicker">{h.paper}</p>
          <h3>
            <a href={`#/jazz/artist/${h.id}`}>{h.who}</a>
          </h3>
          <p>
            <strong>Feeling.</strong> {h.feeling}
          </p>
          <ol className="steps">
            {h.steps.map((s) => (
              <li key={s}>{s}</li>
            ))}
          </ol>
          <p>
            <strong>Take.</strong> {h.take}
          </p>
          <p>
            <strong>Leave.</strong> {h.leave}
          </p>
        </div>
      ))}

      <div className="card">
        <h2>How you build a song</h2>
        <ol className="steps">
          {HOW_YOU.map((s) => (
            <li key={s.n}>
              <strong>
                {s.n}. {s.title}.
              </strong>{' '}
              {s.do}
            </li>
          ))}
        </ol>
      </div>

      <div className="card">
        <h2>This fails</h2>
        <ul className="plain">
          {FAIL.map((f) => (
            <li key={f}>{f}</li>
          ))}
        </ul>
      </div>

      <div className="card">
        <h2>Two finals — craft, then voice</h2>
        {FINALS.map((f) => (
          <p key={f.id}>
            <strong>{f.name}.</strong> {f.what}
          </p>
        ))}
        <p className="note">
          Final T is how we know you studied. Final V is the book. Most jazz courses stop at T and call the mutation a
          style.
        </p>
      </div>

      <div className="card">
        <h2>Device shelf — one maker at a time</h2>
        <p className="note">A shelf, not a smoothie. Open one chapter. Take two devices. Close it.</p>
        <ul className="plain">
          {ARTISTS.map((a) => (
            <li key={a.id}>
              <a href={`#/jazz/artist/${a.id}`}>{a.name}</a>
              {' — '}
              {a.devices.map((d) => d.name).join('; ')}
            </li>
          ))}
        </ul>
      </div>

      <div className="card">
        <h2>Live case</h2>
        <p>
          <a href="#/jazz/cory">Cory — Ballad in D</a> already passed Final V: a song that is his. Gryce on the stand
          this week does not rewrite it. <a href="#/method">The desk</a>.
        </p>
      </div>

      <p className="no-print">
        <button className="btn" type="button" onClick={() => window.print()}>
          Print the song lab
        </button>
      </p>
      <div className="row">
        <a className="btn ghost" href="#/">
          Book
        </a>
        <a className="btn ghost" href="#/jazz/artist/gryce">
          Gryce
        </a>
        <a className="btn ghost" href="#/jazz/artist/waller">
          Waller
        </a>
        <a className="btn ghost" href="#/jazz/artist/johnson">
          Johnson
        </a>
      </div>
    </article>
  )
}
