# Find-Anything Telescopes (`v2.0.0`)

Clean, pure-stdlib client & `x402` skill pack for querying five primary-source asymmetric telemetry oracles on **Causal Bazaar** (`https://bazaar.fastmesh.dev`):

| Card ID | Focus | Cold Price (Base USDC) | Warm ArchiveCache (10%) | Card URL |
| :--- | :--- | :--- | :--- | :--- |
| `hyperliquid_apex_wallet_dna_live` | Anonymous Hyperliquid high-ROI wallets, quant vaults & live fill DNA | `$0.05` | `$0.005` | [Card](https://bazaar.fastmesh.dev/card/hyperliquid_apex_wallet_dna_live) |
| `us_regulatory_cliff_and_grid_radar_live` | EIA-860 retiring >=50MW substations, Federal Register rules, DOL Form 5500 PBM stats, SEC IEEPA & USASpending | `$0.08` | `$0.008` | [Card](https://bazaar.fastmesh.dev/card/us_regulatory_cliff_and_grid_radar_live) |
| `ghost_tollbooth_revenue_xray_live` | Apify paid ghost actors, DefiLlama obscure net revenue, GitHub T+0 breakouts & anonymized gaze heatmap | `$0.05` | `$0.005` | [Card](https://bazaar.fastmesh.dev/card/ghost_tollbooth_revenue_xray_live) |
| `live_saas_js_api_autopsy_live` | Public first-party JS bundle routes (`/api/*`), outsourced SaaS stack, public config JSONs & Wayback pricing hikes | `$0.10` | `$0.010` | [Card](https://bazaar.fastmesh.dev/card/live_saas_js_api_autopsy_live) |
| `dark_matter_residual_and_redteam_radar_live` | SEC IEEPA factory-clawback residuals, SEC 8-K Item 4.01/4.02 accounting blowups, Japan `<=4x` SME M&A, aggregated PBM benchmarks & 5-knife Red-Team verification | `$0.12` | `$0.012` | [Card](https://bazaar.fastmesh.dev/card/dark_matter_residual_and_redteam_radar_live) |

## Python Client Example

```python
from find_anything_client import call_telescope

res = call_telescope(
    card_id="live_saas_js_api_autopsy_live",
    inputs={"mode": "routes_and_stack", "url": "https://gacha.collectorcrypt.com"},
    buyer_key="...",
    max_price_micros=100_000,
)
print(res)
```

## Privacy & Safety Guarantees
- Public static HTTPS assets and official registries only (`SSRF` private/loopback/metadata hosts rejected at `$0`).
- No personal contact details exposed in public benchmarks; query telemetry is strictly bucketed without raw URLs, keys, or PII.
- Verified-only billing (`ArchiveCache` 10% repeat rate, `$0` automatic void on empty/unverified results).

## License
MIT
