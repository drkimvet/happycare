const JAZZ_ITEMS = [
  { href: '#/jazz', label: 'Book' },
  { href: '#/jazz/cory', label: 'Cory' },
  { href: '#/jazz/compose', label: 'Song' },
  { href: '#/method', label: 'Method' },
  { href: '#/piano/breath', label: 'Climb' },
  { href: '#/practice', label: 'Practice' },
] as const

const VIOLIN_ITEMS = [
  { href: '#/studio', label: 'Studio' },
  { href: '#/studio/practice', label: 'Practice' },
  { href: '#/bowings', label: 'Bowings' },
  { href: '#/path', label: 'Path' },
  { href: '#/nyssma', label: 'LISMA' },
  { href: '#/piano', label: 'Piano' },
  { href: '#/jazz', label: 'Jazz' },
] as const

export function isViolinChrome(path: string): boolean {
  return (
    path === '/studio' ||
    path === '/studio/practice' ||
    path === '/bowings' ||
    path === '/path' ||
    path === '/nyssma' ||
    path === '/piano' ||
    path.startsWith('/chapter/')
  )
}

function itemOn(href: string, path: string): boolean {
  const id = href.slice(1) || '/'
  if (href === '#/jazz') {
    return (
      path === '/' ||
      path === '/jazz' ||
      path.startsWith('/jazz/grammar') ||
      path.startsWith('/jazz/artist') ||
      path.startsWith('/jazz/v/') ||
      path === '/jazz/atlas' ||
      path === '/jazz/jury' ||
      path === '/jazz/book'
    )
  }
  if (href === '#/jazz/cory') return path.startsWith('/jazz/cory')
  if (href === '#/path') return path === '/path' || path.startsWith('/chapter/')
  if (href === '#/piano') return path === '/piano'
  if (href === '#/piano/breath') return path === '/piano/breath'
  if (href === '#/studio/practice' || href === '#/practice') {
    return path === '/practice' || path === '/studio/practice'
  }
  return path === id
}

export function Nav({ path }: { path: string }) {
  const violin = isViolinChrome(path)
  const items = violin ? VIOLIN_ITEMS : JAZZ_ITEMS
  return (
    <nav className={violin ? 'nav violin' : 'nav jazz-book'} aria-label={violin ? 'Violin studio' : 'Artist Harmony'}>
      {items.map((item) => (
        <a key={item.href} href={item.href} className={itemOn(item.href, path) ? 'on' : ''}>
          {item.label}
        </a>
      ))}
    </nav>
  )
}
