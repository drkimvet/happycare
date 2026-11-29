const KEY = 'studio-kim-chapters'

export function loadDone(): number[] {
  try {
    const raw = localStorage.getItem(KEY)
    if (!raw) return []
    const parsed = JSON.parse(raw) as unknown
    if (!Array.isArray(parsed)) return []
    return parsed.filter((n): n is number => typeof n === 'number')
  } catch {
    return []
  }
}

export function toggleDone(n: number): number[] {
  const cur = loadDone()
  const next = cur.includes(n) ? cur.filter((x) => x !== n) : [...cur, n]
  localStorage.setItem(KEY, JSON.stringify(next))
  return next
}
