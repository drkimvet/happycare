import { useRef, useState } from 'react'
import { resumeAudio } from '../lib/audio'
import { midiToFreq, OPEN_STRINGS } from '../lib/notes'

const EXTRAS = [
  { id: 'c', label: 'C4 Do', midi: 60 },
  { id: 'f', label: 'F4 Fa', midi: 65 },
  { id: 'bb', label: 'B♭3 Te', midi: 58 },
] as const

export function Drone({ a4 }: { a4: number }) {
  const [active, setActive] = useState<string | null>(null)
  const oscs = useRef<OscillatorNode[]>([])
  const master = useRef<GainNode | null>(null)

  function kill() {
    const ctx = master.current?.context
    const t = ctx ? ctx.currentTime : 0
    if (master.current) {
      master.current.gain.cancelScheduledValues(t)
      master.current.gain.setValueAtTime(master.current.gain.value, t)
      master.current.gain.exponentialRampToValueAtTime(0.0001, t + 0.05)
    }
    for (const osc of oscs.current) {
      try {
        osc.stop(t + 0.06)
      } catch {
        /* already stopped */
      }
    }
    oscs.current = []
    master.current = null
    setActive(null)
  }

  async function play(id: string, midi: number) {
    kill()
    const ctx = await resumeAudio()
    const freq = midiToFreq(midi, a4)
    const gain = ctx.createGain()
    gain.gain.value = 0.0001
    gain.connect(ctx.destination)
    const partials = [
      { mul: 1, amp: 0.07 },
      { mul: 2, amp: 0.03 },
      { mul: 3, amp: 0.012 },
    ]
    for (const p of partials) {
      const osc = ctx.createOscillator()
      osc.type = 'sine'
      osc.frequency.value = freq * p.mul
      const g = ctx.createGain()
      g.gain.value = p.amp
      osc.connect(g)
      g.connect(gain)
      osc.start()
      oscs.current.push(osc)
    }
    gain.gain.exponentialRampToValueAtTime(1, ctx.currentTime + 0.08)
    master.current = gain
    setActive(id)
  }

  async function toggle(id: string, midi: number) {
    if (active === id) kill()
    else await play(id, midi)
  }

  return (
    <div className="card">
      <div className="kicker">Drone · open strings and neighbors</div>
      <p className="note">Hold a drone under a scale. The beats tell you the truth the tuner only confirms.</p>
      <div className="row">
        {OPEN_STRINGS.map((s) => (
          <button
            key={s.id}
            className={`chip ${active === s.id ? 'on' : ''}`}
            type="button"
            onClick={() => void toggle(s.id, s.midi)}
          >
            {s.label} {s.solfege}
          </button>
        ))}
      </div>
      <div className="row" style={{ marginTop: '0.45rem' }}>
        {EXTRAS.map((s) => (
          <button
            key={s.id}
            className={`chip ${active === s.id ? 'on' : ''}`}
            type="button"
            onClick={() => void toggle(s.id, s.midi)}
          >
            {s.label}
          </button>
        ))}
      </div>
      {active ? (
        <div className="row" style={{ marginTop: '0.7rem' }}>
          <button className="btn ghost" type="button" onClick={kill}>
            Stop drone
          </button>
        </div>
      ) : null}
    </div>
  )
}
