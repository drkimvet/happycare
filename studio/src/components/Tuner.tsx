import { useEffect, useRef, useState } from 'react'
import { resumeAudio } from '../lib/audio'
import { describePitch } from '../lib/notes'
import { detectPitch } from '../lib/pitch'

export function Tuner({ a4 }: { a4: number }) {
  const [live, setLive] = useState(false)
  const [freq, setFreq] = useState<number | null>(null)
  const [err, setErr] = useState('')
  const streamRef = useRef<MediaStream | null>(null)
  const rafRef = useRef(0)

  useEffect(() => {
    return () => stop()
  }, [])

  function stop() {
    cancelAnimationFrame(rafRef.current)
    streamRef.current?.getTracks().forEach((t) => t.stop())
    streamRef.current = null
    setLive(false)
    setFreq(null)
  }

  async function start() {
    setErr('')
    try {
      const ctx = await resumeAudio()
      const stream = await navigator.mediaDevices.getUserMedia({
        audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false },
      })
      streamRef.current = stream
      const source = ctx.createMediaStreamSource(stream)
      const analyser = ctx.createAnalyser()
      analyser.fftSize = 4096
      source.connect(analyser)
      const buf = new Float32Array(analyser.fftSize)
      setLive(true)

      const tick = () => {
        analyser.getFloatTimeDomainData(buf)
        setFreq(detectPitch(buf, ctx.sampleRate))
        rafRef.current = requestAnimationFrame(tick)
      }
      tick()
    } catch {
      setErr('Microphone permission is required for the tuner.')
      stop()
    }
  }

  const info = freq ? describePitch(freq, a4) : null
  const cents = info ? Math.max(-50, Math.min(50, info.cents)) : 0
  const inTune = info && Math.abs(info.cents) <= 8

  return (
    <div className="card">
      <div className="kicker">Tuner · fixed-do</div>
      <p className="tuner-note" style={info ? undefined : { fontSize: '2.2rem', color: 'var(--muted)' }}>
        {info ? info.name : 'ready'}
      </p>
      <p className="tuner-sub">
        {info ? `${info.solfege} · ${info.name}${info.octave} · ${Math.round(freq ?? 0)} Hz` : 'Play a stopped note or an open string'}
      </p>
      <div className="cents-track" aria-hidden="true">
        <div className="cents-mid" />
        <div className="cents-needle" style={{ left: `${50 + cents}%`, background: inTune ? 'var(--good)' : 'var(--rule)' }} />
      </div>
      <p className="meter-num">{info ? `${info.cents > 0 ? '+' : ''}${info.cents} cents` : 'quiet'}</p>
      <div className="row">
        {live ? (
          <button className="btn ghost" type="button" onClick={stop}>
            Stop mic
          </button>
        ) : (
          <button className="btn" type="button" onClick={() => void start()}>
            Start tuner
          </button>
        )}
      </div>
      {err ? <p className="note">{err}</p> : null}
    </div>
  )
}
