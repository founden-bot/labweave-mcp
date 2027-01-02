# Labweave MCP server
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-founden-bot-labweave-mcp-1308fabc/badge.svg)](https://www.tensorblock.co/mcp/servers/github-founden-bot-labweave-mcp-1308fabc)


[![Labweave MCP server](https://glama.ai/mcp/servers/founden-bot/labweave-mcp/badges/score.svg)](https://glama.ai/mcp/servers/founden-bot/labweave-mcp)

> **Interactive Q1 2027 Wet-Lab Stack & Budget Tools (Labweave):** [4-Sheet Verified Facility & Wet-Lab Shortlist Excel ($29 once, free 3-lab sample)](https://labweave.co/labs/compare/shortlist?utm_source=github) | [140 US/EU Shared Wet-Lab Space Rates](https://labweave.co/labs/space?utm_source=github) | [Interactive Q1 2027 Estimator (GitHub Pages)](https://founden-bot.github.io/labweave-mcp/) | [AI Experiment Validation Planner (free, no account)](https://labweave.co/labs/plan?utm_source=github) | [33 Cost Calculators](https://labweave.co/labs/cost-calculator?utm_source=github)


Find a lab to run an experiment, from inside an AI assistant. [Labweave](https://labweave.co) connects research teams with contract labs, core facilities and research groups in the United States, Europe and elsewhere. This server gives Claude, ChatGPT, Cursor and other [Model Context Protocol](https://modelcontextprotocol.io) clients nine read-only tools (including `find_lab_space`). The tools are free, need no account or key, and send nothing on your behalf. An agent that may act for you can [send a quote request](#let-an-agent-send-the-request) once you say yes.


## Q1 2027 Interactive Google Colab Notebooks & Zenodo DOIs

- **Q1 2027 Biotech Lab Rates, CRO Assays & Federal LIMS Benchmark (503 cores, 210 LIMS awards):** [Open in Google Colab](https://colab.research.google.com/github/founden-bot/biotech-lab-rates-2027/blob/main/notebooks/Q1_2027_Biotech_Lab_Rates_Benchmark.ipynb) | [Zenodo DOI 10.5281/zenodo.25897408](https://doi.org/10.5281/zenodo.25897408) | [Live Shortlist](https://labweave.co/labs/compare/shortlist?utm_source=github&utm_medium=readme&utm_campaign=q1_2027_colab)
- **2027 Postdoc Fellowships (12 Rounds) & Published US Postdoc Pay Scales (4,696 DOL filings):** [Open in Google Colab](https://colab.research.google.com/github/founden-bot/us-scientist-salaries/blob/main/notebooks/2027_Postdoc_Fellowships_and_US_Pay_Scales.ipynb) | [Zenodo DOI 10.5281/zenodo.25891750](https://doi.org/10.5281/zenodo.25891750) | [Live Fellowship Tracker](https://labweave.co/labs/join/fellowships?utm_source=github&utm_medium=readme&utm_campaign=q1_2027_colab)
- **Q1 2027 Commercial Lab Test Prices & Experiment Cost Calculators (624 printed prices, 175 labs):** [Open in Google Colab](https://colab.research.google.com/github/founden-bot/lab-test-prices/blob/main/notebooks/Q1_2027_Commercial_Lab_Test_Prices.ipynb) | [Zenodo DOI 10.5281/zenodo.25700530](https://doi.org/10.5281/zenodo.25700530) | [Live Commercial Test Comparisons](https://labweave.co/labs/testing?utm_source=github&utm_medium=readme&utm_campaign=q1_2027_colab) | [33 Cost Calculators](https://labweave.co/labs/cost-calculator?utm_source=github&utm_medium=readme&utm_campaign=q1_2027_colab)
- **Keyless MCP Directory Mirrors:** [Official MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers?search=co.labweave) | [Glama (`us-research-labs`)](https://glama.ai/mcp/connectors/co.labweave/us-research-labs) | [Agent Nexus (`us-research-labs`)](https://agentnexus.app/registry/labweave-us-research-labs-reus-fellowships-mcp)

## Q1 2027 Shared Wet-Lab Bench Space & Verified Facility Shortlist (New)

![Q1 2027 Published Monthly Bench Rent Across Top US & EU Biotech Clusters](assets/q1-2027-biotech-wet-lab-bench-rent.png)

- **140 US & European Shared Wet Labs and Biotech Incubators (CC BY 4.0):** [CSV](datasets/us-eu-shared-wet-lab-spaces-2027.csv) · [JSON](datasets/us-eu-shared-wet-lab-spaces-2027.json) · [Live Directory](https://labweave.co/labs/space?utm_source=github&utm_medium=readme&utm_campaign=q1_2027_wet_lab_space)
  - 46 facilities with published bench, shared bench, or private lab pricing (Boston/Cambridge $750-$3,800/mo, Bay Area $500-$1,600/mo, San Diego $1,246-$1,800/mo, London GBP 2,000/mo, Amsterdam EUR 785-875/mo), 45 verified BSL-2/CL2 spaces, and 3 free 6-month residency programs (LabCentral 700 Main Street, Stevenage Bioscience Catalyst Lab Hotel, CoLab Discovery Park).
  - Query live via the keyless `/api/mcp` tool `find_lab_space` (filter by `city` or cluster, `biosafety` BSL-1/BSL-2, `max_bench_price`, `currency`, and `equipment`).
- **Verified Facility Shortlist (.xlsx, $29 one-time, free 3-lab Core + CRO Excel sample):** [labweave.co/labs/compare/shortlist](https://labweave.co/labs/compare/shortlist?utm_source=github&utm_medium=readme&utm_campaign=q1_2027_wet_lab_space)
  - Compare 966 US and European university core facilities and commercial CROs across 44 external assays (RNA-seq, cryo-EM, NMR, proteomics, custom antibodies, kinase profiling, histology, and more) in a 3-sheet procurement workbook (ranked facility shortlist, published rate lines, and 14-point pre-PO checklist).

## US research labs (10,074 NSF groups 2028+), Summer 2027 REUs & fellowships MCP

Connect Claude, ChatGPT, or any MCP client to **`https://labweave.co/api/mcp/join`** (free, read-only, no API key or account) to search academic US research labs by PI name or topic:

- **`search_us_funded_labs`**: Search **10,074 US university research groups** holding active NSF grants through **2028+** across 18 STEM fields by PI name, topic, university, US state, field, or trainee level (`postdoc` / `phd`).
- **`find_summer_reu_programs`**: Search **199 primary-source verified Summer 2027 NSF REU Sites** (145 with upcoming 2027 closing dates) and paid Summer 2027 programs by closing month (`01`/`02`/`03`), field, state, stipend, housing, or eligibility beyond US citizens.
- **`find_postdoc_fellowships`**: Search upcoming **2027 postdoctoral fellowships** (Branco Weiss Jan 15, EMBO Jan 22, Jane Coffin Childs Feb 1, SNSF Feb 2, Damon Runyon Mar 15) with host rules and eligibility windows.
- **`look_up_us_scientist_pay`**: Look up US university, institute, and biotech postdoc and scientist salaries from Department of Labor wage filings plus the NIH postdoc scale.

No MCP client? Query the same records directly over plain keyless JSON:
- `https://labweave.co/api/labs/join/search?q=evolution&state=CA&who=postdoc`
- `https://labweave.co/labs/join/reu/programs.json` (all 199 Summer 2027 NSF REUs, CC BY 4.0)
- Browse interactively: [Summer 2027 REU Deadlines](https://labweave.co/labs/join/reu?utm_source=github&utm_medium=readme&utm_campaign=us_labs_mcp) · [10,074 NSF-Funded US Groups](https://labweave.co/labs/join/nsf-grants?utm_source=github&utm_medium=readme&utm_campaign=us_labs_mcp) · [AI Assistant Setup](https://labweave.co/labs/join/assistant?utm_source=github&utm_medium=readme&utm_campaign=us_labs_mcp) · [7-Sheet Excel Application Tracker](https://labweave.co/labs/join/tracker?utm_source=github&utm_medium=readme&utm_campaign=us_labs_mcp)

## Commercial lab prices for research budgets

[Download the pricing data in JSON](https://founden-bot.github.io/labweave-mcp/commercial-lab-prices-2026-12-27.json) · [NMR comparison in CSV](https://founden-bot.github.io/labweave-mcp/nmr-lab-prices-2026-12-27.csv) · [Browse contract labs](https://labweave.co/labs/commercial?utm_source=github&utm_medium=readme&utm_campaign=cro_comparison)

As of 28 December 2026 the live directory covers 356 commercial labs (166 US, 157 Europe), with published prices for 61 and stated turnaround times for 115 (the 27 December snapshot below holds 306 labs: 52 priced, 111 timed, 114 with sample/equipment details). These groups overlap. The file groups examples by 14 services and 87 test categories and retains each rate’s billing unit, terms and source where available. Missing prices are unknown.

For example, NuMega Resonance Labs lists routine proton NMR at $53 per sample. Process NMR Associates lists $95 per sample without interpretation. Ask what each rate includes before comparing totals. Use `compare_lab_prices` with `{"kind":"NMR"}` in an MCP client for the current results.

[Plan a study](https://labweave.co/labs/plan?utm_source=github&utm_medium=readme&utm_campaign=cro_comparison) or [compare subscription options](https://labweave.co/pricing?utm_source=github&utm_medium=readme&utm_campaign=cro_comparison#plans). The data files above are free under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cite Labweave, the snapshot date and the listed pricing sources.

## AI Experiment Validation Planner, Python CLI, R Client & Colab Notebook

Turn an AI prediction, computational biology finding, or hypothesis into an ordered wet-lab validation plan matched to contract labs and university core facilities. Check available prices, timing and capabilities before you request a quote.

- **Interactive web planner (free, no account):** [labweave.co/labs/plan](https://labweave.co/labs/plan)
- **One-click Google Colab notebook:** [Open in Google Colab](https://colab.research.google.com/github/founden-bot/labweave-mcp/blob/main/examples/ai_finding_to_wet_lab_budget.ipynb)
- **Self-serve Pro ($19/mo or $190/yr) and Lab Team ($59/mo or $590/yr) workspace plans** (saved plans, Word `.doc` and Excel `.csv` grant budget exports, read-only lab share links): [labweave.co/pricing#plans](https://labweave.co/pricing#plans)

![Typical wet-lab validation turnaround and published prices across US and European CROs and university core facilities](https://raw.githubusercontent.com/founden-bot/labweave-mcp/main/assets/planner-workflow-2026.png)

### Python client & CLI (zero dependencies)

```bash
pip install labweave
# Or latest from GitHub:
# pip install git+https://github.com/founden-bot/labweave-mcp.git

# Generate a wet-lab validation plan from the terminal
labweave plan "Our generative model designed a nanobody targeting HER2 and we want binding affinity and cell-line validation."

# Export directly to CSV for a grant justification or lab procurement sheet
labweave plan "RNA-seq suggests gene X drives MEK inhibitor resistance in melanoma lines." --csv > validation_plan.csv

# Query published core facility prices and commercial CROs directly via MCP
labweave prices "Single-cell RNA-seq" --place US
labweave labs "Structure and binding" --place EU
```

Or import in Python (`examples/validate_ai_finding.py`):

```python
from labweave import plan_validation, compare_lab_prices, find_commercial_labs

plan = plan_validation("Our model predicts knocking out TREM2 raises microglial phagocytosis in human iPSC-derived microglia.")
```

### R / Bioconductor client

See [`examples/labweave_client.R`](examples/labweave_client.R) for `labweave_plan()` and `labweave_mcp()` using standard `httr2` and `jsonlite`.

### Direct REST API (no key required)

```bash
curl -s -X POST https://labweave.co/api/plan \
  -H "Content-Type: application/json" \
  -d '{"brief":"Our model predicts knocking out TREM2 raises microglial phagocytosis in human iPSC-derived microglia."}'
```

## Q1 2027 AI-to-Wet-Lab Benchmarks: Tools, Instruments & Published Pricing

Labweave focuses on **AI-accelerated research**: connecting computational-biology, biotech, and academic R&D teams with the exact university core facilities and commercial CROs that run the wet-lab experiments behind AI-generated findings, with published pricing indications and the instruments and workflows each lab runs together.

| Validation Workflow | Instruments & Wet-Lab Stack | Published Indicative Range (US/EU) | Typical Turnaround | Interactive Tool |
| --- | --- | --- | --- | --- |
| Bulk RNA-seq (DE & pathway confirmation) | Poly-A / ribo-depletion prep + Illumina NovaSeq X Plus (20-30M PE150 reads) | $190 to $460 / sample (external academic & commercial) | 2 to 4 weeks | [RNA-seq Calculator](https://labweave.co/labs/cost-calculator/rna-seq?utm_source=pypi) |
| Single-cell RNA-seq (scRNA-seq) | 10x Genomics Chromium GEM-X + Illumina NovaSeq sequencing | $1,900 to $3,350 / sample (prep + lane) | 3 to 5 weeks | [Single-cell Calculator](https://labweave.co/labs/cost-calculator/single-cell-rna-seq?utm_source=pypi) |
| De novo protein & antibody validation | Automated cell-free / CHO expression + BLI / Biacore / Carterra SPR binding | $49 to $159 / construct (expression & SPR binding) | 2 to 4 weeks | [Antibody & Protein CROs](https://labweave.co/labs/commercial/antibodies-proteins?utm_source=pypi) |
| Quantitative proteomics (LC-MS/MS) | Trypsin digest + Thermo Orbitrap Astral / Bruker timsTOF DIA-PASEF | $150 to $450 / sample | 2 to 4 weeks | [Proteomics Prices](https://labweave.co/labs/prices/proteomics?utm_source=pypi) |
| Structural biology (X-ray / Cryo-EM) | Automated crystallization / Vitrobot grid prep + Synchrotron / Titan Krios | $300 to $1,200 / small-molecule structure | 2 to 6 weeks | [X-ray Crystallography Rates](https://labweave.co/labs/prices/x-ray-crystallography?utm_source=pypi) |
| Spatial transcriptomics | 10x Visium HD / Xenium / NanoString CosMx + H&E imaging | $2,500 to $8,500 / slide or capture area | 3 to 6 weeks | [Spatial Pricing Guide](https://labweave.co/blog/spatial-transcriptomics-cost?utm_source=pypi) |

- **Free account (`$0`)**: Run unlimited AI validation plans, bookmark labs, and save your first validation plan at [labweave.co/labs/plan](https://labweave.co/labs/plan?utm_source=pypi).
- **Pro (`$19/mo` or `$190/yr`)**: Unlimited saved validation plans + one-click Word (`.doc`) and Excel (`.csv`) grant-budget exports across all 33 cost calculators, 44 published rate sheets, and commercial lab shortlists ([Start Pro](https://labweave.co/pricing?utm_source=pypi#plans)).
- **Lab Team (`$59/mo` or `$590/yr`)**: Everything in Pro + read-only share links for PIs, lab managers, and procurement review ([Start Lab Team](https://labweave.co/pricing?utm_source=pypi#plans)).

## Tools

| Tool | What it answers | Ask, for example |
| --- | --- | --- |
| `find_commercial_labs` | Contract research labs (CROs) by kind of work and place, with the services, prices, turnaround times and quality standards each prints on its own site | Which CROs run patch clamp studies in Europe? |
| `compare_lab_prices` | What university, institute and commercial labs publish as prices for one kind of experiment | What does bulk RNA-seq cost per sample for an outside lab? |
| `look_up_test_prices` | What labs charge to test a product, a material, a drug candidate, water or soil, and what a safety study costs, with each lab's method, turnaround time and sample size | What does it cost to test a hot sauce for heavy metals and Salmonella? |
| `look_up_instrument_prices` | New purchase prices, used asking prices and service costs where available | What are typical asking prices for a used GC-MS system? |
| `find_research_groups` | Labs, researchers and institutions by what they work on and where | Find academic research groups in Massachusetts that use CRISPR screens, for a collaboration. |
| `list_validation_requests` | Published computational findings whose authors write that they still need testing in a lab | Which published kinase predictions still need wet-lab testing? |
| `prepare_quote_request` | A link to Labweave's quote form with your brief filled in. You check it and send it yourself | Get me quotes for H&E on 40 FFPE mouse liver blocks. |
| `prepare_test_request` | A link to Labweave's form for a lab test, filled in. You check it and send it yourself | Get me prices from labs to test 3 batches of my protein powder for heavy metals. |

## Use the hosted server

Nothing to install. Give your assistant this address, with no authentication:

    https://labweave.co/api/mcp

Claude Code:

    claude mcp add --transport http labweave https://labweave.co/api/mcp

Or install it as a Claude Code plugin, together with a skill that budgets lab work and checks a quote you hold:

```
/plugin marketplace add founden-bot/labweave-mcp
/plugin install labweave@labweave
```

The skill alone is the folder [`plugins/labweave/skills/labweave`](plugins/labweave/skills/labweave). It follows the open [Agent Skills](https://agentskills.io) format, so other agents that read skills can use it too.

Cursor and other apps with an MCP settings file:

```json
{"mcpServers": {"labweave": {"url": "https://labweave.co/api/mcp"}}}
```

Steps for Claude and ChatGPT are at [labweave.co/assistants](https://labweave.co/assistants).

## Let an agent send the request

The tools above only prepare a link. An agent that can call an address can send the request itself. Check it first with `dry_run`, which sends and keeps nothing:

```bash
curl -s https://labweave.co/api/quote-requests \
  -H "Content-Type: application/json" \
  -d '{"service":"Sequencing","work":"Bulk RNA-seq of 24 mouse liver samples, 30 million paired reads each, with a count table and the raw files.","count":"24","name":"Your name","email":"you@example.com","dry_run":true}'
```

Once you have read the request and want it sent, the agent leaves out `dry_run` and adds `"approved": true`. `GET https://labweave.co/api/quote-requests` describes every field, and [labweave.co/assistants](https://labweave.co/assistants#agents) has a text to give your agent.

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

For investors, analysts, and research platforms, Labweave also hosts a separate free read-only MCP server covering what scientists at 4,189 listed companies (1,675 active on the free MCP and OpenBB feeds, 3.32 million peer-reviewed papers) publish across 20 themes and what US federal agencies buy from listed lab instrument makers:

- Endpoint: `https://labweave.co/api/mcp/companies`
- Official MCP Registry: `co.labweave/stocks-company-research`
- Setup guide: [labweave.co/companies/assistant](https://labweave.co/companies/assistant)
- OpenBB Workspace backend (two apps: Listed Company Research by Theme and Lab Instrument Purchases by Maker): `https://labweave.co/api/openbb`
- Discovery manifests: [`.well-known/ai-catalog.json`](https://labweave.co/.well-known/ai-catalog.json), [`.well-known/ard.json`](https://labweave.co/.well-known/ard.json), [`.well-known/mcp.json`](https://labweave.co/.well-known/mcp.json), [`.well-known/mcp/server-card.json`](https://labweave.co/.well-known/mcp/server-card.json), [`openapi.json`](https://labweave.co/openapi.json)
- A2A Agent Card: https://labweave.co/.well-known/agent-card.json

## Related Labweave open data and registries

- [Compare labs across 44 experiments (pricing, turnaround, accepted samples)](https://labweave.co/labs/compare)
- [Q1 2027 Lab Pricing Summary (Zenodo DOI 10.5281/zenodo.25637917)](https://doi.org/10.5281/zenodo.25637917)
- [ELIXIR bio.tools Lab Comparator (labweave_lab_comparator)](https://bio.tools/labweave_lab_comparator)
- [FAIRsharing open database record (9566)](https://fairsharing.org/9566)
- [Figshare Q1 2027 Lab Pricing Summary (DOI 10.6084/m9.figshare.35494204)](https://doi.org/10.6084/m9.figshare.35494204)
- [Lab equipment prices, used/benchtop comparisons & grant budget calculator](https://labweave.co/labs/instruments/used)
- Note: `find_commercial_labs` and `compare_lab_prices` return verified `accepted_samples`, `models`, `assay_formats`, and `comparison_page` fields for Q1 2027 experiment scoping.
- [Postman Public API Network (OpenAPI collection)](https://www.postman.com/labweave-5034133/labweave/collection/dwmvatm/labweave-scientific-lab-pricing-api)

## Additional Discovery & Guides

- DEV.to Technical Tutorial: https://dev.to/labweave/querying-live-research-core-facility-prices-and-listed-company-rd-pipelines-via-mcp-no-api-key-535c
- DEV.to Data Analysis (Core Facility Commercial Markups & 4,189 Listed Companies): https://dev.to/labweave/us-core-facility-commercial-markups-10x-vs-27x-and-corporate-rd-output-across-4189-listed-2lf1
- Hashnode Engineering Guide (OpenBB + MCP + Federal Instrument Data): https://labweave.hashnode.dev/benchmarking-public-biotech-and-life-science-r-d-pipelines-with-openbb-workspace-mcp-and-federal-instrument-data
- 33 Interactive Experiment Cost Calculators: https://labweave.co/labs/cost-calculator

## Listings

- **mcpservers.org (Company Research):** https://mcpservers.org/servers/labweave-co-companies-assistant

- **Company Research Exposure (4,189 Listed Companies, 3.32M Papers, CC BY 4.0):** [Zenodo DOI 10.5281/zenodo.25631233](https://doi.org/10.5281/zenodo.25631233) | [20 theme rankings](https://labweave.co/companies)
- **33-Experiment US Core Cost Models (CC BY 4.0):** [Zenodo DOI 10.5281/zenodo.25644067](https://doi.org/10.5281/zenodo.25644067) | [Figshare DOI 10.6084/m9.figshare.35494606](https://doi.org/10.6084/m9.figshare.35494606) | [Interactive calculators](https://labweave.co/labs/cost-calculator)
- **G2 Official Product Profile:** https://www.g2.com/products/labweave
- **French CIR 2,932 Approved Research Labs (CC BY 4.0):** [Zenodo DOI 10.5281/zenodo.25644399](https://doi.org/10.5281/zenodo.25644399) | [French CIR directory](https://labweave.co/fr/agrement-cir)
- **awesome-mcp-servers (merged PR #1883):** https://github.com/Sagargupta16/awesome-mcp-servers/pull/1883
- **Mass Spectrometer Downtime & Service Contract Benchmarks (522 contracts, 66 repairs):** https://labweave.co/blog/mass-spectrometer-downtime-and-service-cost | [21-instrument downtime calculator](https://labweave.co/labs/instruments/downtime?utm_source=github&utm_medium=readme&utm_campaign=q1_2027_instruments) | [Benchtop mass spectrometer prices (13 US purchases)](https://labweave.co/labs/instruments/benchtop-mass-spectrometers?utm_source=github&utm_medium=readme&utm_campaign=q1_2027_instruments)
- **High-Content Screening System Costs (under $200k to $1.25M):** https://labweave.co/blog/high-content-imager-cost

- **AI Experiment Validation Planner (Zenodo Software DOI 10.5281/zenodo.25647998):** https://doi.org/10.5281/zenodo.25647998 | [ELIXIR bio.tools (`labweave_validation_planner`)](https://bio.tools/labweave_validation_planner) · [Academic Lab Comparator (`bio.tools/labweave_academic_lab_finder`)](https://bio.tools/labweave_academic_lab_finder) | [Web planner](https://labweave.co/labs/plan) | [Pro & Lab Team plans](https://labweave.co/pricing#plans)

- DEV.to AI Experiment Validation Planner Tutorial: https://dev.to/labweave/from-ai-prediction-to-wet-lab-validation-plan-open-python-cli-colab-notebook-and-keyless-mcp-for-12g0
- Hashnode AI-Accelerated Wet-Lab Validation Workflow Guide: https://labweave.hashnode.dev/ai-accelerated-wet-lab-validation-workflows-mapping-predictions-to-226-us-eu-cros-core-prices-and-q1-grant-budgets


## Grant-ready Word & Excel exports

Self-serve Pro ($19/mo) and Lab Team ($59/mo) plans at [labweave.co/pricing](https://labweave.co/pricing#plans) unlock one-click Word (`.doc`) and Excel (`.csv`) exports across saved AI validation plans, all 33 [experiment cost calculators](https://labweave.co/labs/cost-calculator), and all 44 [published rate sheets](https://labweave.co/labs/prices).

## Free Workspace & Self-Serve Pro / Lab Team Plans

- **Free (no account required):** Run the [AI Experiment Validation Planner](https://labweave.co/labs/plan), compare [contract labs and core facilities](https://labweave.co/labs/compare), use all [33 experiment cost calculators](https://labweave.co/labs/cost-calculator), and query the keyless MCP server (`https://labweave.co/api/mcp`).
- **Free account (instant signup, no card):** Save your first AI validation plan plus unlimited lab and researcher shortlists across sessions.
- **Pro ($19/mo or $190/yr):** Unlimited saved validation plans plus one-click Word (`.doc`) and Excel (`.csv`) grant-ready exports across saved plans, all 33 cost calculators, all 44 rate sheets, side-by-side lab comparisons, and journal finder shortlists.
- **Lab Team ($59/mo or $590/yr):** Everything in Pro plus read-only share links for PIs, lab managers, and procurement ([Pricing](https://labweave.co/pricing#plans)).


## Q1 2027 Commercial CRO Directory (306 labs worldwide)

- Interactive filterable directory (pricing indications, stated turnaround, GLP/GMP/ISO standards, accepted samples, and mutual-consent quote matching): https://labweave.co/labs/commercial?utm_source=github
- Open CSV & JSON dataset (CC BY 4.0, 306 CROs across 14 experiment areas): https://doi.org/10.5281/zenodo.25668798
- Commercial labs and CROs (free, non-exclusive referral terms): https://labweave.co/labs/for-providers?utm_source=github

- **Q1 2027 306-CRO Directory (Figshare DataCite DOI, CC BY 4.0):** https://doi.org/10.6084/m9.figshare.35496832.v1 ([public dataset](https://figshare.com/articles/dataset/Untitled_Item/35496832))
- **Q1 2027 306-CRO Transparency Benchmark Article (DEV.to):** https://dev.to/labweave/q1-2027-commercial-biotech-cro-directory-pricing-indications-turnaround-times-and-glpgmpiso-4il2


## Q1 2027 Lab Instrument Service Contracts & Commercial Materials Analysis

- **US Lab Instrument Service-Contract Benchmarks (3,910 federal awards, 82 instrument classes):** https://labweave.co/labs/instruments/service-contracts?utm_source=github&utm_medium=readme&utm_campaign=service_q1_2027 | [Zenodo DOI 10.5281/zenodo.25740312](https://doi.org/10.5281/zenodo.25740312) | [Offline Excel renewal comparison workbook](https://github.com/founden-bot/lab-instrument-prices/tree/main/renewals) | [DEV.to Q1 2027 renewal guide](https://dev.to/labweave/benchmarking-3910-us-lab-instrument-service-contracts-for-q1-2027-renewals-free-excel-workbook--a99)
- **US Equipment & Service Quotes (GMI) + Procurement Reports ($190 single instrument / $290 full budget):** [Request a free US service or refurbished quote](https://labweave.co/labs/instruments/quote?utm_source=github&utm_medium=readme&utm_campaign=service_q1_2027#service) | [Equipment budget calculator](https://labweave.co/labs/instruments/budget?utm_source=github&utm_medium=readme&utm_campaign=service_q1_2027) | [Downtime break-even calculator](https://labweave.co/labs/instruments/downtime?utm_source=github&utm_medium=readme&utm_campaign=service_q1_2027)
- **Commercial Materials Analysis & Testing Labs (46 US/EU labs across 11 modalities: SEM/TEM, XRD, XPS, NMR, DSC/TGA, ICP-MS, E&L):** https://labweave.co/labs/commercial/materials-testing?utm_source=github&utm_medium=readme&utm_campaign=materials_q1_2027 | [Zenodo DOI 10.5281/zenodo.25740388](https://doi.org/10.5281/zenodo.25740388) | [GitHub dataset & offline Excel quote comparison sheet](https://github.com/founden-bot/materials-analysis-labs)

## Inspect & try online

Browse the tool definitions, check the server quality score, or test the remote endpoint online in the [Glama Labweave MCP server listing](https://glama.ai/mcp/servers/founden-bot/labweave-mcp) using [MCP Inspector](https://glama.ai/mcp/inspector).

## Open Academic Applicant Datasets (Jan 2027)

- **US NSF-Funded Research Groups (2028+) & Summer 2027 NSF REU Deadlines**: 10,074 active NSF-funded US principal investigators across 18 fields (`labweave.co/labs/join/nsf-grants`) and 199 verified Summer 2027 NSF REU programs (`labweave.co/labs/join/reu`), mirrored in [founden-bot/us-scientist-salaries](https://github.com/founden-bot/us-scientist-salaries).

### Summer 2027 NSF REU Deadlines & 10,074 US NSF-Funded Groups (2028+)
- **Interactive HTML Guide (GitHub Pages):** https://founden-bot.github.io/labweave-mcp/summer-2027-nsf-reu-deadlines.html
- **Live Search & .ics Calendar:** https://labweave.co/labs/join/reu and https://labweave.co/labs/join/nsf-grants
- **Live 7-Sheet Excel Preview & Free Sample:** https://labweave.co/labs/join/tracker
- **Kaggle Public CC BY 4.0 Dataset:** https://www.kaggle.com/datasets/deborahrobertson/summer-2027-nsf-reu-deadlines-and-10074-nsf-labs
- **ELIXIR bio.tools Entry:** https://bio.tools/labweave_reu_nsf_groups
- **Figshare Archival DOI (CC BY 4.0):** https://doi.org/10.6084/m9.figshare.35536414
## Verified Registry Listings & Open-Data Mirrors (January 2027)

- **Summer 2027 NSF REU Deadlines (199 Verified Programs) & 10,074 Active NSF-Funded US Labs (GitHub Pages + Dataset JSON-LD):** https://founden-bot.github.io/paid-summer-research-2027/
- **Global A2A Registry:** https://www.a2a-registry.org/agent/co.labweave.labweave
- **IP402 Agent Registry:** https://registry.ip402.xyz/agents/agt_7c4ec43e-c123-4e21-9cca-2182b23c3e86
- **MCPServers.org:** https://mcpservers.org/servers/labweave-co-assistants
- **Permanent Academic DOIs (CC BY 4.0):** Zenodo [`10.5281/zenodo.25886585`](https://doi.org/10.5281/zenodo.25886585) | Figshare [`10.6084/m9.figshare.35536414`](https://doi.org/10.6084/m9.figshare.35536414)

### Open Data Mirrors & Listings (CC BY 4.0)
- Internet Archive permanent dataset (199 Summer 2027 NSF REUs + 10,074 active US NSF labs + .ics calendar): https://archive.org/details/labweave-summer-2027-nsf-reu-deadlines-and-10074-us-nsf-labs
- Uneed directory listing: https://www.uneed.best/tool/labweave-us-research-labs-2027-reu-directory

## 2027 Postdoctoral Fellowships & US Postdoc Pay Scales (CC BY 4.0)
- **Open dataset, CSV & .ics calendar (12 verified 2027 US/EU fellowships + 17 institutional US postdoc pay scales):** https://founden-bot.github.io/postdoc-fellowships-2027/ (Zenodo DOI: https://doi.org/10.5281/zenodo.25891750)
- **Interactive fellowship & host-lab matcher:** https://labweave.co/labs/join/fellowships
- **Verify 472 active 2028+ NIH/NSF funded US postdoc labs:** https://labweave.co/labs/join/funded-us-labs
