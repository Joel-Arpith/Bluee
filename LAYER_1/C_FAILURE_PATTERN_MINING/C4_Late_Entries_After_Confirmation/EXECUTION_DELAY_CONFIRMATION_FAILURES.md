# C4 — Late Entries After Confirmation (Execution Timing Failures)

Analysis of how waiting for "perfect" confirmation degrades trade mechanics and outcomes.

### Confirmation Delay Conditions

| Timing Condition | Execution Delay | Outcome |
| :--- | :--- | :--- |
| **Candle Close Validation** | Waiting for a full candle close on the entry timeframe | Entry fills at the extreme of the impulse, exposing the stop to the first mean-reversion pullback. |
| **Structure Retest Expectation** | Waiting for price to return deeply to the "perfect" level | Order is missed; trader executes a "chase" entry at a worse price after realization. |
| **3-Bar Reversal Pattern** | Waiting for the third bar to close to confirm the turn | Entry point is significantly distant from invalidation level; R:R becomes inverted (Risk > Reward). |
| **Indicator Lag Confirmation** | Waiting for moving averages or oscillators to cross "officially" | Price has already completed 60-80% of the move; entry fills near the take-profit zone. |
| **Multi-Timeframe Alignment** | Pausing to check HTF context after the signal fires | The "easy" portion of the move is missed; entry occurs in the noise/chop of the trend continuation. |
| **Risk Hesitation** | Calculating precise lot size while price is moving | Slippage forces entry at a level where technical invalidation is no longer mathematically viable. |
| **Safe Stop Placement** | Waiting for a new structural low to form for stop protection | Entry is delayed so long that the target is reached before the risk is managed. |
