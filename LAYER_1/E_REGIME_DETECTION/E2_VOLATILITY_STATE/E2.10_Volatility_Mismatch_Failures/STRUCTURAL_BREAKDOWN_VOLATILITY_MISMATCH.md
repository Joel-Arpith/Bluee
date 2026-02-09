# Structural Breakdown by Volatility Mismatch

**Regime Label:** `MISMATCH_STRATEGY_INVALIDATION`

## Objective
To identify distinct failure modes where the trading strategy is fundamentally sound, but the *interaction* with the specific volatility regime causes it to fail. This is the "Right Setup, Wrong Environment" diagnostic.

## Structural Assumptions Invalidated by Mismatch

### 1. The Breakout Expectation (Mismatch: Compression)
- **Strategy:** "Buy the Break of Resistance."
- **Regime:** Volatility Compression (E2.1).
- **Why it Fails:** Breakouts require *excess energy* to displace price. Compression is a state of *conserving energy*. Breakouts in this environment are 90% likely to be traps (Stop Runs).
- **Result:** Death by 1000 Cuts. Buying highs, checking back, stopping out, repeating.

### 2. The Mean Reversion Expectation (Mismatch: Expansion)
- **Strategy:** "Sell the Extension to the Mean (RSI Divergence)."
- **Regime:** Volatility Expansion (E2.2).
- **Why it Fails:** Expansion is a state of *escaping* the mean. Indicators like RSI or Bands stay "Overbought" for the entire duration of the move.
- **Result:** Stepping in front of a freight train. Adding to losers because "it has to pull back."

### 3. The Precision Entry (Mismatch: Sustained Elevation)
- **Strategy:** "Limit buy at the exact order block proximal line."
- **Regime:** Sustained Elevated Volatility (E2.6).
- **Why it Fails:** Elevated volatility implies "thick" levels and noise. Price will often spike through the precise level by 10-20 pips before respecting it.
- **Result:** Stopped out on the wick of the candle that goes to target.

## Conditions where Structure Becomes Non-Actionable

1.  **News Drift:** During pre-news dullness, structure is "brittle". It breaks easily but doesn't go anywhere.
2.  **Harmonic Dissonance:** When H1 is expanding (Trending) but M5 is compressing (Chopping). LTF traders get chopped up while the HTF trend is technically intact.

## Failure Clusters from Volatility Blindness

- **Cluster:** The "Range Trader" in a Trending Market.
    - *Error:* Shorting every new high because "Highs are for selling" (Range logic).
    - *Outcome:* Account blowout during a multi-day expansion.
- **Cluster:** The "Trend Trader" in a Ranging Market.
    - *Error:* Buying the breakout of every minor consolidation.
    - *Outcome:* Consistently buying the top of the range and selling the bottom (Inverse Edge).
