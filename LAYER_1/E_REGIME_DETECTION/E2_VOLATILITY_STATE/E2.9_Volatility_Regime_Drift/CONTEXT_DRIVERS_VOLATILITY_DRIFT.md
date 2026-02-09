# Context-Drivers: Volatility Regime Drift

## Distortion Principles
Volatility Drift is the gradual, often imperceptible shift in the market's "Base Heat" (Volatility). Unlike a shock, this is a boiling frog scenario. It occurs when macro expectations, liquidity cycles, or risk premiums slowly re-price over weeks or months, changing the "Normal" parameters of the regime without a single catalyzing event.

- **Baseline Shift**: What was "High Volatility" last month is "Normal" this month.
- **Inertia**: Once a drift direction is established (increasing or decreasing volatility), it tends to persist until a structural break occurs.

## Policy Expectation Shifts
*   **The "Higher for Longer" Drift**: As the market slowly accepts a new rate regime, daily ranges expand permanently.
*   **The "Soft Landing" Drift**: As fear subsides, VIX drifts lower, and "Buy the Dip" becomes the dominant (low vol) behavior.

## Liquidity Cycles (Seasonality)
*   **Summer Drift**: June-August often sees a 20-30% reduction in average range due to volume drain.
*   **End-of-Year Drift**: December sees a collapse in liquidity but often an increase in "random" volatility (drift) due to book squaring.

## The "Boiling Frog" Trap
Traders using static stop-losses (e.g., "Always 20 pips") get destroyed during Volatility Drift.
*   **Upside Drift**: Stops get hunted because 20 pips is now "Noise" instead of "Structure."
*   **Downside Drift**: Targets are never hit because the market no longer has the energy to run 50 pips.

## Regime Disable Conditions
**output = RECALIBRATE_VOLATILITY_PARAMETERS** when:
1.  **ATR Slope**: The 20-Day Simple Moving Average of ATR(14) has a positive or negative slope for > 10 days.
2.  **Range Expansion/Contraction**: Current Week's Average Range is > 1.3x or < 0.7x the Previous Month's Average.
3.  **VIX Trend**: VIX makes a Higher High/Higher Low sequence on the Daily chart (Regime is shifting to High Vol).
