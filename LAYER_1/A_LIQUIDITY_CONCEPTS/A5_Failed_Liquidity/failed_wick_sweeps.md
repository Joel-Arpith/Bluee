# Failed Liquidity Concept: Wick-Only Sweeps

## 1. The "Hovering" Wick (Acceptance vs. Rejection)
**Outcome:** "I saw the wick and sold, but price just sat there and then pushed through."
**Mechanism:**
- Price aggressively wicks above a high.
- Trader interprets this as immediate rejection (selling pressure).
- **Reality:** Price does not displace downward. It "hovers" within the wick's range.
- The market is *accepting* the higher prices, not rejecting them.
- A slow grind upwards follows, engulfing the wick entirely.
- **Failure Condition:** Confusing price discovery (probing higher) with price rejection.

## 2. The "Fill" Wick Trap
**Outcome:** "Perfect wick rejection off the level, but it immediately reversed against me."
**Mechanism:**
- A wick forms exactly at a high timeframe level.
- Trader sells the close of the wick candle.
- The wick was not a rejection of value, but simply an algorithm filling a liquidity gap (Fair Value Gap/Imbalance) just above the high.
- Once filled, price stabilizes and creates a higher low, continuing the trend.
- **Failure Condition:** Assuming a wick is a reversal signal when it was just an inventory fill.

## 3. The News Spread Phantom
**Outcome:** "The chart showed a sweep, but my order triggered high and I got stopped instantly."
**Mechanism:**
- High volatility event creates a massive wick on the chart.
- Trader assumes this price action represents legitimate trading activity/rejection.
- **Reality:** The wick was mostly spread widening (bid/ask splitting), not actual transaction volume at the extreme.
- Price snaps back to the median, but the trader is now stuck in a trade based on "phantom" structure.
- **Failure Condition:** Trusting candle geometry during low-liquidity/high-volatility windows.

## 4. The Single-Candle Bias
**Outcome:** "Huge rejection wick, so I went short. Next candle was a green marubozu."
**Mechanism:**
- Trader focuses entirely on the shape of a single candle (e.g., Shooting Star).
- Ignores the "context velocity": The move *up* to create the wick was extremely strong.
- The "rejection" was just profit-taking, not new selling.
- The trend resumes immediately on the next candle.
- **Failure Condition:** Weighting single-candle patterns over prevailing momentum.
