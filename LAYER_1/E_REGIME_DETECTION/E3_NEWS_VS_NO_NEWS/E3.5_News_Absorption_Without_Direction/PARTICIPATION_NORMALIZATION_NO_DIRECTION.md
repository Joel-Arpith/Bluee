# News Absorption without Direction (Participation Normalization)

**Regime Label:** `NEWS_ABSORPTION_NEUTRALITY`

## Objective
To identify the market phase where liquidity re-enters the market after a news event, but does so *evenly* on both the Bid and Offer sides. This results in the "Cancellation" or "Absorption" of the news shock, returning the market to its pre-event balance rather than initiating a new trend.

## Participation Normalization Patterns

### 1. The "Full Retrace" (The Round Trip)
- **Pattern:** The news spike shoots up/down, stops, and then slowly grinds one-way back to the exact pre-release price.
- **Signal:** Volume stays consistent on the way back (normalization), indicating acceptance of the old price.
- **Meaning:** The news was judged implicitly as a "Non-Event" or "Priced In." The market has cleaned the order book and returned home.

### 2. The Symmetric Expand-and-Contract (The Doji)
- **Pattern:** Price blasts both Highs and Lows (Expansion) and then centers itself directly in the middle of the range.
- **Signal:** The "Fair Value" line (POC) remains unchanged despite massive volatility boundaries.
- **Meaning:** Disagreement was high (volatility), but Consensus remained unchanged (price).

### 3. Bid-Ask Equalization
- **Pattern:** Post-news spreads tighten, and Level 2 depth refills equally 10 ticks up and 10 ticks down.
- **Signal:** Lack of "Aggressor" flow. Attempts to break the high are met with icebergs; attempts to break the low are met with absorption.
- **Meaning:** The market is "Boxing" the price. Value is trapped.

## Conditions Sustaining Neutrality

1.  **Conflicting Data:** The Headline was Bullish, but the details were Bearish (or vice versa). Algorithms deadlock.
2.  **Awaiting Heavier Catalyst:** This news (e.g., PPI) was absorbed because everyone is waiting for the *real* news (e.g., FOMC) tomorrow.
3.  **Option Pinning:** Large Open Interest strikes act as magnets, absorbing all directional volatility into a specific price.

## Structural Assumptions Invalidated by Balance

- **"Volatility = Trend Start":** False. Volatility can exist purely to facilitate volume (inventory transfer) without moving price.
- **"The Spike is the Guide":** False. In absorption regimes, the spike is an outlier, not a directional cue.
- **"Breakout imminent":** False. Absorption creates dead ranges. Breakouts fail because there is no imbalance to fuel them.

## Failure Clusters from Symmetric Interpretation

- **Cluster:** The "Flag" Trader.
    - *Error:* Interpreting the consolidation after the spike as a "Bull Flag" (Continuation).
    - *Outcome:* The flag is actually a "Distribution" back to the mean. It breaks down and returns to the start.
- **Cluster:** The "Volatility Breakout" System.
    - *Error:* Buying the break of the news high.
    - *Outcome:* The high is the absolute top of the absorption range. Instant reversal.
