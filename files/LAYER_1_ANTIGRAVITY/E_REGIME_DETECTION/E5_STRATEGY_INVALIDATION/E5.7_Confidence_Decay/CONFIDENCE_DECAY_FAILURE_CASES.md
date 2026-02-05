# Confidence Decay: Failure Cases

## Distortion Principles
Confidence Decay is a "State of Execution" where the Trader's internal calibration is misaligned with the Market's external reality. It is characterized by **Latency** (Hesitation) and **Filtering** (Over-Confirmation). The failure is not in the strategy's logic, but in the *human bottleneck* executing it.

- **The Hesitation Tax**: The optimal entry window (the "Edge") is often only 1-2 minutes wide. Hesitation pushes the entry outside this window, transforming a +2R winner into a -1R loser.
- **The Information Asymmetry**: The trader demands *more* information (confirmation) than the market is willing to give for the price they want to pay.

## The Hesitation Tax (The Chase)
*   **The Scenario**: A clean Breakout signal prints.
*   **The Decay**: Trader freezes. "Is it real? Let me check the 1-minute chart. Let me check the news."
*   **The Failure**: Price moves 15 pips in the intended direction. Trader finally enters ("FOMO"). The inevitable pullback happens immediately. The Stop Loss is hit not because the direction was wrong, but because the Entry Price was 15 pips too bad.

## Over-Confirmation (The Late Arrival)
*   **The Scenario**: Reversal setup.
*   **The Decay**: Trader ignores the Candle Pattern. Ignores the Structure Break. Waits for the Moving Average Cross (Lag).
*   **The Failure**: By the time the MA crosses, the reversal is 70% complete. The trader is selling the bottom of the move, providing exit liquidity for the early shorts.

## Execution Inconsistency (The Randomizer)
*   **The Scenario**: 5 valid signals appear in a session.
*   **The Decay**: Trader takes Signal 1 (Loss), Skips Signal 2 (Win), Skips Signal 3 (Win), Takes Signal 4 (Loss).
*   **The Failure**: The strategy has a 60% win rate, but the trader has a 0% win rate. Selective execution destroys the "Law of Large Numbers" that trading edges rely on.

## Regime Disable Conditions
**output = DISABLE_TRADER_EXECUTION** when:
1.  **Latency Breach**: Entry execution occurs > 2 minutes after the Signal Candle closed.
2.  **Order Cancellation**: Canceling a valid limit order because "it looks scary" (Emotional interference).
3.  **Micro-Management**: Moving stop loss to start > 3 times in the first 10 minutes of a trade.
