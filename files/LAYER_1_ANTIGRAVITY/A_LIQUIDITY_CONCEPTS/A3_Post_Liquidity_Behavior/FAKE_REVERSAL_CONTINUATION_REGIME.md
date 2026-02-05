# Fake Reversal Followed by Continuation (Regime Analysis)

## Definition
A **Fake Reversal** occurs when price sweeps a liquidity level and produces a "textbook" reversal signal (e.g., a Pinbar, Engulfing candle, or MSS) that induces counter-trend traders, only to stop them out and continue in the original direction. This is often called a "Stop-Out-of-the-Stop-Run."

## Session-Based Observations

### London Session (07:00 - 10:00 GMT)
*   **Behavior**: The "Early Reversal Trap".
*   **Observation**: London often sweeps Asia High/Low at 07:15 and produces a sharp 1m/5m reversal signature.
*   **Continuation**: If this reversal fails to reach the 50% of the Asia range and instead builds a flag against the extreme, it is a fakeout.
*   **Significance**: The true intent of the session is trend expansion. The fake reversal clears out early reversal-seekers to provide further fuel (their stop-loss buy/sell orders) for the expansion.

### New York Session (12:00 - 15:00 GMT)
*   **Behavior**: The "Lunch-Time Trap".
*   **Observation**: NY often creates a reversal signal around 12:00 - 13:00 GMT (Lunch) following a morning sweep.
*   **Continuation**: Once the NY PM session (14:00 GMT) begins, the morning reversal is invalidated, and price continues the primary trend.
*   **News Context**: If news at 13:30 GMT sweeps and reverses, but then fails to hold structural lows/highs, it is a "Volatility Fade" leading to Trend Resumption.

## Regime-Conditioned Behaviors

### Volatility Regime: Expansion (Trending)
*   **Works In**: Major Trend Days. On a dedicated "Trend Day," every reversal signal is a "Fake Reversal."
*   **Outcome**: Price uses the "Trap" to build a higher floor. The fake reversal creates a consolidated base from which the next leg of the trend launches.
*   **Observation**: The "V-Shape" failure. Reversal starts fast, slows down midway, then V-shapes back through the extreme.

### Volatility Regime: Contraction (Ranging)
*   **Fails In**: True Ranges. In a range, fake reversals that lead to continuation are rare. 
*   **Breakout Signal**: If a fake reversal happens at a range extreme and price continues *out* of the range, it is the primary signal that the regime has shifted from Ranging to Trending.

## Identification Signatures

| Feature | Valid Reversal (Hold) | Fake Reversal (Continuation) |
| :--- | :--- | :--- |
| **Reaction Depth** | Retraces > 50% of Previous Move | Retraces < 38.2% and Stalls |
| **Time at Level** | Rejects and Leaves (V-Shape) | Lingers / Flags against the High/Low |
| **Candle Sequence** | Sustained opposing candles | Reversal candles are immediately engulfed |
| **Trend Context** | Counter-HTF Exhaustion | With-HTF Acceleration |

## Logic Gates ("Works in X, Fails in Y")

| Condition | Works (Continuation) | Fails (Reversal) |
| :--- | :--- | :--- |
| **Session** | London (Post-Asia Clear) | Asia (Range Bound No-Man's-Land) |
| **HTF Bias** | Strong HTF Alignment | HTF Duality / Chop |
| **Volume** | High on the *break* of the fakeout | High on the *initiation* of rejection |
| **Price Action** | Tight consolidation at the high | Wide erratic wicks (News) |
