# Volatility Mismatch: Failure Cases

## Distortion Principles
Volatility Mismatch occurs when the "Speed" of the market contradicts the "Speed" of the trading execution. It is a failure of **Calibration**. Strategies calibrated for 10-pip rotations will fail in 50-pip expansions, and strategies calibrated for 50-pip breakouts will bleed to death in 10-pip compressions.

- **The Speed Trap**: Driving 100mph in a school zone (High Vol strategy in Low Vol market) = Crashes (Overtrading/Whipsaw).
- **The Slow Lane**: Driving 20mph on the Autobahn (Low Vol strategy in High Vol market) = Getting run over (Fade attempts destroyed).

## Low-Vol Assumptions in Expansion (The Hot Knife)
*   **The Scenario**: Price breaks a range and expands 30 pips in 2 minutes.
*   **The Mismatch**: Trader assumes "Mean Reversion" because the move looks "Overextended" relative to the *previous* 4 hours.
*   **The Failure**: The previous 4 hours are irrelevant. The regime has shifted. The trader fades the breakout, providing liquidity for the trend to go another 50 pips.

## High-Vol Assumptions in Compression (The Chop)
*   **The Scenario**: Market enters a Lunchtime Lull (Dead Zone).
*   **The Mismatch**: Trader enters a Breakout order, expecting a 40-pip runner.
*   **The Failure**: Price breaks by 3 pips, triggers the entry, and reverts. The trader holds for a target that mathematically cannot be reached in the current volatility environment.

## Shock Ignorance (The Event Risk)
*   **The Scenario**: NFP Release.
*   **The Mismatch**: Trader keeps their standard 10-pip stop loss active.
*   **The Failure**: Spread widens to 15 pips instantly. The stop is triggered by the spread alone, even if the price goes in the right direction. This is a failure to respect "Liquidity Cost."

## Regime Disable Conditions
**output = DISABLE_STRATEGY_EXECUTION** when:
1.  **Compression Mismatch**: Attempting Breakouts when Bollinger Band Width is at a 4-hour high (Contraction imminent, not Expansion).
2.  **Expansion Mismatch**: Attempting Fades when price is > 3 ATR from VWAP (Statistical Extremes usually continue in High Vol).
3.  **Calibration Error**: Target Profit > ATR(14) in a Low Volatility Regime (Unrealistic Expectation).
