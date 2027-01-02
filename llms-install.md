# Installing Labweave MCP in Cline, Claude, and Cursor

Labweave provides three free, hosted, keyless Streamable HTTP MCP servers. No API key, account, or local build is required.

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
    },
    "labweave-us-labs": {
      "url": "https://labweave.co/api/mcp/join",
      "type": "streamableHttp",
      "disabled": false,
      "autoApprove": [
        "search_us_funded_labs",
        "find_summer_reu_programs",
        "find_postdoc_fellowships",
        "look_up_us_scientist_pay"
      ]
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

## 4. Available tools on `https://labweave.co/api/mcp/join` (US Research Labs, Summer 2027 REUs & Fellowships)

- `search_us_funded_labs`: Search 10,074 US university research groups holding active NSF grants running to 2028+ by PI name, research topic, university, US state, STEM field, or trainee level (`postdoc` / `phd`).
- `find_summer_reu_programs`: Search 199 primary-source verified Summer 2027 NSF REU Sites (145 with upcoming closing dates) and paid Summer 2027 programs by closing month (`01`/`02`/`03`), field, state, stipend, housing, or eligibility beyond US citizens.
- `find_postdoc_fellowships`: Check upcoming 2027 postdoctoral fellowships with closing dates, eligibility rules, and host-commitment requirements.
- `look_up_us_scientist_pay`: Look up US postdoc and scientist salary ranges by employer from US Department of Labor wage filings alongside the NIH postdoc pay scale.

Keyless plain JSON alternatives: `https://labweave.co/api/labs/join/search?q=neuroscience&state=CA&kind=all` and `https://labweave.co/labs/join/reu/programs.json`.
