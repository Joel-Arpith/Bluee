# C1 — Fake Breakouts (Execution Timing Failures)

Analysis of failures caused by execution delays and timing lapses during breakout events.

### Entry Timing Failure Conditions

| Condition | Execution Delay | Outcome |
| :--- | :--- | :--- |
| **Intra-bar Breakout Velocity** | Waiting for candle close on entry timeframe | Entry at local price exhaustion before immediate reversal. |
| **Clean Breakout (No Pullback)** | Waiting for a structural retest that never materializes | Missing the move followed by late "FOMO" entry at the reversal point. |
| **Level Penetration Buffer** | Waiting for price to exceed level by fixed pips/ticks | Entry coincides with the terminal point of a liquidity sweep (wick). |
| **High Volatility Expansion** | Hesitation due to slippage/spread concerns | Entry at a significantly worse price where risk-to-reward is no longer viable. |
| **HTF Level Contact** | Delaying execution until multiple LTF confirmations align | Price has already tagged HTF resistance/support and reversed during the delay. |
| **Late Confirmation Signal** | Waiting for lagging indicator cross (e.g., EMA) after break | Trade is entered when the momentum that caused the break is already fading. |
| **Pre-News Bracket** | Delaying entry until news release volatility settles | Missed initial expansion followed by entry into the subsequent whip-saw reversal. |
