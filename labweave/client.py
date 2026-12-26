"""Zero-dependency HTTP client for Labweave's AI experiment planner and MCP server."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Any, Dict, Optional

DEFAULT_BASE_URL = "https://labweave.co"
USER_AGENT = "labweave-python/0.1.0 (+https://labweave.co/labs/plan)"


class LabweaveError(RuntimeError):
    """Raised when the Labweave API returns an error or cannot be reached."""


def _post_json(url: str, payload: Dict[str, Any], timeout: int = 30) -> Dict[str, Any]:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace").strip()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:400]
        raise LabweaveError(f"HTTP {exc.code} from {url}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise LabweaveError(f"Could not reach {url}: {exc.reason}") from exc

    if raw.startswith("event:") or "\ndata:" in raw:
        for line in raw.splitlines():
            if line.startswith("data:"):
                candidate = line[5:].strip()
                if candidate:
                    raw = candidate
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        raise LabweaveError(f"Unexpected non-JSON response from {url}: {raw[:200]}") from exc


def plan_validation(
    brief: str,
    *,
    base_url: str = DEFAULT_BASE_URL,
    timeout: int = 35,
) -> Dict[str, Any]:
    """Turn a plain-language AI finding or hypothesis into a wet-lab validation plan.

    Returns the structured response from POST /api/plan with ordered validation steps,
    matched US and European contract labs, indicative prices, typical turnarounds,
    and prefilled quote links.
    """
    text = (brief or "").strip()
    if len(text) < 15:
        raise ValueError("Provide a finding or hypothesis of at least 15 characters.")
    url = base_url.rstrip("/") + "/api/plan"
    data = _post_json(url, {"brief": text}, timeout=timeout)
    if data.get("state") != "ok":
        raise LabweaveError(data.get("message") or "Labweave could not build a plan for this brief.")
    return data["plan"]


def _mcp_call(
    tool_name: str,
    arguments: Dict[str, Any],
    *,
    base_url: str = DEFAULT_BASE_URL,
    timeout: int = 30,
) -> Dict[str, Any]:
    url = base_url.rstrip("/") + "/api/mcp"
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }
    data = _post_json(url, payload, timeout=timeout)
    if "error" in data:
        raise LabweaveError(f"MCP error: {data['error']}")
    result = data.get("result") or {}
    content = result.get("content") or []
    for block in content:
        if isinstance(block, dict) and block.get("type") == "text":
            try:
                return json.loads(block["text"])
            except json.JSONDecodeError:
                return {"text": block["text"]}
    return result


def find_commercial_labs(
    service: str,
    *,
    query: Optional[str] = None,
    place: Optional[str] = None,
    base_url: str = DEFAULT_BASE_URL,
) -> Dict[str, Any]:
    """Search commercial CROs on Labweave by service category, keyword, and region."""
    args: Dict[str, Any] = {"service": service}
    if query:
        args["query"] = query
    if place:
        args["place"] = place
    return _mcp_call("find_commercial_labs", args, base_url=base_url)


def compare_lab_prices(
    kind: str,
    *,
    place: Optional[str] = None,
    base_url: str = DEFAULT_BASE_URL,
) -> Dict[str, Any]:
    """Compare published US and European university core facility and CRO prices for an experiment."""
    args: Dict[str, Any] = {"kind": kind}
    if place:
        args["place"] = place
    return _mcp_call("compare_lab_prices", args, base_url=base_url)


def find_research_groups(
    query: str,
    *,
    place: Optional[str] = None,
    base_url: str = DEFAULT_BASE_URL,
) -> Dict[str, Any]:
    """Find academic research groups and collaborators in the US and Europe."""
    args: Dict[str, Any] = {"query": query}
    if place:
        args["place"] = place
    return _mcp_call("find_research_groups", args, base_url=base_url)


def prepare_quote_request(
    service: str,
    brief: str,
    *,
    labs: Optional[list[str]] = None,
    base_url: str = DEFAULT_BASE_URL,
) -> Dict[str, Any]:
    """Generate a prefilled Labweave multi-lab quote request URL for a human to review and send."""
    args: Dict[str, Any] = {"service": service, "brief": brief}
    if labs:
        args["labs"] = labs
    return _mcp_call("prepare_quote_request", args, base_url=base_url)
