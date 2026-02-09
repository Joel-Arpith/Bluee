# Structural Misalignment by Volatility Drift

**Regime Label:** `DRIFT_CALIBRATION_ERROR`

## Objective
To identify market conditions where volatility is changing *gradually* (Drift) rather than suddenly. This creates a "Boiling Frog" risks where traders apply rules from "Last Week's Volatility" to "This Week's Market", resulting in a slow but steady degradation of edge (e.g., stops getting tagged by 2 pips, targets missed by 5 pips).

## Structural Assumptions Eroded by Drift

### 1. The Fixed-Pip Stop Loss
- **Invalidated Assumption:** "A 10-pip stop is standard for this pair."
- **Drift Reality:** If Volatility drifts up (ATR expands from 20 to 30), a 10-pip stop becomes mathematically tighter. The "Structural Protected Low" is now within the "Noise" radius.
- **Result:** Being stopped out on valid trade ideas because the "Noise Floor" raised underneath you.

### 2. The Unadjusted Target
- **Invalidated Assumption:** "This sequence usually runs 50 pips."
- **Drift Reality:** If Volatility drifts down (ATR contracts from 50 to 30), a 50-pip target becomes a statistical outlier (2 Standard Deviations) rather than a norm.
- **Result:** Trades reverse just before TP because the target is now outside the market's reach.

### 3. Cycle Time Frequency
- **Invalidated Assumption:** "This pullback should last 30 minutes."
- **Drift Reality:** Lower volatility drifts equate to *slower* auctions. The same structural pullback now takes 2 hours.
- **Result:** Premature entry (impatience) or closing early because "it's taking too long."

## Early Signs of Misalignment

1.  **The "Close Call" Frequency:** You notice an unusual number of trades barely missing targets or barely hitting stops.
2.  **Rhythm Disconnect:** You feel "out of sync" with the speed of candles (too fast or too slow).
3.  **Wick Precision Loss:** Structural levels are being "painted over" (messy/soft interactions) rather than touching cleanly.

## Failure Clusters from Slow Change

- **Cluster:** Refusing to Size Down in Drifting Up-Vol.
    - *Error:* Maintaining fixed lot size while stops widen to accommodate drift.
    - *Reality:* Risk % explodes without you noticing until a Drawdown hits.
- **Cluster:** Forcing Range Trades in Drifting Breakout Mode.
    - *Error:* The ranges are getting wider (Drift), but you are shorting the *old* range high.
    - *Reality:* You are unknowingly fading a volatility expansion trend.
