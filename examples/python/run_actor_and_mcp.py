#!/usr/bin/env python3
"""Example: Run an Apify Data Actor synchronously or call its MCP server via Streamable HTTP."""

from __future__ import annotations

import json
import os
import sys
import httpx

APIFY_TOKEN = os.environ.get("APIFY_TOKEN")
if not APIFY_TOKEN:
    print("Set APIFY_TOKEN environment variable first.", file=sys.stderr)
    sys.exit(1)


def run_actor_sync(actor_slug: str, payload: dict) -> list[dict]:
    url = f"https://api.apify.com/v2/acts/bigidulka~{actor_slug}/run-sync-get-dataset-items"
    resp = httpx.post(
        url,
        params={"token": APIFY_TOKEN},
        json=payload,
        timeout=90.0,
    )
    resp.raise_for_status()
    return resp.json()


def call_mcp_tools_list(actor_slug: str) -> dict:
    url = f"https://mcp.apify.com/?actors=bigidulka/{actor_slug}"
    resp = httpx.post(
        url,
        headers={
            "Authorization": f"Bearer {APIFY_TOKEN}",
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
        json={"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}},
        timeout=30.0,
    )
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    items = run_actor_sync(
        "corporate-ats-jobs-mcp",
        {"mode": "search", "query": "Engineer", "companyOrUrl": "stripe", "maxResults": 5},
    )
    print(json.dumps(items[:2], indent=2, ensure_ascii=False))
