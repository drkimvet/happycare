import { useEffect, useRef, useState } from 'react'
import { resumeAudio } from '../lib/audio'

function click(ctx: AudioContext, time: number, accent: boolean) {
  const osc = ctx.createOscillator()
  const gain = ctx.createGain()
  osc.frequency.value = accent ? 1660 : 1100
  osc.type = 'square'
  gain.gain.setValueAtTime(accent ? 0.08 : 0.045, time)
  gain.gain.exponentialRampToValueAtTime(0.0001, time + 0.03)
  osc.connect(gain)
  gain.connect(ctx.destination)
  osc.start(time)
  osc.stop(time + 0.03)
}

export function Metronome() {
  const [on, setOn] = useState(false)
  const [bpm, setBpm] = useState(72)
  const [beats, setBeats] = useState(4)
  const [beat, setBeat] = useState(0)
  const onRef = useRef(false)
  const bpmRef = useRef(bpm)
  const beatsRef = useRef(beats)
  const nextRef = useRef(0)
  const beatRef = useRef(0)
  const timerRef = useRef(0)

  useEffect(() => {
    bpmRef.current = bpm
  }, [bpm])
  useEffect(() => {
    beatsRef.current = beats
  }, [beats])

  useEffect(() => {
    return () => {
      onRef.current = false
      window.clearTimeout(timerRef.current)
    }
  }, [])

  function scheduler(ctx: AudioContext) {
    const horizon = 0.12
    while (onRef.current && nextRef.current < ctx.currentTime + horizon) {
      const accent = beatRef.current === 0
      click(ctx, nextRef.current, accent)
      const shown = beatRef.current
      window.setTimeout(() => setBeat(shown), Math.max(0, (nextRef.current - ctx.currentTime) * 1000))
      beatRef.current = (beatRef.current + 1) % beatsRef.current
      nextRef.current += 60 / bpmRef.current
    }
    if (onRef.current) timerRef.current = window.setTimeout(() => scheduler(ctx), 25)
  }

  async function start() {
    const ctx = await resumeAudio()
    onRef.current = true
    beatRef.current = 0
    nextRef.current = ctx.currentTime + 0.06
    setOn(true)
    scheduler(ctx)
  }

  function stop() {
    onRef.current = false
    window.clearTimeout(timerRef.current)
    setOn(false)
    setBeat(0)
  }

  return (
    <div className="card">
      <div className="kicker">Metronome</div>
      <p className="bpm">{bpm}</p>
      <div className="beat-dots" aria-hidden="true">
        {Array.from({ length: beats }, (_, i) => (
          <span key={i} className={on && i === beat ? 'on' : ''} />
        ))}
      </div>
      <input
        type="range"
        min={40}
        max={208}
        value={bpm}
        onChange={(e) => setBpm(Number(e.target.value))}
        aria-label="Tempo"
      />
      <div className="row" style={{ marginTop: '0.7rem' }}>
        {[40, 60, 72, 84, 96, 120].map((n) => (
          <button key={n} className={`chip ${bpm === n ? 'on' : ''}`} type="button" onClick={() => setBpm(n)}>
            {n}
          </button>
        ))}
      </div>
      <div className="row" style={{ marginTop: '0.5rem' }}>
        {[2, 3, 4, 6].map((n) => (
          <button key={n} className={`chip ${beats === n ? 'on' : ''}`} type="button" onClick={() => setBeats(n)}>
            {n}/4
          </button>
        ))}
      </div>
      <div className="row" style={{ marginTop: '0.8rem' }}>
        {on ? (
          <button className="btn ghost" type="button" onClick={stop}>
            Stop
          </button>
        ) : (
          <button className="btn" type="button" onClick={() => void start()}>
            Start metronome
          </button>
        )}
      </div>
    </div>
  )
}
