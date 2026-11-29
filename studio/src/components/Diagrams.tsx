export function SoundingPointDiagram() {
  return (
    <svg className="diagram" viewBox="0 0 360 140" role="img" aria-label="Sounding point lanes between bridge and fingerboard">
      <rect x="0" y="0" width="360" height="140" fill="#faf7f0" />
      <text x="18" y="22" fontSize="11" fill="#7a2e2e" letterSpacing="1.5">
        SOUNDING POINT
      </text>
      <line x1="40" y1="70" x2="320" y2="70" stroke="#1c1612" strokeWidth="2" />
      <rect x="34" y="48" width="10" height="44" fill="#1c1612" />
      <text x="18" y="118" fontSize="11" fill="#6a5d52">
        Bridge
      </text>
      <rect x="300" y="52" width="28" height="36" fill="none" stroke="#1c1612" />
      <text x="268" y="118" fontSize="11" fill="#6a5d52">
        Fingerboard
      </text>
      {[0, 1, 2, 3, 4].map((i) => {
        const x = 70 + i * 44
        return (
          <g key={i}>
            <circle cx={x} cy="70" r="5" fill={i === 0 ? '#7a2e2e' : '#1c1612'} />
            <text x={x} y="42" fontSize="12" textAnchor="middle" fill="#1c1612">
              {i + 1}
            </text>
          </g>
        )
      })}
      <text x="70" y="132" fontSize="11" fill="#6a5d52">
        1 more weight, less speed
      </text>
      <text x="248" y="132" fontSize="11" fill="#6a5d52">
        5 more speed
      </text>
    </svg>
  )
}

export function ColleMarteleDiagram() {
  return (
    <svg className="diagram" viewBox="0 0 360 230" role="img" aria-label="Martelé stays on the string; collé arrives from the air and leaves">
      <rect width="360" height="230" fill="#faf7f0" />
      <text x="20" y="24" fontSize="13" fill="#1c1612" fontFamily="serif">
        Martelé — stays
      </text>
      <line x1="24" y1="70" x2="160" y2="70" stroke="#1c1612" strokeWidth="2" />
      <path d="M40 58 L70 58 L70 70" fill="none" stroke="#7a2e2e" strokeWidth="2" />
      <text x="78" y="54" fontSize="11" fill="#7a2e2e">
        pinch, then travel
      </text>
      <circle cx="70" cy="70" r="3" fill="#7a2e2e" />
      <text x="24" y="98" fontSize="11" fill="#6a5d52">
        On string. Stop. Rest. Repeat.
      </text>

      <text x="190" y="24" fontSize="13" fill="#1c1612" fontFamily="serif">
        Collé — arrives and leaves
      </text>
      <line x1="190" y1="70" x2="336" y2="70" stroke="#1c1612" strokeWidth="2" />
      <path d="M230 28 Q 248 70 266 32" fill="none" stroke="#7a2e2e" strokeWidth="2" />
      <text x="200" y="98" fontSize="11" fill="#6a5d52">
        From the air. Fingers pinch.
      </text>
      <text x="200" y="116" fontSize="11" fill="#6a5d52">
        Lift at once. Almost no stroke.
      </text>

      <text x="20" y="168" fontSize="12" fill="#1c1612">
        If the forearm paints a long line, it is not collé.
      </text>
      <text x="20" y="190" fontSize="12" fill="#1c1612">
        If the hair never leaves, it is not collé.
      </text>
      <text x="20" y="212" fontSize="12" fill="#1c1612">
        Galamian: collé is pizzicato with the bow.
      </text>
    </svg>
  )
}

export function FrameDiagram() {
  return (
    <svg className="diagram" viewBox="0 0 360 120" role="img" aria-label="Left-hand frame, first position on the A string">
      <rect width="360" height="120" fill="#faf7f0" />
      <text x="16" y="20" fontSize="11" fill="#7a2e2e" letterSpacing="1.5">
        A STRING, FIRST POSITION
      </text>
      <line x1="30" y1="58" x2="330" y2="58" stroke="#1c1612" strokeWidth="3" />
      {[
        ['0', 'A / La', 50],
        ['1', 'B / Ti', 110],
        ['2', 'C♯ / Di', 185],
        ['3', 'D / Re', 245],
        ['4', 'E / Mi', 305],
      ].map(([n, name, x]) => (
        <g key={n} transform={`translate(${x},58)`}>
          <circle r="9" fill="#faf7f0" stroke="#1c1612" />
          <text y="4" fontSize="11" textAnchor="middle" fill="#1c1612">
            {n}
          </text>
          <text y="32" fontSize="11" textAnchor="middle" fill="#6a5d52">
            {name}
          </text>
        </g>
      ))}
    </svg>
  )
}
