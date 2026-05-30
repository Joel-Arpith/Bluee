# News-Context: Trend Exhaustion without Reversal

## Distortion Principles
Trend exhaustion is not always a signal of impending reversal. Often, it is simply the result of meaningful participation exiting the market after a news event or during a dead zone, leaving price to drift aimlessly.

- **Participation Withdrawal**: The primary driver of the move has left. There is no one left to push price further, but also no one interested in reversing it.
- **Zombie Trends**: Price structures that look like flags or consolidations but have zero breakout potential.

## Post-Event Drop-off
The immediate cessation of volatility after the initial news impulse is absorbed.
*   **Characteristics**:
    *   Volume drops >70% within 15 minutes of the impulse peak.
    *   Candles become small and overlapping (doji/spinning tops).
    *   Price may drift slightly in the direction of the impulse but lacks conviction.
*   **Outcome**: Typically results in a multi-hour range, not a reversal. Reversal traders get chopped up expecting a "fade."

## Inactivity vs. Reversal
Distinguishing between "running out of gas" and "hitting a wall."
*   **Reversal Signature**: High volume rejection at a level, sharp wicks, immediate counter-pressure.
*   **Inactivity Signature**: Low volume stall, lack of wicks, slow grind to a halt.
*   **Rule**: If volume is dead, the move is dead. Do not trade the reversal; close the position.

## Stalled Continuation
Trends that pause due to time-of-day mechanics rather than structural opposition.
*   **Lunch Hour Lull**: Trends often pause between 12:00 and 13:00 NY time.
*   **Session Close Fade**: Trends die as the session ends (e.g., London Close at 11:00 NY).
*   **Behavior**: Price creates a "Shelf" of support/resistance that looks like a reversal pattern but is just a holding pattern.

## Regime Disable Conditions
**output = DISABLE_REVERSAL_LOGIC** when:
1.  **Post-News Apathy**: 30 minutes post-news, volume is at session lows. (Do not fade the move).
2.  **Session Close Fade**: Trend stalls within 30 minutes of London Close. (Take profit, do not reverse).
3.  **Low-Vol Drift**: Price advances < 10 pips in 1 hour with no opposing candles > 5 pips. (Zombie trend).
