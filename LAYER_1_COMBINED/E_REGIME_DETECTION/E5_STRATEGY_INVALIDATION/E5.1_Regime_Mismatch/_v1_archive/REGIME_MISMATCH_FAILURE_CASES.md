# Regime Mismatch: Failure Cases

## Distortion Principles
Regime Mismatch is the single greatest destroyer of trading edge. It occurs when a trader applies a specific strategy (e.g., Breakout or Mean Reversion) to a market condition that is mathematically hostile to that strategy. The failure is not in the execution; it is in the *Assumption*.

- **The Assumption Trap**: The setup looked "Perfect" according to the textbook, but the textbook assumed a different Volatility/Liquidity environment.
- **The "Convincing" Signal**: The signal is often *more* clear in the wrong regime because the lack of friction allows price to move fast... right into a trap.

## Trend Logic in Range (The Bull Trap)
*   **The Scenario**: Price has been ranging for 4 hours. It pushes to the Range High.
*   **The Mismatch**: Trader applies **Breakout Logic** (Buy the High) inside a **Mean Reversion Regime**.
*   **Why it was convincing**: A sudden burst of momentum (Stop Run) looked like an "Impulse."
*   **The Failure**: Price hits the Liquidity Pool above the high and aggressively reverses. The trader is trapped at the absolute high.

## Range Logic in Trend (The Steamroller)
*   **The Scenario**: Price is trending strongly up (High Adx).
*   **The Mismatch**: Trader applies **Overbought/Oversold Logic** (Fade the High) inside a **Momentum Regime**.
*   **Why it was convincing**: RSI was at 80. Price was at a "Resistance Level."
*   **The Failure**: In a trend, "Overbought" is a signal of strength, not exhaustion. The market pauses briefly and then blasts through the seller.

## Transition Blindness (The Whipsaw)
*   **The Scenario**: Market is shifting from Low Vol to High Vol (News).
*   **The Mismatch**: Trader applies **Stability Logic** (stops based on recent ATR) inside a **Shock Regime**.
*   **The Failure**: Spread expansion triggers the stop before the move even happens. The logic was fine; the risk parameters were oblivious to the regime shift.

## Regime Disable Conditions
**output = DISABLE_STRATEGY_EXECUTION** when:
1.  **Metric Conflict**: Strategy requires Low Vol, but ATR is rising. Strategy requires Trend, but ADX < 20.
2.  **Wrong Mechanics**: Attempting to "Sell Limit" (Passive Liquidity) in front of a "High Volatility Spike" (Aggressive Flow).
3.  **Context blindness**: Taking a signal that formed entirely during a "Transition Uncertainty Window."
