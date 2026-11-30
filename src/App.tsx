import { useEffect, useState } from 'react'
import { isViolinChrome, Nav } from './components/Nav'
import { loadA4, saveA4 } from './lib/audio'
import { BowingsPage } from './pages/BowingsPage'
import { ChapterPage } from './pages/ChapterPage'
import { NyssmaPage } from './pages/NyssmaPage'
import { PathPage } from './pages/PathPage'
import { JazzArtist } from './pages/JazzArtist'
import { JazzCompose } from './pages/JazzCompose'
import { JazzGrammar } from './pages/JazzGrammar'
import { JazzCory } from './pages/JazzCory'
import { JazzAtlas } from './pages/JazzAtlas'
import { JazzBook } from './pages/JazzBook'
import { JazzHome } from './pages/JazzHome'
import { JazzJury } from './pages/JazzJury'
import { JazzLesson } from './pages/JazzLesson'
import { PianoBreath } from './pages/PianoBreath'
import { PianoPage } from './pages/PianoPage'
import { Practice } from './pages/Practice'
import { StudioHome } from './pages/StudioHome'
import { StudioMethod } from './pages/StudioMethod'

function readPath(): string {
  const h = window.location.hash.replace(/^#/, '')
  return h || '/'
}

export default function App() {
  const [path, setPath] = useState(readPath)
  const [a4, setA4] = useState(loadA4)

  useEffect(() => {
    const onHash = () => {
      setPath(readPath())
      window.scrollTo(0, 0)
    }
    window.addEventListener('hashchange', onHash)
    return () => window.removeEventListener('hashchange', onHash)
  }, [])

  const violin = isViolinChrome(path)
  const chapterMatch = path.match(/^\/chapter\/(\d+)$/)
  const chapterN = chapterMatch ? Number(chapterMatch[1]) : null
  const grammarMatch = path.match(/^\/jazz\/grammar\/([a-z0-9-]+)$/)
  const artistMatch = path.match(/^\/jazz\/artist\/([a-z0-9-]+)$/)
  const volumeMatch = path.match(/^\/jazz\/v\/([a-z0-9-]+)$/)

  let page = <JazzBook />
  if (path === '/studio') page = <StudioHome />
  else if (path === '/method') page = <StudioMethod />
  else if (path === '/practice' || path === '/studio/practice') page = <Practice a4={a4} />
  else if (path === '/bowings') page = <BowingsPage />
  else if (path === '/path') page = <PathPage />
  else if (path === '/nyssma') page = <NyssmaPage />
  else if (path === '/piano') page = <PianoPage />
  else if (path === '/piano/breath') page = <PianoBreath />
  else if (path === '/jazz') page = <JazzHome />
  else if (path === '/' || path === '/jazz/book') page = <JazzBook />
  else if (path === '/jazz/cory/print') page = <JazzCory mode="print" />
  else if (path === '/jazz/cory') page = <JazzCory />
  else if (path === '/jazz/compose') page = <JazzCompose />
  else if (path === '/jazz/atlas') page = <JazzAtlas />
  else if (path === '/jazz/jury') page = <JazzJury />
  else if (volumeMatch) page = <JazzLesson id={volumeMatch[1]} />
  else if (grammarMatch) page = <JazzGrammar id={grammarMatch[1]} />
  else if (artistMatch) page = <JazzArtist id={artistMatch[1]} />
  else if (chapterN) page = <ChapterPage n={chapterN} />

  function pickA4(hz: number) {
    saveA4(hz)
    setA4(hz)
  }

  return (
    <div className={path === '/jazz/book' ? 'app book-mode' : 'app'}>
      <header className="top">
        <a className="brand" href={violin ? '#/studio' : '#/'}>
          {violin ? 'Studio Kim' : 'Artist Harmony'}
          <small>{violin ? 'Violin · LISMA' : 'When One Note Moves · Vol. I'}</small>
        </a>
        <div className="a4" role="group" aria-label="A4 reference">
          <button type="button" className={a4 === 440 ? 'on' : ''} onClick={() => pickA4(440)}>
            A440
          </button>
          <button type="button" className={a4 === 442 ? 'on' : ''} onClick={() => pickA4(442)}>
            A442
          </button>
        </div>
      </header>
      {page}
      <Nav path={path} />
    </div>
  )
}
