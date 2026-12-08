# Find-Anything Telescopes (`v3.1.0`)

Clean, pure-stdlib client & `x402` skill pack for querying five primary-source asymmetric telemetry oracles on **Causal Bazaar** (`https://bazaar.fastmesh.dev`):

| Card ID | Focus | Cold Price (Base USDC) | Warm ArchiveCache (10%) | Card URL |
| :--- | :--- | :--- | :--- | :--- |
| `hyperliquid_apex_wallet_dna_live` | Anonymous active-equity Hyperliquid high-ROI wallets, quant vaults & live fill DNA | `$0.05` | `$0.005` | [Card](https://bazaar.fastmesh.dev/card/hyperliquid_apex_wallet_dna_live) |
| `us_regulatory_cliff_and_grid_radar_live` | EIA-860 retiring >=50MW substations, Federal Register rules, DOL Form 5500 PBM stats, SEC IEEPA & USASpending | `$0.08` | `$0.008` | [Card](https://bazaar.fastmesh.dev/card/us_regulatory_cliff_and_grid_radar_live) |
| `ghost_tollbooth_revenue_xray_live` | Apify paid ghost actors (API-parsed pricing), DefiLlama obscure net revenue, GitHub T+0 breakouts & anonymized gaze heatmap | `$0.05` | `$0.005` | [Card](https://bazaar.fastmesh.dev/card/ghost_tollbooth_revenue_xray_live) |
| `live_saas_js_api_autopsy_live` | Multi-chunk (up to 80 JS) + pure-stdlib WASM binary exports (`wasm_exports`), hidden `/api/*` routes, outsourced stack, verified named-tier Wayback `matched_tier_diffs` hikes (`>=25%`), `cached_catalog` & 3-tier `clone_blueprint` | `$0.10` | `$0.010` | [Card](https://bazaar.fastmesh.dev/card/live_saas_js_api_autopsy_live) |
| `dark_matter_residual_and_redteam_radar_live` | Sentence-level SEC IEEPA residuals, `supply_chain_oem` US-importer OEM factory traces (`hs_codes`), `gravity_anomalies`, `polymarket_anomalies`, `verified_price_hikes`, Item 4.02, Japan `<=4x` SME M&A (Rakkoma/TRANBI/BATONZ), aggregated PBM stats & 5-knife Red-Team verifier | `$0.12` | `$0.012` | [Card](https://bazaar.fastmesh.dev/card/dark_matter_residual_and_redteam_radar_live) |

## Python Client Example

```python
from find_anything_client import call_telescope

res = call_telescope(
    card_id="live_saas_js_api_autopsy_live",
    inputs={"mode": "wayback_price_history", "url": "https://linear.app/pricing"},
    buyer_key="...",
    max_price_micros=100_000,
)
print(res)
```

## Privacy & Safety Guarantees
- Public static HTTPS assets and official registries only (`SSRF` private/loopback/metadata hosts rejected at `$0`).
- Zero personal contact details or raw caller PII exposed; telemetry uses coarse bucketed topics only.
- Verified-only billing (`ArchiveCache` 10% repeat rate, `$0` automatic void on empty/unverified results).

## License
MIT
