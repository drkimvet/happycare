import { ARTISTS } from '../data/jazzArtists'

export function JazzCompose() {
  return (
    <article>
      <p className="kicker">Lab</p>
      <h1>Write it so a teacher can name the language</h1>
      <p className="lede">
        The exam is not a quiz. It is an original 32 bars. If the teacher cannot tell Monk from Jobim from Waller, you mixed
        costumes.
      </p>
      <div className="card">
        <h2>Rules of the lab</h2>
        <ol className="steps">
          <li>Pick one artist. Steal three devices, not the tune.</li>
          <li>Write the changes first (8 or 12 or 16 bars). Play them with no melody.</li>
          <li>Write a melody cell of 5–9 notes. Repeat it. Then break it once.</li>
          <li>Arrange: leave space. Miles’s classroom is still in session.</li>
          <li>Sing fixed-do on the melody before you add a single tension. Boulanger: hear it before you decorate it.</li>
        </ol>
      </div>
      <div className="card">
        <h2>Three studio finals</h2>
        <p>
          <strong>Final A — Blues in three languages.</strong> Same 12 bars of rhythm (write your own head once). Chorus 1
          Powell. Chorus 2 Monk. Chorus 3 Tyner or Hancock. Label the devices in the margin.
        </p>
        <p>
          <strong>Final B — Ballad door.</strong> 16 bars Evans or Jobim. Inner voice must be writable on its own staff.
        </p>
        <p>
          <strong>Final C — Student of Miles.</strong> 16 bars that could be mistaken for Shorter or Corea, then 8 bars
          that prove you knew which one. No unaltered V7 unless Corea’s Spanish cadence asks.
        </p>
      </div>
      <div className="card">
        <h2>Device checklist</h2>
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
          <a href="#/jazz/cory">Cory — Ballad in D</a> is the 72-bar studio score. Grammar is already on the page. The
          lab now is melody, voicing, and the four questions — not a denser chart. How to teach it:{' '}
          <a href="#/method">the Boulanger desk</a>.
        </p>
      </div>
      <p className="note">
        Print this page for the lesson bag. The etudes are original. Famous recordings stay on the records you buy.
      </p>
      <p className="no-print">
        <button className="btn" type="button" onClick={() => window.print()}>
          Print the lab
        </button>
      </p>
    </article>
  )
}
