# Installing Labweave MCP in Cline, Claude, and Cursor

Labweave provides two free, hosted, keyless Streamable HTTP MCP servers. No API key, account, or local build is required.

## 1. Add the servers to Cline (`cline_mcp_settings.json`), Claude, or Cursor

```json
{
  "mcpServers": {
    "labweave": {
      "url": "https://labweave.co/api/mcp",
      "type": "streamableHttp",
      "disabled": false,
      "autoApprove": [
        "find_lab_space",
        "find_commercial_labs",
        "compare_lab_prices",
        "look_up_test_prices",
        "look_up_instrument_prices",
        "find_research_groups",
        "list_validation_requests",
        "prepare_quote_request",
        "prepare_test_request"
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

```bash
curl -s -X POST https://labweave.co/api/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}'
```

## 3. Available tools on `https://labweave.co/api/mcp`

- `find_lab_space`: Filter 140 verified US and European shared wet labs and biotech incubators by city/cluster (Boston/Cambridge, Bay Area, San Diego, London/Oxford, Leiden/Amsterdam), biosafety level (`BSL-1` / `BSL-2`), max monthly bench price, currency, and included equipment.
- `find_commercial_labs`: Search 356 US and European commercial CROs by service area, location, turnaround time, and quality standards.
- `compare_lab_prices`: Compare published external prices across 966 US and European university core facilities and commercial CROs for 44 assays (RNA-seq, cryo-EM, NMR, proteomics, antibodies, histology, and more), with links to the free 3-lab Excel sample and $29 Verified Facility Shortlist workbook (`https://labweave.co/labs/compare/shortlist`).
- `look_up_test_prices`: Look up published lab testing prices for food, supplements, materials, water, soil, and consumer products.
- `look_up_instrument_prices`: Benchmark new and refurbished laboratory instrument prices across 10,295 public purchase records.
- `find_research_groups`: Find academic labs, PIs, and institutions by research topic or method for collaborations.
- `list_validation_requests`: Browse published computational findings seeking wet-lab validation.
- `prepare_quote_request` & `prepare_test_request`: Generate a prefilled `labweave.co` quote form link without sending anything automatically.

## 4. Open datasets (CC BY 4.0)

- **140 US & EU Shared Wet Labs & Biotech Incubators (2027):** https://doi.org/10.5281/zenodo.25825373
- **Live directory & $29 Verified Facility Shortlist (.xlsx):** https://labweave.co/labs/space and https://labweave.co/labs/compare/shortlist
