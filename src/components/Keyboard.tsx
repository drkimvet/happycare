const WHITE = ['C', 'D', 'E', 'F', 'G', 'A', 'B'] as const
const BLACK_AT: Record<string, string> = {
  C: 'C♯',
  D: 'D♯',
  F: 'F♯',
  G: 'G♯',
  A: 'A♯',
}

const ALIASES: Record<string, string> = {
  DB: 'C♯',
  EB: 'D♯',
  GB: 'F♯',
  AB: 'G♯',
  BB: 'A♯',
  'C#': 'C♯',
  'D#': 'D♯',
  'F#': 'F♯',
  'G#': 'G♯',
  'A#': 'A♯',
}

export function normalizePc(n: string): string {
  const u = n.replace('b', '♭').replace('#', '♯').toUpperCase()
  const enharmonic: Record<string, string> = {
    'D♭': 'C♯',
    'E♭': 'D♯',
    'G♭': 'F♯',
    'A♭': 'G♯',
    'B♭': 'A♯',
    'E♯': 'F',
    'B♯': 'C',
    'C♭': 'B',
    'F♭': 'E',
  }
  if (enharmonic[u]) return enharmonic[u]
  return ALIASES[u] || u
}

export function spellingFor(pc: string, highlight: string[]): string {
  const n = normalizePc(pc)
  const fromHighlight = highlight.find((h) => normalizePc(h) === n)
  const raw = fromHighlight || pc
  return raw.replace('♯', '#').replace('♭', 'b')
}

export function Keyboard({
  highlight,
  label,
  caption,
}: {
  highlight: string[]
  label?: string
  caption?: string
}) {
  const lit = new Set(highlight.map(normalizePc))
  const octaves = [3, 4]
  const whiteW = 16
  const whiteH = 78
  const blackW = 10
  const blackH = 48
  const whites: { name: string; x: number }[] = []
  octaves.forEach((_, oi) => {
    WHITE.forEach((n, i) => {
      whites.push({ name: n, x: (oi * 7 + i) * whiteW })
    })
  })
  whites.push({ name: 'C', x: 14 * whiteW })
  const width = 15 * whiteW + 2
  const blacks: { name: string; x: number }[] = []
  whites.forEach((w) => {
    const sharp = BLACK_AT[w.name]
    if (sharp && w.x < 14 * whiteW) blacks.push({ name: sharp, x: w.x + whiteW - blackW / 2 })
  })

  return (
    <figure className="kb-figure">
      {label ? <figcaption className="kicker">{label}</figcaption> : null}
      <svg
        className="diagram"
        viewBox={`0 0 ${width} ${whiteH + 8}`}
        role="img"
        aria-label={label || 'Piano keyboard'}
      >
        <rect width={width} height={whiteH + 8} fill="#faf7f0" />
        {whites.map((w, i) => {
          const on = lit.has(w.name)
          return (
            <g key={`w${i}`}>
              <rect
                x={w.x + 1}
                y={4}
                width={whiteW - 1}
                height={whiteH}
                fill={on ? '#7a2e2e' : '#faf7f0'}
                stroke="#1c1612"
                strokeWidth="1"
              />
              {on ? (
                <text x={w.x + whiteW / 2} y={whiteH - 6} fontSize="8" textAnchor="middle" fill="#faf7f0">
                  {spellingFor(w.name, highlight)}
                </text>
              ) : null}
            </g>
          )
        })}
        {blacks.map((b, i) => {
          const on = lit.has(b.name)
          return (
            <g key={`b${i}`}>
              <rect
                x={b.x}
                y={4}
                width={blackW}
                height={blackH}
                fill={on ? '#7a2e2e' : '#1c1612'}
                stroke={on ? '#f3eee4' : '#1c1612'}
                strokeWidth="1"
              />
              {on ? (
                <text x={b.x + blackW / 2} y={18} fontSize="7" textAnchor="middle" fill="#faf7f0">
                  {spellingFor(b.name, highlight)}
                </text>
              ) : null}
            </g>
          )
        })}
      </svg>
      <p className="kb-legend">{highlight.join(' · ')}</p>
      {caption ? <p className="note">{caption}</p> : null}
    </figure>
  )
}

export function ChordBars({
  bars,
  title,
  start,
}: {
  bars: string[][]
  title?: string
  start?: number
}) {
  let n = start ?? 0
  return (
    <div className="chart" role="table" aria-label={title || 'Chord chart'}>
      {title ? <p className="kicker">{title}</p> : null}
      <div className="chart-grid">
        {bars.map((row, ri) => (
          <div className="chart-row" key={ri}>
            {row.map((cell, ci) => (
              <div className="chart-bar" key={ci}>
                {start != null ? <span className="bar-n">{n++}</span> : null}
                <span>{cell}</span>
              </div>
            ))}
          </div>
        ))}
      </div>
    </div>
  )
}

export function StrettoMap({
  title,
  caption,
  rows,
}: {
  title?: string
  caption?: string
  rows: { name: string; cells: (string | null)[] }[]
}) {
  return (
    <figure className="stretto">
      {title ? <figcaption className="kicker">{title}</figcaption> : null}
      <div className="stretto-grid" role="table" aria-label={title || 'Stretto map'}>
        {rows.map((r) => (
          <div className="stretto-row" key={r.name}>
            <span className="stretto-name">{r.name}</span>
            <div className="stretto-cells">
              {r.cells.map((c, i) => (
                <span key={i} className={c ? 'on' : 'off'}>
                  {c || ''}
                </span>
              ))}
            </div>
          </div>
        ))}
      </div>
      {caption ? <p className="note">{caption}</p> : null}
    </figure>
  )
}
