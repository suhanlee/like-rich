# Valuation Playbooks

Use valuation as a scenario estimate, not as a price target or recommendation.

## Durable Compounders

Best lenses: Buffett, Munger, Fisher, Ackman.

Preferred method:
1. Estimate normalized owner earnings or free cash flow.
2. Forecast 5 to 10 years of conservative growth.
3. Discount cash flows using a risk-appropriate rate.
4. Add terminal value using conservative terminal growth or exit multiple.
5. Adjust for net cash/debt, options, pensions, minority interests, and other claims.
6. Divide by diluted shares.

Defaults:
- Discount rate: 9% to 12%, base 10%.
- Terminal growth: 0% to 3%, base 2.5%.
- Margin of safety: 25% to 40%, base 30%.

## Deep Value

Best lenses: Graham, Buffett.

Preferred methods:
- Net current asset value.
- Tangible book and liquidation value.
- Normalized earnings power value.
- Asset value plus conservative franchise value.

Require:
- Asset quality review.
- Debt maturity and covenant review.
- Governance and related-party review.
- Clear reason why value will not leak away.

## Special Situations

Best lenses: Ackman, Paulson, Soros.

Preferred method:
- Event-weighted expected value.

Template:

```text
Expected value = bull payoff x probability
               + base payoff x probability
               + bear payoff x probability
               - expected costs
```

Include:
- Event definition.
- Timing.
- Failure mode.
- Liquidity and borrow/financing constraints.
- Whether downside is survivable.

## Macro and Cyclical Assets

Best lenses: Soros, Rogers, Livermore.

Preferred methods:
- Normalized mid-cycle earnings.
- Replacement cost.
- Supply/demand cycle analysis.
- Reflexivity map: price -> financing -> supply/demand -> policy -> price.

Use higher discount rates or lower multiples when earnings are at cyclical peaks.

## Quant Sanity Check

Best lens: Simons.

Check:
- Value, quality, momentum, revision, profitability, leverage, and size factors.
- Base rates for similar profiles.
- Data freshness and survivorship bias.
- Whether the thesis is simply an unintended factor bet.

## Required Valuation Output

For ranked lists and full reports, include:

- Current price and source date.
- Method used.
- Bear/base/bull intrinsic or fair value.
- Base-case buy-below price.
- Upside/downside to base value.
- Key assumptions.
- Valuation confidence: high, medium, low, or inconclusive.
