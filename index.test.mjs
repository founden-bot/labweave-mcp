// Starts the server as an assistant would and calls every tool against the live service.
import {test, after} from "node:test"
import assert from "node:assert/strict"
import {spawn} from "node:child_process"
import {createInterface} from "node:readline"
import {fileURLToPath} from "node:url"

const child = spawn(process.execPath, [fileURLToPath(new URL("index.mjs", import.meta.url))], {stdio: ["pipe", "pipe", "inherit"]})
after(() => child.kill())
const waiting = new Map()
let id = 0
createInterface({input: child.stdout}).on("line", line => { const m = JSON.parse(line); waiting.get(m.id)?.(m); waiting.delete(m.id) })
const send = message => child.stdin.write(JSON.stringify({jsonrpc: "2.0", ...message}) + "\n")
const ask = (method, params = {}) => new Promise(done => { waiting.set(++id, done); send({id, method, params}) })
const call = async (name, args) => { const {result} = await ask("tools/call", {name, arguments: args}); assert.ok(!result.isError, JSON.stringify(result).slice(0, 300)); return result.structuredContent }

test("starts and lists all eight tools, all read-only", async () => {
  const {result} = await ask("initialize", {protocolVersion: "2025-06-18", capabilities: {}, clientInfo: {name: "test", version: "1"}})
  assert.equal(result.serverInfo.name, "labweave")
  send({method: "notifications/initialized"})
  const {tools} = (await ask("tools/list")).result
  assert.deepEqual(tools.map(t => t.name).sort(), ["compare_lab_prices", "find_commercial_labs", "find_research_groups", "list_validation_requests", "look_up_instrument_prices", "look_up_test_prices", "prepare_quote_request", "prepare_test_request"])
  assert.ok(tools.every(t => t.annotations.readOnlyHint))
})
test("finds contract labs", async () => assert.ok((await call("find_commercial_labs", {service: "Electrophysiology"})).found > 0))
test("compares published prices", async () => assert.ok((await call("compare_lab_prices", {kind: "Bulk RNA-seq"})).facilities_found > 0))
test("looks up instrument prices", async () => {
  const answer = await call("look_up_instrument_prices", {instrument: "GC-MS"})
  assert.equal(answer.instruments[0].name, "GC-MS system")
  assert.ok(answer.instruments[0].asked_for_a_used_one.length > 0)
})
test("looks up lab test prices", async () => {
  const answer = await call("look_up_test_prices", {tests: ["Heavy metals in food and supplements"], place: "US"})
  assert.ok(answer.tests[0].prices[0].low > 0 && answer.tests[0].labs.length > 0)
})
test("finds research groups", async () => assert.ok((await call("find_research_groups", {concepts: [["cryo-EM"]], place: "Massachusetts"})).found > 0))
test("lists findings that need a lab", async () => assert.ok((await call("list_validation_requests", {})).found > 0))
test("prepares a request and sends nothing", async () => {
  const answer = await call("prepare_quote_request", {service: "Histology and spatial", brief: "H&E staining of 40 FFPE mouse liver blocks, one slide each, scans returned."})
  assert.match(answer.open_this_link, /^https:\/\/labweave\.co\/labs\/commercial\/histology-spatial(\?[^#]*)?#request\?/)
})
test("prepares a request for a lab test and sends nothing", async () => {
  const answer = await call("prepare_test_request", {tests: ["Heavy metals in food and supplements"], product: "A protein powder in 4 flavors", samples: "3 batches, by the end of March", where: "United States"})
  assert.match(answer.open_this_link, /^https:\/\/labweave\.co\/labs\/testing\/food-heavy-metals#ask\?/)
})
test("refuses a kind of work it does not know", async () => {
  const {result, error} = await ask("tools/call", {name: "find_commercial_labs", arguments: {service: "Nope"}})
  assert.ok(error || result.isError)
})
