/** Autocorrelation pitch detector (Chris Wilson / Web Audio tuner family). */
export function detectPitch(buf: Float32Array, sampleRate: number): number | null {
  const size = buf.length
  let rms = 0
  for (let i = 0; i < size; i++) rms += buf[i] * buf[i]
  rms = Math.sqrt(rms / size)
  if (rms < 0.012) return null

  let r1 = 0
  let r2 = size - 1
  const thres = 0.2
  for (let i = 0; i < size / 2; i++) {
    if (Math.abs(buf[i]) < thres) {
      r1 = i
      break
    }
  }
  for (let i = 1; i < size / 2; i++) {
    if (Math.abs(buf[size - i]) < thres) {
      r2 = size - i
      break
    }
  }

  const sliced = buf.subarray(r1, r2)
  const n = sliced.length
  if (n < 32) return null

  const c = new Float32Array(n)
  for (let i = 0; i < n; i++) {
    let sum = 0
    for (let j = 0; j < n - i; j++) sum += sliced[j] * sliced[j + i]
    c[i] = sum
  }

  let d = 0
  while (d + 1 < n && c[d] > c[d + 1]) d++
  let maxval = -1
  let maxpos = -1
  for (let i = d; i < n; i++) {
    if (c[i] > maxval) {
      maxval = c[i]
      maxpos = i
    }
  }
  if (maxpos <= 0) return null

  let t0 = maxpos
  if (maxpos > 0 && maxpos < n - 1) {
    const x1 = c[maxpos - 1]
    const x2 = c[maxpos]
    const x3 = c[maxpos + 1]
    const a = (x1 + x3 - 2 * x2) / 2
    const b = (x3 - x1) / 2
    if (a) t0 = maxpos - b / (2 * a)
  }

  const freq = sampleRate / t0
  if (freq < 70 || freq > 1400) return null
  return freq
}
