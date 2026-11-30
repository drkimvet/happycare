import { ARTISTS } from '../data/jazzArtists'
import { GRAMMAR } from '../data/jazzGrammar'
import { CORY_META } from '../data/coryBallad'
import { SHARED_CHORUS, VOLUME, lessonsByPart } from '../data/volume1'

export function JazzHome() {
  return (
    <article>
      <p className="kicker">
        {VOLUME.studio} · {VOLUME.volume}
      </p>
      <h1>{VOLUME.title}</h1>
      <p className="lede">{VOLUME.claim}</p>
      <p>
        This is a book. Open the volume as pages, print it, or save it as a PDF. It is not a
        video.
      </p>
      <p>
        <a className="btn" href="#/jazz/book">
          Open the book
        </a>{' '}
        <a className="btn ghost" href="./when-one-note-moves-vol1.pdf">
          Download the PDF
        </a>
      </p>
      <p>
        You hear one note move. You learn five Monk operations. You take four bars of the studio
        chorus — {SHARED_CHORUS.symbols} — and run thirteen artist choices through them. Then you
        write alone. Famous records are named so you will buy them and transcribe them. The
        playable pages are original studio etudes.
      </p>

      {['Start at the keyboard', 'Monk studies', 'Comparative listening', 'Shared chorus', 'Artist workshops', 'Independent miniature'].map(
        (part) => {
          const items = lessonsByPart(part)
          return (
            <section key={part}>
              <h2>{part}</h2>
              <ol className="toc">
                {items.map((l) => (
                  <li key={l.id}>
                    <a href={`#/jazz/v/${l.id}`}>
                      <span className="toc-n">p. {l.page}</span>
                      {l.workshopN ? `${l.workshopN}. ` : ''}
                      {l.title}
                    </a>
                  </li>
                ))}
              </ol>
            </section>
          )
        },
      )}

      <section>
        <h2>Paired score study</h2>
        <ol className="toc">
          {lessonsByPart('Paired score study')
            .filter((l) => l.page < 30)
            .map((l) => (
              <li key={l.id}>
                <a href={`#/jazz/v/${l.id}`}>
                  <span className="toc-n">p. {l.page}</span>
                  {l.title}
                </a>
              </li>
            ))}
        </ol>
      </section>

      <section>
        <h2>Studio jury and atlas</h2>
        <ol className="toc">
          <li>
            <a href="#/jazz/jury">
              <span className="toc-n">p. 29</span>
              Can you write it alone?
            </a>
          </li>
          <li>
            <a href="#/jazz/atlas">
              <span className="toc-n">pp. 30–39</span>
              50 jazz and cabaret chord progressions
            </a>
          </li>
        </ol>
      </section>

      <section>
        <h2>Gryce, Jones and Farmer at the piano</h2>
        <ol className="toc">
          {lessonsByPart('Paired score study')
            .filter((l) => l.page >= 40)
            .map((l) => (
              <li key={l.id}>
                <a href={`#/jazz/v/${l.id}`}>
                  <span className="toc-n">p. {l.page}</span>
                  {l.title}
                </a>
              </li>
            ))}
          {lessonsByPart('Original study').map((l) => (
            <li key={l.id}>
              <a href={`#/jazz/v/${l.id}`}>
                <span className="toc-n">p. {l.page}</span>
                {l.title}
              </a>
            </li>
          ))}
        </ol>
      </section>

      <section>
        <h2>The studio chorus in full</h2>
        <p>
          {CORY_META.student} wrote the 72-bar D-major ballad this volume keeps returning to. Gm6
          seven times is the same door. After the four-bar workshop, write melody and voicing — not
          denser chords.
        </p>
        <p>
          <a className="btn" href="#/jazz/cory">
            Open the ballad
          </a>{' '}
          <a className="btn ghost" href="#/jazz/v/chorus">
            Four bars, thirteen choices
          </a>
        </p>
      </section>

      <section>
        <h2>Own voice</h2>
        <p>
          The workshops teach how a composer builds. They do not ask you to become a mutation of
          thirteen pianists. Song lab is where you keep a landing tone and refuse the extra chord.
        </p>
        <p>
          <a className="btn" href="#/jazz/compose">
            Song lab
          </a>{' '}
          <a className="btn ghost" href="#/method">
            Boulanger desk
          </a>
        </p>
      </section>

      <section>
        <h2>Grammar desk</h2>
        <p>
          If a workshop names a cadence you cannot hear yet, sit here. Then go back to the four
          bars. Grammar is the dictionary. The volume is the week.
        </p>
        <ol className="toc">
          {GRAMMAR.map((g) => (
            <li key={g.id}>
              <a href={`#/jazz/grammar/${g.id}`}>
                <span className="toc-n">{g.n}</span>
                {g.title}
              </a>
            </li>
          ))}
        </ol>
      </section>

      <section>
        <h2>Artist rooms</h2>
        <p>
          Longer DNA, characteristic cells, and original etudes. Use them after the matching
          workshop — not as a playlist of styles to imitate.
        </p>
        <ol className="toc">
          {ARTISTS.map((a, i) => (
            <li key={a.id}>
              <a href={`#/jazz/artist/${a.id}`}>
                <span className="toc-n">{i + 1}</span>
                {a.name}
              </a>
            </li>
          ))}
        </ol>
      </section>
    </article>
  )
}