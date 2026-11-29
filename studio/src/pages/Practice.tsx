import { Drone } from '../components/Drone'
import { Metronome } from '../components/Metronome'
import { Tuner } from '../components/Tuner'

export function Practice({ a4 }: { a4: number }) {
  return (
    <article>
      <p className="kicker">Daily tools</p>
      <h1>Practice</h1>
      <p className="lede">Tuner, metronome, drone. Use them, then turn them off for one run so the room is the teacher.</p>
      <Tuner a4={a4} />
      <div className="grid-2">
        <Metronome />
        <Drone a4={a4} />
      </div>
    </article>
  )
}
