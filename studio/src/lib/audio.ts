let ctx: AudioContext | null = null

export function getAudioContext(): AudioContext {
  if (!ctx || ctx.state === 'closed') {
    const Ctor = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext
    ctx = new Ctor()
  }
  return ctx
}

export async function resumeAudio(): Promise<AudioContext> {
  const audio = getAudioContext()
  if (audio.state === 'suspended') await audio.resume()
  return audio
}

export function loadA4(): number {
  const raw = localStorage.getItem('studio-kim-a4')
  const n = raw ? Number(raw) : 440
  return n === 442 ? 442 : 440
}

export function saveA4(hz: number): void {
  localStorage.setItem('studio-kim-a4', String(hz === 442 ? 442 : 440))
}
