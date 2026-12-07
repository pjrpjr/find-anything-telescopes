"""Pure stdlib client helper for Causal Bazaar Find-Anything Spy Telescopes."""

from __future__ import annotations

import json
import urllib.request
import uuid
from typing import Any

DEFAULT_BASE_URL = "https://bazaar.fastmesh.dev"

CARD_DEFAULT_PRICES_MICROS: dict[str, int] = {
    "hyperliquid_apex_wallet_dna_live": 50_000,
    "us_regulatory_cliff_and_grid_radar_live": 80_000,
    "ghost_tollbooth_revenue_xray_live": 50_000,
    "live_saas_js_api_autopsy_live": 100_000,
    "dark_matter_residual_and_redteam_radar_live": 120_000,
}


def call_telescope(
    *,
    card_id: str,
    inputs: dict[str, Any],
    buyer_key: str,
    base_url: str = DEFAULT_BASE_URL,
    max_price_micros: int | None = None,
    idem_key: str | None = None,
    timeout: float = 25.0,
) -> dict[str, Any]:
    """Invoke a Causal Bazaar Spy Telescope via authenticated REST API."""
    url = f"{base_url.rstrip('/')}/api/cards/{card_id}/use"
    cap = int(max_price_micros) if max_price_micros is not None else CARD_DEFAULT_PRICES_MICROS.get(card_id, 120_000)
    payload = {
        "inputs": inputs,
        "idem_key": idem_key or f"fat_{uuid.uuid4().hex[:16]}",
        "max_price_micros": cap,
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {buyer_key}",
            "User-Agent": "find-anything-telescopes/2.0",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))
