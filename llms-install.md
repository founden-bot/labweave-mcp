# Installing Labweave MCP in Cline

Labweave provides two free, hosted, keyless Streamable HTTP MCP servers. No API key, account, or local build is required.

## 1. Add the servers to Cline MCP settings

Open Cline's `cline_mcp_settings.json` and add one or both entries under `mcpServers`:

```json
{
  "mcpServers": {
    "labweave": {
      "url": "https://labweave.co/api/mcp",
      "type": "streamableHttp",
      "disabled": false,
      "autoApprove": [
        "find_labs",
        "find_commercial_labs",
        "compare_lab_prices",
        "find_instrument_prices",
        "prepare_quote_request"
      ]
    },
    "labweave-companies": {
      "url": "https://labweave.co/api/mcp/companies",
      "type": "streamableHttp",
      "disabled": false
    }
  }
}
```

## 2. Verify the connection

Send a JSON-RPC `tools/list` request to verify live tools:

```bash
curl -s -X POST https://labweave.co/api/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

## 3. Available tools

- `find_labs`: Search US and European academic core facilities and research labs by experiment, technique, or region.
- `find_commercial_labs`: Compare 356 commercial biotech CROs across 14 service areas with published prices, turnaround times, accepted samples, and GLP/GMP/ISO standards.
- `compare_lab_prices`: Compare published external academic and commercial rates across 44+ wet-lab assays and 125+ core facility market benchmarks.
- `find_instrument_prices`: Look up real US federal and European public purchase prices and service contract benchmarks across 10,293 lab instrument records.
- `prepare_quote_request`: Generate a structured, prefilled Labweave commercial lab quote link (nothing is sent until the researcher reviews and submits).

## Documentation & Discovery

- Documentation: https://labweave.co/assistants
- OpenAPI 3.1: https://labweave.co/openapi.json
- MCP Server Card: https://labweave.co/.well-known/mcp/server-card.json
