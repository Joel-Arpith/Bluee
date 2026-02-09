# Single-Candle Liquidity Sweep (Regime Analysis)

## Definition
A **Single-Candle Sweep** (SCS) occurs when a *single* candle opens, sweeps a liquidity level, and closes back within the range (often closing near the open or opposite extreme). It is the most efficient form of liquidity collection.

## Session-Based Observations

### Asia Session (00:00 - 08:00 GMT)
*   **Behavior**: Low Probability SCS.
*   **Observation**: True single-candle reversals are rare in Asia due to lower volume. A "sweep" candle often requires 2-3 subsequent candles to confirm the move.
*   **Failure Condition**: Trusting a 15m SCS in Asia. It usually lacks the inertia to sustain a move and is often re-swept by London.

### London Session (07:00 - 10:00 GMT)
*   **Behavior**: The "Open Drive" SCS.
*   **Observation**: London often opens with a single erratic candle that spikes a level (Asia High/Low) and immediately retracts.
*   **Golden Signature**: A 15m candle that sweeps >10 pips and closes as a hammer/shooting star at 07:15 or 08:00 GMT is a high-confidence entry.
*   **Failure**: If the next candle breaks the SCS extreme, the setup is void.

### New York Session (12:00 - 15:00 GMT)
*   **Behavior**: News-Driven Volatility.
*   **Observation**: SCS in NY is almost always tied to news (e.g., 13:30 GMT data release).
*   **Risk**: Slippage and spread widening make trading the SCS itself dangerous. The entry is usually on the *retest* of the SCS wick, not the candle close.

## Regime-Conditioned Failures

### News vs. Non-News Environment
*   **Non-News**: SCS is highly reliable. It represents pure technical rejection (orders filled).
*   **News (CPI/NFP)**: SCS is **unreliable**. A single candle sweep during high impact news is often just the first leg of volatility. Price frequently revisits extremities.
*   **Failure Rule**: Never assume a News SCS holds. Wait for structure formation (M or W pattern) on lower timeframes.

### Trend vs. Range
*   **Range (Works)**: At range boundaries, an SCS is the perfect entry trigger. It shows immediate rejection of "unfair prices".
*   **Trend (Fails)**: A counter-trend SCS (e.g., shooting star in an uptrend) is often just profit-taking, not a reversal. The wick gets filled.
*   **Trend (Works)**: A *with-trend* SCS (e.g., sweeping a previous candle low in an uptrend) is a powerful continuation signal (L-30 or H-30 setup).

## Logic Gates ("Works in X, Fails in Y")

| Condition | Works (Reversal/Reaction) | Fails (Continuation/Fill) |
| :--- | :--- | :--- |
| **Candle Shape** | Long Wick, Small Body (Pinbar) | Small Wick, Large Body (Marubozu) |
| **Context** | Sweeps Major Pivot High/Low | Sweeps Minor Intraday Noise |
| **Follow-Up** | Next candle breaks opposite | Next candle trades inside wick |
| **Environment** | Normal Volatility | News Event / Low Liquidity (Spread gaps) |
