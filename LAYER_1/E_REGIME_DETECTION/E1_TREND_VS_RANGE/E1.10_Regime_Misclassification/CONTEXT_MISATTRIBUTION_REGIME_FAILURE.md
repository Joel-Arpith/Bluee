# News-Context: Regime Misclassification (Attribution Errors)

## Distortion Principles
Regime Misclassification occurs when a trader correctly identifies *what* price is doing (e.g., "It's going up") but fails to identify *why* (Context), leading to the wrong projection of future behavior.

- **Impulse Fixation**: Treating a news spike as a trend initiation.
- **Session Bias**: Assuming the behavior of the first 2 hours of a session defines the entire day.
- **Context Blindness**: Analyzing pure technical structure while ignoring impending news events (Compression misread as accumulation).

## Impulse vs. Trend
*   **The Error**: Mistaking a 30-pip news candle for "momentum."
*   **The Reality**: News candles are often "exhaustion" or "inventory adjustment" moves. They have High Velocity but Low Persistence.
*   **Correction**: A trend requires *structure* (HL/HH), not just a big green candle.

## Transition Errors
Miss-timing the shift between regimes due to news.
*   **Post-News Drift**: Assuming the trend is over because volatility died (it's just resting).
*   **Pre-News Compression**: Assuming a breakout is imminent because range is tight (it's just waiting).

## Context Blindness
*   **The "Technical" Trap**: "The chart looks bullish."
*   **The Context**: "NFP is in 20 minutes."
*   **Result**: The technical bullishness is irrelevant. The regime is "Event Risk," not "Uptrend."

## Regime Disable Conditions
**output = DISABLE_REGIME_CLASSIFICATION** when:
1.  **Impulse Dominance**: A single 5-minute candle represents > 50% of the last 4 hours' range. (Wait for structure).
2.  **Event Proximity**: Current time is < 30 minutes before a High Impact Release. (Technicals are null).
3.  **Session Transition**: Current time is 11:00-12:00 NY (London Close). Trends often reverse or stall here regardless of structure.
