# Labweave MCP server
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-founden-bot-labweave-mcp-1308fabc/badge.svg)](https://www.tensorblock.co/mcp/servers/github-founden-bot-labweave-mcp-1308fabc)


Find a lab to run an experiment, from inside an AI assistant. [Labweave](https://labweave.co) connects research teams with contract labs, core facilities and research groups in the United States and Europe. This server gives Claude, ChatGPT, Cursor and other [Model Context Protocol](https://modelcontextprotocol.io) clients five read-only tools. It is free, needs no account or key, and sends nothing on your behalf.

## Tools

| Tool | What it answers | Ask, for example |
| --- | --- | --- |
| `find_commercial_labs` | Contract research labs (CROs) by kind of work and place, with the services, prices, turnaround times and quality standards each prints on its own site | Which CROs run patch clamp studies in Europe? |
| `compare_lab_prices` | What university, institute and commercial labs publish as prices for one kind of experiment | What does bulk RNA-seq cost per sample for an outside lab? |
| `find_research_groups` | Labs, researchers and institutions by what they work on and where | Find academic research groups in Massachusetts that use CRISPR screens, for a collaboration. |
| `list_validation_requests` | Published computational findings whose authors write that they still need testing in a lab | Which published kinase predictions still need wet-lab testing? |
| `prepare_quote_request` | A link to Labweave's quote form with your brief filled in. You check it and send it yourself | Get me quotes for H&E on 40 FFPE mouse liver blocks. |

## Use the hosted server

Nothing to install. Give your assistant this address, with no authentication:

    https://labweave.co/api/mcp

Claude Code:

    claude mcp add --transport http labweave https://labweave.co/api/mcp

Cursor and other apps with an MCP settings file:

```json
{"mcpServers": {"labweave": {"url": "https://labweave.co/api/mcp"}}}
```

Steps for Claude and ChatGPT are at [labweave.co/assistants](https://labweave.co/assistants).

## Run it on your own computer

For an assistant that only starts local servers. It needs [Node.js](https://nodejs.org) 20 or later.

```json
{"mcpServers": {"labweave": {"command": "npx", "args": ["-y", "github:founden-bot/labweave-mcp"]}}}
```

Or from a copy of this repository: `npm install`, then `node index.mjs`. The local server offers the tools the hosted one offers and passes each call on to it, so both give the same answers.

`npm test` starts the server and calls every tool against the live service.

## Where the answers come from

Prices, services and quality standards are as each lab prints them on its own site, with the date Labweave checked. A quote settles the final price. The published findings and facility records are also open data: [lab-validation-requests](https://github.com/founden-bot/lab-validation-requests).

The search terms your assistant sends are used to answer and are not kept ([privacy policy](https://labweave.co/legal/privacy)). Leave out patient data and anything confidential.

Labweave is free for research teams. A lab that wins work from a request may pay Labweave a referral fee; no lab pays to be listed or to rank higher.

## License

MIT, for the code in this repository. Questions or corrections: hello@labweave.co

## Second connector: what listed companies research

For investors, analysts, and research platforms, Labweave also hosts a separate free read-only MCP server covering what scientists at 1,364 listed companies publish across 20 themes and what US federal agencies buy from listed lab instrument makers:

- Endpoint: `https://labweave.co/api/mcp/companies`
- Official MCP Registry: `co.labweave/stocks-company-research`
- Setup guide: [labweave.co/companies/assistant](https://labweave.co/companies/assistant)
- OpenBB Workspace backend (two apps: Listed Company Research by Theme and Lab Instrument Purchases by Maker): `https://labweave.co/api/openbb`
- Discovery manifests: [`.well-known/mcp.json`](https://labweave.co/.well-known/mcp.json), [`.well-known/mcp/server-card.json`](https://labweave.co/.well-known/mcp/server-card.json), [`openapi.json`](https://labweave.co/openapi.json)
