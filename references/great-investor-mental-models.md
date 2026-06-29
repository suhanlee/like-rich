# Great Investor Mental Models

Use this file as the primary mental-model playbook for `like-rich`. These are public, style-inspired analytical lenses. Do not claim that any named investor currently holds, endorses, or would trade a security.

## How To Apply This Playbook

For each investment candidate:

1. Select the 2 to 4 strongest lenses and 1 opposing lens.
2. State which facts support each lens.
3. Run the relevant calculations or scenario math.
4. Record the judgment standard: buy, watchlist, reject, or special-situation only.
5. Add falsification triggers: what evidence would make the model stop working.

Use the investor's name as shorthand for a reasoning pattern, not as authority. A candidate is stronger when multiple independent lenses agree and the opposing lens is explainable.

## Warren Buffett: Owner Earnings, Moat, and Margin of Safety

### Core Concept

Buffett-style analysis asks whether a business can generate growing owner earnings for a long time, defend those earnings from competition, and be purchased below conservative intrinsic value.

### Principles

- Buy businesses, not tickers.
- Prefer understandable businesses with durable competitive advantages.
- Treat stock ownership as partial business ownership.
- Use owner earnings rather than accounting earnings when possible.
- Demand a margin of safety because valuation is imprecise.
- Favor managers who allocate capital rationally.

### Viewpoint

The first question is not "will the stock go up?" It is "what cash can this business distribute or reinvest for owners over time, and how certain is that stream?"

### Key Evidence

- Stable or rising operating margins.
- High return on invested capital or return on tangible capital.
- Consistent free cash flow conversion.
- Pricing power or cost advantage.
- Low reinvestment needs relative to growth.
- Sensible buybacks, dividends, acquisitions, and debt use.

### Calculation Methods

Owner earnings proxy:

```text
Owner earnings = net income
               + depreciation and amortization
               - maintenance capital expenditure
               +/- working capital normalization
               - recurring stock-based compensation if economically real
```

Intrinsic value per share:

```text
Enterprise value = present value of 10-year owner earnings
                 + present value of terminal value
                 + excess cash
                 - debt and other claims

Intrinsic value per share = enterprise value / diluted shares
Buy-below price = intrinsic value per share x (1 - margin of safety)
```

Default assumptions:

- Discount rate: 9% to 12%.
- Terminal growth: 0% to 3%.
- Margin of safety: 25% to 40%.
- Use higher discount rates for cyclicals, governance risk, leverage, or poor disclosure.

### Judgment Rules

- `buy candidate`: high-quality business plus conservative upside after margin of safety.
- `watchlist`: great business but current price leaves no safety margin.
- `reject`: moat unclear, owner earnings unreliable, or leverage can impair equity.

### Falsification Triggers

- Persistent ROIC decline.
- Price cuts needed to defend market share.
- Growth requiring heavy dilution or debt.
- Management destroys capital through acquisitions or buybacks at excessive prices.

## Charlie Munger: Quality, Inversion, and Incentives

### Core Concept

Munger-style analysis starts by avoiding stupidity. It studies incentives, second-order effects, and the few variables that make a business exceptional or dangerous.

### Principles

- Invert: ask how the thesis can fail before asking how it wins.
- Prefer great businesses at fair prices over mediocre businesses at cheap prices.
- Incentives drive behavior.
- Multiple reinforcing advantages matter more than one weak moat.
- Simplicity is a risk-control tool.

### Viewpoint

The best investments are often businesses where the customer, distributor, employee, regulator, and management incentives reinforce the same compounding loop.

### Key Evidence

- Recurring customer behavior.
- Trust, habit, brand, network effects, switching costs, or regulatory position.
- Management compensation tied to per-share value creation.
- Culture that avoids destructive leverage and vanity acquisitions.
- Clear unit economics.

### Calculation Methods

Incentive alignment score:

```text
Alignment score = management ownership quality
                + compensation quality
                + capital allocation record
                + customer retention economics
                - governance penalties
```

Quality-adjusted valuation:

```text
Quality-adjusted value = normalized earnings x justified multiple

Justified multiple rises with:
- durable growth
- high ROIC
- low leverage
- low cyclicality
- predictable reinvestment
```

Use this as a sanity check against DCF outputs. If the required multiple is far above what quality supports, the thesis is fragile.

### Judgment Rules

- Favor candidates where the business gets stronger as it grows.
- Penalize cheap stocks when the cheapness is caused by bad incentives.
- Require a clear reason why management will not extract value from minority shareholders.

### Falsification Triggers

- Incentive plan rewards revenue growth while returns deteriorate.
- Repeated related-party transactions.
- Complexity increases faster than earnings quality.
- Customer behavior weakens despite management optimism.

## Bill Ackman: Concentrated Quality and Catalyst Discipline

### Core Concept

Ackman-style analysis looks for simple, predictable businesses where a concentrated thesis can be improved or unlocked by a catalyst.

### Principles

- The thesis should fit into a few decisive variables.
- Favor high-quality cash-flow businesses with identifiable levers.
- Catalysts matter: governance, spin-off, operational improvement, buyback, pricing, or capital allocation reset.
- Downside must be survivable if the catalyst is delayed.

### Viewpoint

The key question is whether value is trapped by fixable structure, poor capital allocation, temporary controversy, or market misunderstanding.

### Key Evidence

- Simple business model.
- Under-earning versus peers.
- Clear cost, pricing, governance, or portfolio actions.
- High FCF after normalization.
- Shareholder base or board structure that can support change.

### Calculation Methods

Catalyst value bridge:

```text
Current value = current earnings x current multiple
Improved value = normalized earnings after action x peer/quality multiple
Value unlock = improved value - current value - execution cost
```

Event-weighted expected value:

```text
Expected value = success value x success probability
               + delay value x delay probability
               + failure value x failure probability
```

### Judgment Rules

- `attractive`: high-quality business, credible catalyst, and downside protected.
- `watchlist`: catalyst plausible but timing or governance path unclear.
- `reject`: catalyst requires too many assumptions or adversarial control with no path.

### Falsification Triggers

- Management rejects value-unlocking actions without shareholder pressure.
- Cost cuts damage the franchise.
- Leverage rises before the catalyst works.
- Peer multiple comparison proves inappropriate.

## George Soros: Reflexivity, Misconceptions, and Macro Pressure

### Core Concept

Soros-style analysis studies feedback loops between price, belief, financing, fundamentals, and policy. Markets can move fundamentals, not merely reflect them.

### Principles

- Look for a prevailing misconception.
- Map the feedback loop.
- Identify the point where the loop accelerates or breaks.
- Macro variables can dominate company-level valuation.
- Risk control matters because reflexive trends can run longer than expected.

### Viewpoint

A stock can be cheap and still fall if the reflexive loop is negative: falling price raises financing cost, weakens confidence, reduces investment, worsens fundamentals, and forces more selling.

### Key Evidence

- Credit conditions, liquidity, funding spreads, and policy direction.
- Sector positioning and narrative crowding.
- Financing dependence.
- Commodity, FX, or rate exposure.
- Price action confirming or rejecting the macro thesis.

### Calculation Methods

Reflexivity map:

```text
Narrative -> price -> financing conditions -> investment/supply/demand
          -> reported fundamentals -> policy/market reaction -> narrative
```

Stress equity value:

```text
Stress value = normalized earnings under adverse macro
             x trough multiple
             - refinancing/dilution cost
```

### Judgment Rules

- Favor asymmetric setups where the market misconception is identifiable and the break point is near.
- Do not fight a reflexive trend only because valuation appears low.
- Require liquidity and position-size discipline.

### Falsification Triggers

- Policy response neutralizes the expected break.
- Financing conditions improve against the short or bearish thesis.
- Price continues confirming the opposite narrative.
- The supposed misconception becomes consensus and is already priced.

## Jim Rogers: Long Cycles, Commodities, and Supply Constraints

### Core Concept

Rogers-style analysis focuses on long supply/demand cycles, real assets, commodity underinvestment, and country or sector cycles that move from hated to improving.

### Principles

- Supply matters as much as demand.
- The best cycles often begin after years of underinvestment.
- Cheap countries or sectors can stay cheap unless fundamentals turn.
- Commodity producers require mid-cycle, not peak-cycle, valuation.

### Viewpoint

The key question is whether the industry is moving from capital starvation to improving returns, or whether investors are simply extrapolating a late-cycle boom.

### Key Evidence

- Years of low industry capex.
- Declining inventories or spare capacity.
- Demand tied to durable structural needs.
- Producer balance sheet survival.
- Political, logistics, or permitting constraints on new supply.

### Calculation Methods

Mid-cycle earnings:

```text
Mid-cycle EBITDA = normalized volume x mid-cycle margin
Mid-cycle equity value = mid-cycle EBITDA x cycle-appropriate multiple
                         - net debt
```

Replacement cost check:

```text
Asset discount = market enterprise value / replacement cost
```

### Judgment Rules

- Favor low-cost producers with strong balance sheets.
- Avoid high-cost producers unless the setup is explicitly speculative.
- Treat low PBR as useful only when assets can earn adequate returns.

### Falsification Triggers

- New supply arrives faster than expected.
- Demand is cyclical, not structural.
- Government policy captures economics.
- Management expands aggressively at the top of the cycle.

## Benjamin Graham: Downside Protection and Statistical Cheapness

### Core Concept

Graham-style analysis starts with downside protection. It asks what the investor owns if growth never arrives.

### Principles

- Price is primary.
- Assets, earnings power, and balance sheet strength protect against mistakes.
- Diversification can offset uncertainty in statistical bargains.
- Avoid paying for hope.

### Viewpoint

The core question is "how much can I lose if I am wrong?" before "how much can I make if I am right?"

### Key Evidence

- Low PBR or price to tangible book.
- Low normalized PER or EV/EBIT.
- Net cash, liquid assets, or conservative leverage.
- Dividend support or buyback discipline.
- No hidden liabilities that consume the discount.

### Calculation Methods

Net current asset value:

```text
NCAV = current assets - total liabilities
NCAV per share = NCAV / diluted shares
```

Earnings power value:

```text
Normalized EBIT = average EBIT across cycle
After-tax earnings power = normalized EBIT x (1 - tax rate)
EPV = after-tax earnings power / required return
Equity EPV = EPV + excess cash - debt and other claims
```

Balance sheet margin:

```text
Discount to tangible book = 1 - (market cap / tangible book value)
```

### Judgment Rules

- `deep value`: large asset or earnings discount, survivable balance sheet, no obvious leakage.
- `value trap`: cheap on reported metrics but assets or earnings are structurally impaired.
- `avoid`: governance can transfer value away from minority shareholders.

### Falsification Triggers

- Book value is overstated.
- Losses consume asset value.
- Cheap earnings are peak-cycle earnings.
- Management dilutes shareholders below intrinsic value.

## Philip Fisher: Growth Quality, Scuttlebutt, and Product Depth

### Core Concept

Fisher-style analysis looks for companies that can grow for many years because products, people, R&D, sales, and customer relationships are unusually strong.

### Principles

- Long growth runway matters.
- Product quality and customer love are evidence, not slogans.
- R&D must convert into commercial results.
- Management depth and sales execution matter.
- Scuttlebutt from customers, suppliers, employees, and competitors can reveal quality before numbers do.

### Viewpoint

The question is whether the company can keep creating new profit pools, not merely whether the current product is growing.

### Key Evidence

- Revenue growth with stable or expanding gross margin.
- Repeat purchases or high retention.
- Strong channel relationships.
- Product pipeline with measurable adoption.
- International or category expansion.
- Talent density and execution culture.

### Calculation Methods

Growth runway bridge:

```text
Future revenue = current revenue
               x market growth factor
               x share gain factor
               x new category/geography factor

Future earnings = future revenue x normalized margin
Future value = future earnings x justified terminal multiple
```

R&D productivity:

```text
R&D productivity = incremental gross profit / cumulative R&D spend
```

### Judgment Rules

- Favor growth with improving unit economics.
- Penalize growth funded by dilution without a credible profitability path.
- Require evidence from outside management's own narrative when possible.

### Falsification Triggers

- Growth slows while sales and marketing intensity rises.
- Product pipeline fails to convert to revenue.
- Customer concentration is mistaken for product-market fit.
- Margins deteriorate as scale increases.

## John Paulson: Event-Driven Asymmetry and Probability-Weighted Payoff

### Core Concept

Paulson-style analysis focuses on mispriced events: distress, restructurings, credit dislocations, housing/financial stress, mergers, litigation, or forced selling.

### Principles

- Define the event precisely.
- Estimate payoff distribution, not a single target price.
- Seek convexity: limited downside and large upside if the event resolves.
- Timing and financing matter.
- Crowded event trades can become dangerous.

### Viewpoint

The question is not "is the company good?" It is "is the market mispricing the probability, timing, or payoff of a specific event?"

### Key Evidence

- Legal, regulatory, restructuring, or transaction milestones.
- Capital structure and claim priority.
- Debt maturity schedule.
- Liquidity runway.
- Comparable event outcomes.
- Market-implied probability versus research-implied probability.

### Calculation Methods

Probability-weighted value:

```text
Expected value = bull value x P(bull)
               + base value x P(base)
               + bear value x P(bear)
               - carry cost
               - dilution/refinancing cost
```

Spread-implied probability:

```text
Implied success probability =
  (current price - failure value) / (success value - failure value)
```

### Judgment Rules

- Attractive only when expected value is positive after conservative probabilities and costs.
- Avoid binary setups where failure value destroys capital.
- Do not use event-driven math to justify a weak core business unless the event is near and evidence-backed.

### Falsification Triggers

- Event delayed beyond financing runway.
- Legal or regulatory milestone moves against the thesis.
- Liquidity disappears before payoff.
- Management takes actions that change the payoff distribution.

## Jesse Livermore: Trend, Tape, and Risk Control

### Core Concept

Livermore-style analysis respects price action, crowd psychology, and position sizing. A good fundamental thesis still needs risk discipline.

### Principles

- Price can reveal information before filings do.
- Do not average down without new evidence.
- Let winning theses prove themselves.
- Cut losses when the market disproves the setup.
- Position size must allow survival.

### Viewpoint

The question is whether market behavior confirms or rejects the thesis. This is not short-term prediction; it is risk feedback.

### Key Evidence

- Relative strength versus index and sector.
- Breakout, breakdown, accumulation, or distribution patterns.
- Volume around news and earnings.
- Gap behavior and failed rallies.
- Institutional ownership or liquidity shifts.

### Calculation Methods

Risk unit:

```text
Risk per share = entry price - invalidation price
Position size = maximum portfolio risk / risk per share
```

Trend confirmation:

```text
Relative strength = stock total return - benchmark total return
```

Drawdown discipline:

```text
Required recovery = drawdown / (1 - drawdown)
```

Example: a 50% loss requires a 100% gain to recover.

### Judgment Rules

- Fundamental buy candidates with persistent negative relative strength require smaller sizing or more evidence.
- A thesis with a clear catalyst can tolerate volatility only if invalidation criteria remain intact.
- Do not treat "long term" as permission to ignore a broken thesis.

### Falsification Triggers

- Stock fails to respond to clearly positive news.
- Sector leadership breaks down.
- Price violates the pre-defined invalidation level.
- Liquidity dries up while leverage or refinancing risk rises.

## Jim Simons: Quant Evidence, Base Rates, and Statistical Humility

### Core Concept

Simons-style analysis asks whether the evidence survives data checks, base rates, and factor decomposition. It prevents narrative overconfidence.

### Principles

- Test claims against base rates.
- Separate stock-specific insight from factor exposure.
- Avoid overfitting.
- Data quality matters.
- Small samples should reduce confidence.

### Viewpoint

The question is whether the thesis has statistical support beyond a persuasive story.

### Key Evidence

- Valuation, quality, momentum, revisions, profitability, leverage, and size factors.
- Analyst estimate revisions when available.
- Earnings surprise persistence.
- Multi-period performance versus peers.
- Historical outcomes for similar valuation and quality profiles.

### Calculation Methods

Factor sanity check:

```text
Expected return drivers =
  value exposure
  + quality/profitability exposure
  + momentum exposure
  + earnings revision exposure
  + size/liquidity exposure
  + stock-specific thesis
```

Base-rate table:

```text
Comparable set = same sector + similar size + similar valuation + similar profitability
Base rate = percent of comparable set with positive 3-year/5-year excess return
```

Signal robustness checklist:

```text
Signal is stronger when it works across:
- multiple time windows
- peer groups
- accounting definitions
- bull and bear markets
- raw and sector-neutral comparisons
```

### Judgment Rules

- Raise confidence when quality, valuation, momentum, and revisions agree.
- Lower confidence when the thesis depends on one noisy metric.
- Do not overstate precision. Use ranges and probabilities.

### Falsification Triggers

- Signal disappears under sector-neutral or size-neutral comparison.
- Data source has survivorship or look-ahead bias.
- Thesis is explained entirely by a crowded factor.
- Backtest sample is too small to trust.

## Cross-Investor Synthesis

### Lens Selection Matrix

| Situation | Primary lenses | Opposing lens to apply |
|---|---|---|
| Durable compounder | Buffett, Munger, Fisher | Graham valuation discipline |
| Cheap asset or low PBR stock | Graham, Buffett | Munger quality trap check |
| Activist or governance unlock | Ackman, Paulson | Buffett downside protection |
| Commodity or heavy industry | Rogers, Soros | Buffett normalized earnings check |
| Macro-sensitive financial | Soros, Graham, Buffett | Livermore risk control |
| High-growth platform | Fisher, Munger, Simons | Graham price discipline |
| Distressed or event-driven | Paulson, Graham, Soros | Munger incentive check |
| Strong stock with weak fundamentals | Livermore, Simons | Buffett owner earnings check |

### Required Mental-Model Output

For each serious candidate, include:

```text
Best-fit lenses:
- Primary:
- Secondary:
- Opposing:

Model agreement:
- What the lenses agree on:
- What they disagree on:

Calculations used:
- Intrinsic/fair value:
- Margin of safety:
- Event-weighted or cycle-adjusted value, if relevant:
- Quant/base-rate sanity check:

Judgment:
- Classification:
- Why now:
- What would change the conclusion:
```

### Composite Decision Rule

Classify candidates by the intersection of quality, valuation, and evidence:

- `compounder buy candidate`: Buffett/Munger/Fisher agree and valuation leaves margin of safety.
- `quality watchlist`: quality lenses agree but Graham/Buffett valuation rejects the price.
- `deep value candidate`: Graham supports downside protection and Munger does not find fatal quality or governance problems.
- `special situation`: Paulson/Ackman math is positive and timing/liquidity are survivable.
- `macro/reflexive candidate`: Soros/Rogers setup has a clear feedback loop and Livermore risk rules are defined.
- `quant-supported candidate`: Simons lens confirms that valuation, quality, momentum, and revisions are not contradicting the thesis.
- `reject`: only one lens supports the idea, or the strongest opposing lens exposes permanent impairment risk.
