"""Command-line interface for Labweave AI experiment planning and lab price lookup."""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from typing import Any, Dict

from .client import (
    DEFAULT_BASE_URL,
    LabweaveError,
    compare_lab_prices,
    find_commercial_labs,
    find_research_groups,
    plan_validation,
)


def _format_plan_text(plan: Dict[str, Any], base_url: str) -> str:
    lines = [plan.get("restatement", "Experiment validation plan"), ""]
    for idx, step in enumerate(plan.get("steps", []), start=1):
        price = step.get("price") or {}
        price_str = (
            f"{price['primary']} {price['unit']}".strip()
            if price.get("primary")
            else "Quote on request"
        )
        turn = (step.get("turnaround") or {}).get("primary") or "On quote"
        labs = ", ".join(
            f"{l['name']} ({l['place']})" if l.get("place") else l["name"]
            for l in step.get("labs", [])
        )
        lines.append(f"{idx}. {step['title']}")
        lines.append(f"   Measures:   {step['measures']}")
        if step.get("why"):
            lines.append(f"   Why:        {step['why']}")
        lines.append(f"   Service:    {step['serviceTitle']} ({step.get('labsText', '')})")
        lines.append(f"   Indicative: {price_str} | Turnaround: {turn}")
        if labs:
            lines.append(f"   Labs:       {labs}")
        lines.append(f"   Quotes:     {base_url.rstrip('/')}{step['quoteHref']}")
        lines.append("")
    if plan.get("note"):
        lines.append(f"Note: {plan['note']}")
    lines.append(f"Save, export to Word/Excel, or share with your lab: {base_url.rstrip('/')}/pricing#plans")
    return "\n".join(lines)


def _format_plan_csv(plan: Dict[str, Any], base_url: str) -> str:
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["Step", "Title", "Measures", "Service", "Indicative Price", "Turnaround", "Matched Labs", "Quote URL"])
    for idx, step in enumerate(plan.get("steps", []), start=1):
        price = step.get("price") or {}
        price_str = f"{price['primary']} {price['unit']}".strip() if price.get("primary") else "Quote on request"
        turn = (step.get("turnaround") or {}).get("primary") or "On quote"
        labs = "; ".join(l["name"] for l in step.get("labs", []))
        w.writerow([
            idx,
            step["title"],
            step["measures"],
            step["serviceTitle"],
            price_str,
            turn,
            labs,
            base_url.rstrip("/") + step["quoteHref"],
        ])
    return buf.getvalue()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="labweave",
        description="Turn AI findings into wet-lab validation plans and query US/EU lab pricing from the terminal.",
    )
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL, help=argparse.SUPPRESS)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_plan = sub.add_parser("plan", help="Generate a wet-lab validation plan from an AI finding or hypothesis")
    p_plan.add_argument("brief", help="Plain-language description of the finding or experiment")
    p_plan.add_argument("--json", action="store_true", dest="as_json", help="Print raw JSON output")
    p_plan.add_argument("--csv", action="store_true", dest="as_csv", help="Print CSV rows for spreadsheets or grant budgets")

    p_labs = sub.add_parser("labs", help="List commercial CROs for a service category")
    p_labs.add_argument("service", help="Service category, e.g. 'Sequencing' or 'Structure and binding'")
    p_labs.add_argument("--query", help="Keyword filter, e.g. 'SPR' or 'PDX'")
    p_labs.add_argument("--place", help="Region or state, e.g. 'US', 'EU', 'Massachusetts', 'Germany'")

    p_prices = sub.add_parser("prices", help="Compare published core facility and CRO prices")
    p_prices.add_argument("kind", help="Experiment kind, e.g. 'Single-cell RNA-seq' or 'Proteomics'")
    p_prices.add_argument("--place", help="Region or state filter")

    p_groups = sub.add_parser("groups", help="Find academic research groups and collaborators")
    p_groups.add_argument("query", help="Topic, method, or organism")
    p_groups.add_argument("--place", help="Region or state filter")

    args = parser.parse_args(argv)
    try:
        if args.cmd == "plan":
            plan = plan_validation(args.brief, base_url=args.base_url)
            if args.as_json:
                print(json.dumps(plan, indent=2))
            elif args.as_csv:
                sys.stdout.write(_format_plan_csv(plan, args.base_url))
            else:
                print(_format_plan_text(plan, args.base_url))
            return 0
        if args.cmd == "labs":
            print(json.dumps(find_commercial_labs(args.service, query=args.query, place=args.place, base_url=args.base_url), indent=2))
            return 0
        if args.cmd == "prices":
            print(json.dumps(compare_lab_prices(args.kind, place=args.place, base_url=args.base_url), indent=2))
            return 0
        if args.cmd == "groups":
            print(json.dumps(find_research_groups(args.query, place=args.place, base_url=args.base_url), indent=2))
            return 0
    except (LabweaveError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
