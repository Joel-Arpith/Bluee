# Structural-Lag: Late Recognition

## Distortion Principles
Transition Lag occurs when "Confirmation Bias" delays the recognition of a new regime. Traders wait for "Perfect Structure" (e.g., Higher High + Higher Low + Moving Average Cross), but by the time all conditions are met, the impulse leg is exhausted. The structure confirms the *past*, not the *future*.

- **The Verification Cost**: Every additional confirmation signal comes at the cost of Price. Waiting for the 5-minute close costs 10 pips. Waiting for the 15-minute close costs 20 pips.
- **The "Safe Entry" Trap**: The entry that feels "Safest" (most confirmed) is often the "Riskiest" (closest to reversion).

## Multiple Confirmations (The Lag Stack)
*   **The Look**: Price reverses V-Shape. The trader waits.
*   **The Wait**:
    1.  Break of Structure (Lag: 5 mins)
    2.  Pullback to Support (Lag: 15 mins)
    3.  Engulfing Candle (Lag: 20 mins)
*   **The Entry**: The trader enters *after* the market has already moved 40 pips. The "smart money" is already taking profit.

## Persistence Bias (Fighting the Shift)
*   **Observation**: The trend is down. Price breaks up strongly.
*   **The Bias**: "It's just a pullback." (Denial).
*   **The Recognition**: The trader finally flips to Bullish only after the price hits a higher timeframe resistance.
*   **Result**: Buying the exact top of the first leg.

## Regime Disable Conditions
**output = DISABLE_LATE_ENTRIES** when:
1.  **Extended Range**: Entry signal occurs when price is > 1.5x ADR from the day's open.
2.  **Impulse Exhaustion**: The entry candle comes after 3 consecutive impulse candles (buying the climactic move).
3.  **Distance from Mean**: Price is > 3 Standard Deviations from VWAP when the signal finally confirms.
