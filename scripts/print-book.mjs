import { spawn, spawnSync } from 'node:child_process'
import { existsSync, mkdirSync, writeFileSync } from 'node:fs'
import { resolve } from 'node:path'

const outDir = resolve('public')
const dest = resolve(outDir, 'when-one-note-moves-vol1.pdf')
const raw = resolve('/tmp/when-one-note-moves-raw.pdf')
const url = process.env.BOOK_URL || 'http://127.0.0.1:5173/#/jazz/book'
const chrome =
  process.env.CHROME ||
  ['/usr/bin/google-chrome-stable', '/usr/bin/google-chrome', '/usr/local/bin/google-chrome'].find(
    (p) => existsSync(p),
  )
if (!chrome) throw new Error('google-chrome not found')

mkdirSync(outDir, { recursive: true })

const args = [
  '--headless=new',
  '--disable-gpu',
  '--no-first-run',
  '--no-default-browser-check',
  '--disable-extensions',
  '--hide-scrollbars',
  '--no-pdf-header-footer',
  '--virtual-time-budget=45000',
  `--print-to-pdf=${raw}`,
  url,
]

function run() {
  return new Promise((resolvePromise, reject) => {
    const child = spawn(chrome, args, { stdio: 'inherit' })
    child.on('error', reject)
    child.on('exit', (code) => {
      if (code === 0) resolvePromise()
      else reject(new Error(`chrome exit ${code}`))
    })
  })
}

await run()

const flatten = `
import pymupdf
src = pymupdf.open(${JSON.stringify(raw)})
dst = pymupdf.open()
for i in range(src.page_count):
    r = src[i].rect
    p = dst.new_page(width=r.width, height=r.height)
    p.show_pdf_page(p.rect, src, i)
dst.set_metadata({
    'title': 'When One Note Moves',
    'author': 'Piano with Lily',
    'subject': 'Jazz and cabaret composition at the piano — Volume I',
    'creator': 'Piano with Lily',
    'producer': 'Piano with Lily',
})
dst.save(${JSON.stringify(dest)}, garbage=4, deflate=True, clean=True, encryption=pymupdf.PDF_ENCRYPT_NONE)
print(dst.page_count)
`
const py = resolve('/tmp/flatten-book.py')
writeFileSync(py, flatten)
const fl = spawnSync('python3', [py], { encoding: 'utf8' })
if (fl.status !== 0) {
  console.error(fl.stderr)
  throw new Error('flatten failed')
}
console.log(`wrote ${dest} (${String(fl.stdout).trim()} pages)`)
