# Data Insufficiency: Failure Cases

## Distortion Principles
Data Sufficiency Failure occurs when a trader builds a "Full Picture" from "Partial Pixels." It is a failure of **Context Scope**. The trader assumes that the subset of data they are looking at (e.g., the last 5 minutes) contains all the necessary information to make a high-probability decision. It rarely does.

- **The Keyhole Effect**: Looking through a keyhole (M1 Chart) prevents you from seeing the fire burning down the house (Daily Chart).
- **The Sample Bias**: Assuming the last 3 candles represent the entire market personality.

## Limited Sample Size (The N=1 Fail)
*   **The Scenario**: Price makes one strong Bull Candle.
*   **The Insufficiency**: Trader assumes "Momentum is Shifted" based on *one data point*.
*   **The Failure**: A single candle is noise. A three-candle sequence is a pattern. A swing structure is a trend. The trader buys the "noise" and gets stopped out by the "trend."

## Truncated Session Data (The Blind Breakout)
*   **The Scenario**: London Open. Price breaks yesterday's high.
*   **The Insufficiency**: Trader ignores the Asia Range context (which was a 10-pip compression).
*   **The Failure**: The "Breakout" runs 5 pips (100% of the Asia Range) and exhausts. The trader targeted 20 pips. The target was mathematically impossible given the volatility context.

## Missing Higher-Timeframe Context (The Micro-Vision)
*   **The Scenario**: A Double Top forms on the 1-minute chart.
*   **The Insufficiency**: Trader doesn't check the 1-hour chart.
*   **The Failure**: The 1-minute Double Top is actually a "Bull Flag" on the 1-hour chart. The trader shorts the flag and gets run over by the HTF trend.

## Regime Disable Conditions
**output = DISABLE_CONTEXT_BLINDNESS** when:
1.  **History Limitation**: Attempting to trade a new asset without reviewing at least 1 month of Daily Candles.
2.  **Zoom-In Errors**: Taking a trade based *only* on the M1 chart without checking M15/H1/H4 alignment.
3.  **Low Data Density**: Attempting technical analysis during "Pre-Market" hours where volume is < 10% of average (The data is thin and unreliable).
