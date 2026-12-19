import { readFileSync } from 'node:fs'
import { pathToFileURL } from 'node:url'

function encode(value) {
  if (value === undefined) return ['undefined']
  if (typeof value === 'number' && !Number.isFinite(value)) return ['number', String(value)]
  if (Object.is(value, -0)) return ['number', '-0']
  if (value === null || ['boolean', 'number', 'string'].includes(typeof value)) return value
  if (Array.isArray(value)) return ['array', value.map(encode)]
  if (typeof value === 'object' && Object.getPrototypeOf(value) === Object.prototype)
    return ['object', Object.entries(value).map(([k, v]) => [k, encode(v)])]
  throw new TypeError('Unsupported result. Use a native test.')
}

const api = await import(pathToFileURL(process.argv[2]))
const results = []
for (const [name, args] of JSON.parse(readFileSync(0, 'utf8'))) {
  const fn = api[name] ?? api.default?.[name]
  if (typeof fn !== 'function') throw new TypeError(name)
  let value
  try {
    value = await fn(...args)
  } catch (error) {
    results.push(error instanceof Error
      ? ['raise', error.constructor.name, error.name, encode(error.code), error.message]
      : ['raise', encode(error)])
    continue
  }
  results.push(['return', encode(value)])
}
process.stdout.write(JSON.stringify(results))
