const ITEMS = [
  { href: '#/', label: 'Studio' },
  { href: '#/practice', label: 'Practice' },
  { href: '#/bowings', label: 'Bowings' },
  { href: '#/path', label: 'Path' },
  { href: '#/nyssma', label: 'NYSSMA' },
  { href: '#/piano', label: 'Piano' },
] as const

export function Nav({ path }: { path: string }) {
  return (
    <nav className="nav" aria-label="Studio">
      {ITEMS.map((item) => {
        const id = item.href.slice(1) || '/'
        const on = path === id || (item.href === '#/path' && path.startsWith('/chapter/'))
        return (
          <a key={item.href} href={item.href} className={on ? 'on' : ''}>
            {item.label}
          </a>
        )
      })}
    </nav>
  )
}
