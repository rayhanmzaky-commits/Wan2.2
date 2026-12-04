// Merender animasi.html frame demi frame menjadi PNG/JPG, lalu digabung dengan ffmpeg.
// Pemakaian: node render.js <folder-keluaran> [fps]
const { chromium } = require('playwright')
const path = require('path')
const out = process.argv[2]
const fps = Number(process.argv[3] || 30)
const DURASI = 25
;(async () => {
  const b = await chromium.launch()
  const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 })
  const errs = []
  p.on('pageerror', (e) => errs.push(e.message))
  await p.goto('file://' + path.resolve(__dirname, 'animasi.html'))
  await p.evaluate(() => document.fonts.ready)
  const n = DURASI * fps
  for (let i = 0; i < n; i++) {
    await p.evaluate((t) => window.render(t), i / fps)
    await p.screenshot({ path: path.join(out, `f_${String(i).padStart(4, '0')}.jpg`), type: 'jpeg', quality: 92 })
  }
  console.log('frame:', n, 'error:', JSON.stringify(errs))
  await b.close()
})()
