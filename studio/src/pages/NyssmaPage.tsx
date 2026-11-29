import { NYSSMA_DISCLAIMER, NYSSMA_VIOLIN, PIANO_NYSSMA } from '../data/nyssma'

export function NyssmaPage() {
  return (
    <article>
      <p className="kicker">Parent handout · LISMA studio</p>
      <h1>NYSSMA violin</h1>
      <p className="lede">
        Scales, a listed solo, sight-reading. The solo is chosen from the current Manual. This page is what to buy and
        how the scale rule actually works.
      </p>
      <p className="note">{NYSSMA_DISCLAIMER}</p>
      <p className="no-print">
        <button className="btn" type="button" onClick={() => window.print()}>
          Print this handout
        </button>
      </p>
      <div className="card">
        <h2>The scale rule (violin / viola)</h2>
        <table className="table">
          <thead>
            <tr>
              <th>Levels</th>
              <th>What to prepare</th>
              <th>What the judge does</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <th>I–II</th>
              <td>3 major scales, one octave, memorized</td>
              <td>Hears all 3</td>
            </tr>
            <tr>
              <th>III–IV</th>
              <td>7 majors; 2 of the 7 are two octaves; the rest one octave</td>
              <td>Chooses 3 of 7, including one two-octave</td>
            </tr>
            <tr>
              <th>V–VI</th>
              <td>15 major scales, all two octaves, memorized</td>
              <td>Chooses 3 of 15</td>
            </tr>
          </tbody>
        </table>
        <p className="note">
          Source for this studio sheet: public 2026 festival handbooks used by NY school programs (Jericho and others)
          describing current string rules. The Manual is still the authority. Woodwinds are different. Piano is
          different.
        </p>
      </div>
      {NYSSMA_VIOLIN.map((g) => (
          <section className="card" key={g.level}>
            <p className="kicker">Level {g.level}</p>
            <h2>Level {g.level}</h2>
            <p>
              <strong>Scales:</strong> {g.scales}
            </p>
            <p>
              <strong>Judge:</strong> {g.judge}
            </p>
            <p>
              <strong>This studio:</strong> {g.studioScales}
            </p>
            <p>
              <strong>Practice time:</strong> {g.minutes}
            </p>
            <h3>Buy (search these titles; we do not deep-link a store)</h3>
            <ul className="plain">
              {g.buy.map((b) => (
                <li key={b.title}>
                  <strong>{b.title}.</strong> {b.why} Search: <em>{b.search}</em>
                </li>
              ))}
            </ul>
            <h3>Technique that must exist</h3>
            <ul className="plain">
              {g.technique.map((t) => (
                <li key={t}>{t}</li>
              ))}
            </ul>
            <p>
              <strong>For the parent:</strong> {g.parent}
            </p>
          </section>
      ))}
      <div className="card">
        <h2>Piano scales at NYSSMA (confirm octaves in the Manual)</h2>
        <ul className="plain">
          {PIANO_NYSSMA.map((p) => (
            <li key={p.level}>
              <strong>{p.level}.</strong> {p.scales}
            </li>
          ))}
        </ul>
      </div>
      <div className="card">
        <h2>Festival logistics</h2>
        <ul className="plain">
          <li>Original printed music. Photocopies are not allowed.</li>
          <li>The solo must appear in the current NYSSMA Manual for that instrument and level.</li>
          <li>Practice the order of the exam: scales, then solo, then sight-reading.</li>
          <li>The child names scales in fixed-do in the lesson. At the festival they may say letter names. Either is fine if the playing is in tune.</li>
        </ul>
      </div>
    </article>
  )
}
