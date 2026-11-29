import { ColleMarteleDiagram } from '../components/Diagrams'
import { BOWINGS, COLLE_VS_MARTELE } from '../data/bowings'

export function BowingsPage() {
  return (
    <article>
      <p className="kicker">Right hand laboratory</p>
      <h1>Bowings</h1>
      <p className="lede">
        Galamian’s order, not the internet’s. Détaché first. Martelé is on the string. Collé is from the air. Spiccato
        is thrown. Sautillé is allowed.
      </p>
      <div className="card">
        <h2>{COLLE_VS_MARTELE.title}</h2>
        <ColleMarteleDiagram />
        <table className="table">
          <thead>
            <tr>
              <th></th>
              <th>Martelé</th>
              <th>Collé</th>
            </tr>
          </thead>
          <tbody>
            {COLLE_VS_MARTELE.rows.map((row) => (
              <tr key={row.dim}>
                <th>{row.dim}</th>
                <td>{row.martele}</td>
                <td>{row.colle}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      {BOWINGS.map((b) => (
        <section className="card" key={b.id} id={b.id}>
          <p className="kicker">
            {b.family} · {b.onString ? 'on the string' : 'leaves the string'}
          </p>
          <h2>{b.name}</h2>
          <p className="note">{b.french}</p>
          <p>{b.gist}</p>
          <ol className="steps">
            {b.how.map((line) => (
              <li key={line}>{line}</li>
            ))}
          </ol>
          <p>
            <strong>Not this:</strong> {b.not}
          </p>
          <p className="quote">{b.delay}</p>
        </section>
      ))}
    </article>
  )
}
