import { spawn } from 'node:child_process'
import { existsSync, mkdirSync } from 'node:fs'
import { resolve } from 'node:path'

const outDir = resolve('public')
const dest = resolve(outDir, 'when-one-note-moves-vol1.pdf')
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
  `--print-to-pdf=${dest}`,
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
console.log(`wrote ${dest}`)
