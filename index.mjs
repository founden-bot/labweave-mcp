#!/usr/bin/env node
// Labweave over stdio, for assistants that cannot take a web address. It offers the tools the hosted server
// (https://labweave.co/api/mcp) offers at that moment and passes each call on to it, so both always answer the same.
// It only reads: no key, no account, and nothing is stored on this computer.
import {McpServer, fromJsonSchema} from "@modelcontextprotocol/server"
import {StdioServerTransport} from "@modelcontextprotocol/server/stdio"

const endpoint = process.env.LABWEAVE_MCP_URL || "https://labweave.co/api/mcp"
const version = "2025-06-18"
let id = 0

async function ask(method, params) {
  const response = await fetch(endpoint, {
    method: "POST",
    headers: {"content-type": "application/json", accept: "application/json, text/event-stream", "mcp-protocol-version": version, "user-agent": "labweave-mcp/1.0"},
    body: JSON.stringify({jsonrpc: "2.0", id: ++id, method, params}),
    signal: AbortSignal.timeout(45000),
  })
  const body = await response.json().catch(() => null)
  if (body?.result) return body.result
  throw new Error(body?.error?.message || `Labweave answered ${response.status}. Try again in a minute.`)
}

const stop = error => { console.error("Labweave could not start: " + (error.cause?.code || error.message)); process.exit(1) }
const hosted = await ask("initialize", {protocolVersion: version, capabilities: {}, clientInfo: {name: "labweave-mcp", version: "1.0.0"}}).catch(stop)
const {tools} = await ask("tools/list", {}).catch(stop)
const server = new McpServer({name: "labweave", title: "Labweave", version: "1.0.0", websiteUrl: "https://labweave.co/assistants"}, {instructions: hosted.instructions})
for (const {name, title, description, inputSchema, annotations} of tools) {
  server.registerTool(name, {title, description, annotations, inputSchema: fromJsonSchema(inputSchema)}, async input => {
    try { return await ask("tools/call", {name, arguments: input}) }
    catch (error) { return {isError: true, content: [{type: "text", text: error.message}]} }
  })
}
await server.connect(new StdioServerTransport())
