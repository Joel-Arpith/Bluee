# Delayed Reversal After Liquidity Grab (Regime Analysis)

## Definition
A **Delayed Reversal** (or Accumulated Reversal) occurs when price sweeps a liquidity level but does not reverse immediately. Instead, it consolidates *below/above* the level (acceptance?) before failing and reversing back into the range. This is the "Trap -> Build -> Reverse" sequence.

## Session-Based Observations

### Asia Session (00:00 - 08:00 GMT)
*   **Behavior**: The Slow Death.
*   **Observation**: Asia often sweeps a level and then drifts sideways for hours.
*   **Outcome**: This "Delayed Reversal" is usually just a lack of volume. Ideally, the *real* reversal happens when Frankfurt/London comes online and injects volume to push price back into the range.
*   **Timing**: Sweep at 01:00, Reversal at 07:00.

### London Session (07:00 - 10:00 GMT)
*   **Behavior**: The "Intraday Accumulation".
*   **Observation**: London sweeps a level, finds no sellers, and spends 30-45 mins building a base (M/W formation) before reversing.
*   **Key Window**: If the reversal hasn't happened by 10:00 GMT (London Close/NY Lunch), the trade is often dead or will be reset by NY.

### New York Session (12:00 - 15:00 GMT)
*   **Behavior**: Post-News Distribution.
*   **Observation**: High impact news creates a spike (sweep). Price then consolidates for 15-20 mins (digesting the news) before reversing trend.
*   **Failure Condition**: Mistaking "Flagging" for "Reversal Accumulation". If price flags *tightly* against the level after a sweep, it's often preparing to break *through*, not reverse.

## Regime-Conditioned Failures

### Volatility Regime: Contraction (Range)
*   **Works In**: Range Extremes. A delayed reversal at a range high is powerful. The "Time" spent above the level induces breakout traders to buy, making the subsequent drop more violent (Long liquidation).
*   **Logic**: Time = Trap. The longer it stays seemingly "accepted" above resistance, the more stops are generated for the reversal.

### Volatility Regime: Expansion (Trend)
*   **Fails In**: Strong Impulse. If price sweeps a level and consolidates during a Trend Day, it is usually a **Continuation Flag**.
*   **Rule**: In a trend, "Delayed Reversal" = "Continuation". Do not short a consolidation at the high of a bullish trend day.

### Accumulation vs Drift Gates

| Feature | Delayed Reversal (Accumulation) | Drift (Weakness/Continuation) |
| :--- | :--- | :--- |
| **Structure** | Clear micro-structure (Lower Highs formed) | Formless, overlap, messy |
| **Volume** | Spikes on the *reversal* candles | Low/Flat throughout |
| **Level** | Price keeps *failing* to revisit the extreme | Price hugs the extreme wick |
| **Catalyst** | Wait for Session Change (e.g., Pre-NY) | Stays in same session logic |

## Logic Gates ("Works in X, Fails in Y")

| Condition | Works (Valid Trap) | Fails (Continuation) |
| :--- | :--- | :--- |
| **Session** | Pre-London (Asia Drift -> London Reverse) | Mid-NY (Trend Flag) |
| **Time Above Level** | 30 - 90 mins | > 2 hours (Acceptance) |
| **Price Action** | Rounded Top / Head & Shoulders | Tight Bull Flag / Pennant |
| **Volatility** | Contracting (Drying up) | Expanding (Building pressure) |
