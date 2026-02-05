# Participation-Rebalancing: Post-News Distortion

## Distortion Principles
Immediately following a News Impulse (5-15 minutes post-release), the market enters a "Rebalancing Phase." The initial move was algorithmic (Vacuum); the secondary move is human (Assessment). Distortion occurs because the liquidity pulled prior to the event slowly returns, often causing price to drift back toward the origin simply to fill the order book gaps.

- **Imbalance Correction**: The "Wick Fill." Price spiked 50 pips on 100 contracts. Now, 1,000 contracts of sell orders appear at top, pushing price down 30 pips just to find a buyer.
- **The "Hangover"**: Volatility remains high, but Directionality often collapses.

## Participation Drop-off
*   **The Algo Switch-Off**: High-Frequency Trading (HFT) algorithms often have a "Time Decay" logic. They trade the event for 300 seconds (5 mins) and then stop.
*   **Retail Bag-Holding**: At Minute 6, retail traders see the big candle and enter "Continuation" trades. But the institutional driver has already left. Price stalls and reverses.

## Failed Follow-Through
*   **Breakout + Retest Failure**: Traders wait for a pullback to key levels.
*   **Why it fails**: The "Key Level" was broken by a gap, not structure. There is no memory at that level. Price slices through it as if it wasn't there.

## Regime Disable Conditions
**output = DISABLE_CONTINUATION_LOGIC** when:
1.  **Time**: 5 minutes < T < 15 minutes post-release.
2.  **Volume Decay**: Volume drops > 50% from the Event Candle to the current candle.
3.  **Wick Rejection**: The Event Candle closes with a wick > 50% of its total range (Rejection of the vacuum move).
