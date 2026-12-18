#!/usr/bin/env node
// Render one prompt of this library on Seedance 2.5 through the eroq API.
// Node 18+, built-in fetch, no dependencies.
//
//   export EROQ_API_KEY=eroq_sk_...
//   node scripts/run.mjs --list                        # the ids (free)
//   node scripts/run.mjs orbit --dry-run               # print the request and its price, send nothing (free)
//   node scripts/run.mjs orbit                         # render it: 220 credits at 480p for 5 s
//   node scripts/run.mjs crane-up --resolution 720p
//   node scripts/run.mjs effect-clones --image https://example.com/picture.jpg
//
// Each entry of prompts.json carries the exact request body. Effect recipes need --image.
// Seedance 2.5 needs the Creator plan. Seedance refuses a photo of a real-looking person,
// as a first frame and as a reference: 400 content_blocked, nothing charged.
// POST /v1/videos/generations answers 202 with a job id; GET /v1/videos/generations/{id}
// is free and walks processing -> succeeded | failed. A failed render refunds itself.
// Docs: https://eroq.ai/docs/video
import { createWriteStream, readFileSync } from 'node:fs'
import { Readable } from 'node:stream'
import { pipeline } from 'node:stream/promises'
import { parseArgs } from 'node:util'

const API = `${(process.env.EROQ_API_URL || 'https://eroq.ai').replace(/\/$/, '')}/v1`
const LIBRARY = new URL('../prompts.json', import.meta.url)
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms))

const { values: opts, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    'list': { type: 'boolean' },
    'image': { type: 'string' },
    'resolution': { type: 'string' },
    'seconds': { type: 'string' },
    'aspect': { type: 'string' },
    'dry-run': { type: 'boolean' },
    'out': { type: 'string' },
  },
})

const entries = JSON.parse(readFileSync(LIBRARY, 'utf8')).prompts

async function call(method, path, body) {
  const key = process.env.EROQ_API_KEY
  if (!key) {
    console.error('Set EROQ_API_KEY first (an API key from your eroq account: https://eroq.ai/docs/authentication).')
    process.exit(1)
  }
  for (;;) {
    const res = await fetch(API + path, {
      method,
      headers: { 'Authorization': `Bearer ${key}`, ...(body ? { 'Content-Type': 'application/json' } : {}) },
      body: body ? JSON.stringify(body) : undefined,
    })
    if (res.status === 429) {
      const wait = Number(res.headers.get('retry-after') || 10)
      console.error(`rate limited, retrying in ${wait}s`)
      await sleep(wait * 1000)
      continue
    }
    const json = await res.json()
    if (res.status >= 400) {
      console.error(`HTTP ${res.status} ${json.error?.code}: ${json.error?.message}`)
      process.exit(1)
    }
    return json
  }
}

async function estimate(body) {
  const models = (await (await fetch(`${API}/models`)).json()).data ?? []
  const rate = models.find(m => m.id === body.model)?.video_pricing?.credits_per_second?.[body.resolution]
  const seconds = body.shots ? body.shots.reduce((sum, shot) => sum + shot.seconds, 0) : body.seconds
  return rate === undefined
    ? `${seconds} s at ${body.resolution}: see GET /v1/models for the rate`
    : `${seconds} s at ${body.resolution}: ${rate * seconds} credits (${rate} a second)`
}

if (opts.list || positionals.length === 0) {
  for (const entry of entries) console.log(`${entry.id.padEnd(22)} ${entry.type.padEnd(6)} ${entry.title}`)
  process.exit(0)
}

const entry = entries.find(e => e.id === positionals[0])
if (!entry) {
  console.error(`unknown id ${positionals[0]}: run with --list`)
  process.exit(1)
}

const body = { ...entry.body }
if (opts.resolution) body.resolution = opts.resolution
if (opts.seconds && !body.shots) body.seconds = Number(opts.seconds)
if (opts.aspect) body.aspect = opts.aspect
if (entry.type === 'effect' && !opts.image) {
  console.error(`${entry.id} is an effect recipe: pass the picture with --image URL`)
  process.exit(1)
}
if (opts.image) body.references = [opts.image]

console.log(JSON.stringify(body, null, 2))
console.log(await estimate(body))
if (opts['dry-run']) process.exit(0)

const started = await call('POST', '/videos/generations', body)
console.log(`job ${started.id}: ${started.usage?.credits_spent} credits spent, ${started.usage?.credits_remaining} left`)

let job
let lastPhase
for (;;) {
  await sleep(5000)
  job = await call('GET', `/videos/generations/${started.id}`)
  if (job.status === 'succeeded' || job.status === 'failed') break
  if (job.phase !== lastPhase) {
    lastPhase = job.phase
    console.log(`${started.id}: ${job.phase || job.status}`)
  }
}
if (job.status === 'failed') {
  console.error(`failed (${job.error?.code}): ${job.error?.message} - credits refunded`)
  process.exit(1)
}
if (!job.data?.length) {
  console.error('succeeded, but the file is no longer served: poll the job again for a fresh link')
  process.exit(1)
}
const path = opts.out || `${entry.id}.mp4`
const file = await fetch(job.data[0].url)
await pipeline(Readable.fromWeb(file.body), createWriteStream(path))
console.log(`saved ${path}`)
