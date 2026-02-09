# Context-Participation: Volatility Decay

## Distortion Principles
Volatility Decay led by "Participation Withdrawal" is a dangerous state of "False Stability." Unlike "Regime Stability" (where buyers and sellers agree on value), Participation Decay occurs because market makers and large players have left the building. The market is quiet not because it is safe, but because it is empty.

- **The "Hollow" Calm**: Low volatility masks thin liquidity. A single market order can cause disproportionate slippage.
- **Drift vs. Trend**: Price movement is often random "inventory drift" rather than directed flow.

## Session Thinning
Predictable windows of withdrawal.
*   **The "Lunch Hour" (12:00-13:30 NY)**: Algorithms dial down participation. Reversals here are often fake.
*   **The "Friday Close"**: Institutional books are balanced. Any remaining movement is retail noise or liquidation drift.

## Post-Event Inactivity
The "Coma" phase after a shock.
*   **Adrenaline Crash**: After a high-volatility event (e.g., NFP), the market often goes completely dead for 2-3 hours.
*   **The Trap**: Traders looking for "Continuation" force trades in a dead market, getting chopped by spread costs and random ticks.

## Fragility
*   **Flash Crash Risk**: In a thin market, a "Fat Finger" error or a minor news headline can cause a 50-pip spike in seconds because there are no limit orders to absorb it.
*   **Rule**: If the market is "Too Quiet" (Volume < 30% Avg), reduces leverage. Safety is an illusion.

## Regime Disable Conditions
**output = DISABLE_ALL_STRATEGIES** when:
1.  **Volume Collapse**: Current Volume is < 40% of the 20-period average.
2.  **Spread Widening**: Volatility is low (ATR is dropping), but Spreads are increasing. (Market Makers are signaling danger/disinterest).
3.  **Time of Day**: It is 17:00-18:00 NY (Rollover). Do not trade.
