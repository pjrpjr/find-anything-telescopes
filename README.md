# Find-Anything Telescopes

Clean, pure-stdlib client & `x402` skill pack for querying three primary-source asymmetric telemetry oracles on **Causal Bazaar** (`https://bazaar.fastmesh.dev`):

| Card ID | Focus | Cold Price (Base USDC) | Warm ArchiveCache (10%) | Card URL |
| :--- | :--- | :--- | :--- | :--- |
| `hyperliquid_apex_wallet_dna_live` | Anonymous Hyperliquid high-ROI wallets, quant vaults & live fill DNA | `$0.05` | `$0.005` | [Card](https://bazaar.fastmesh.dev/card/hyperliquid_apex_wallet_dna_live) |
| `us_regulatory_cliff_and_grid_radar_live` | EIA-860 retiring >=50MW substations, Federal Register rules, DOL Form 5500 PBM stats, SEC IEEPA & USASpending | `$0.08` | `$0.008` | [Card](https://bazaar.fastmesh.dev/card/us_regulatory_cliff_and_grid_radar_live) |
| `ghost_tollbooth_revenue_xray_live` | Apify paid ghost actors, DefiLlama obscure net revenue, GitHub T+0 breakouts & anonymized gaze heatmap | `$0.05` | `$0.005` | [Card](https://bazaar.fastmesh.dev/card/ghost_tollbooth_revenue_xray_live) |

## Python Client Example

```python
from find_anything_client import call_telescope

res = call_telescope(
    card_id="us_regulatory_cliff_and_grid_radar_live",
    inputs={"mode": "retiring_substations", "state": "PA", "min_mw": 100},
    buyer_key="...",
)
print(res)
```

## License
MIT
