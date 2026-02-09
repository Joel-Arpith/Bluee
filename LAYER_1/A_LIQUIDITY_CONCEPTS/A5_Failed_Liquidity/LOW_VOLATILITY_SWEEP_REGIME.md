# Sweep During Low Volatility: Regime Analysis

## Definition
A **Low Volatility Sweep** occurs when price probes a liquidity level during a period of market compression (low ATR, tight ranges, or pre-news quiet). These sweeps are often "mechanical" rather than "strategic," meaning they lack the volume required to sustain a reversal.

## Session-Based Observations

### Asia Session Compression (00:00 - 08:00 GMT)
*   **Behavior**: Non-Event Sweeps.
*   **Observation**: In a tight Asian range (compression), price may wick beyond a level but fail to displace.
*   **Significance**: This is often just "noise." The sweep triggers a few retail stops but finds no institutional counterparties to reverse the flow. 
*   **Outcome**: Price drifts back into the middle of the narrow range. These sweeps have zero predictive value for the daily trend.

### Pre-Event Quiet Periods (T-Minus 2-4 Hours)
*   **Behavior**: The "Dead Zone" Sweep.
*   **Observation**: Before major events (NFP, CPI, Central Bank Rate decisions), volatility dries up. Sweeps during this time are notoriously fickle.
*   **Why they fail**: Large players have already positioned themselves or are sidelined. A sweep in this "vacuum" is easily manipulated or represents lack of liquidity rather than a hunt.
*   **Verdict**: Any signal generated during an ATR contraction phase preceding a major catalyst is a trap.

### Late New York / Settlement Period (17:00 - 21:00 GMT)
*   **Behavior**: The "Low-Volume Drift."
*   **Observation**: Price takes an intraday high/low after the London close.
*   **Analysis**: Without the London liquidity, the sweep lacks the "inertia" to reverse. It's often just a "rounding out" of the daily range for settlement purposes.

## Regime-Conditioned Failures

### ATR Contraction Environments
*   **Rule**: Reversal signals require **Volatility Expansion.**
*   **Observation**: In a low-vol regime (ATR < average), a sweep is often just a "range expansion" into a slightly wider range. 
*   **Failed Rejection**: Price sweeps, but instead of a fast rejection candle, it produces a series of small, overlapping candles (Chop).
*   **Significance**: The market is in "Accumulation Mode" for a volatility spike. Fading the sweep is dangerous because the eventually expansion will likely be explosive and non-directional relative to the low-vol sweep.

## Identification Signals of Low-Vol Failure

| Feature | Valid Sweep (High Vol) | Low Vol Sweep (Invalid) |
| :--- | :--- | :--- |
| **Expansion** | High displacement / Fast move | Slow, overlapping candles |
| **Slippage** | High (indicating volume hunt) | Low (indicating lack of orders) |
| **Candle Sequence** | Large body, small wick rejection | Small body, multiple wicks |
| **Spread** | Tightens (High liquidity) | Widens (Low liquidity drift) |

## Logic Gates ("Works in X, Fails in Y")

| Condition | Works (Valid Setup) | Fails (Low Vol Trap) |
| :--- | :--- | :--- |
| **Volatility**| Rising / Spike | Contracting / Flat |
| **Context** | Session Peak (London/NY Open) | Off-peak (Late Asia/Lunch) |
| **Time to Event** | Post-News stabilization | T-Minus 60 mins to News |
| **Range Expansion**| Significant % of daily range | Minor drift (< 5 pips) |
