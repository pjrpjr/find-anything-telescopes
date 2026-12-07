"""Pure stdlib client helper for Causal Bazaar Find-Anything Spy Telescopes."""

from __future__ import annotations

import json
import urllib.request
import uuid
from typing import Any

DEFAULT_BASE_URL = "https://bazaar.fastmesh.dev"


def call_telescope(
    *,
    card_id: str,
    inputs: dict[str, Any],
    buyer_key: str,
    base_url: str = DEFAULT_BASE_URL,
    max_price_micros: int = 100_000,
    idem_key: str | None = None,
    timeout: float = 25.0,
) -> dict[str, Any]:
    """Invoke a Causal Bazaar Spy Telescope via authenticated REST API."""
    url = f"{base_url.rstrip('/')}/api/cards/{card_id}/use"
    payload = {
        "inputs": inputs,
        "idem_key": idem_key or f"fat_{uuid.uuid4().hex[:16]}",
        "max_price_micros": int(max_price_micros),
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {buyer_key}",
            "User-Agent": "find-anything-telescopes/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))
