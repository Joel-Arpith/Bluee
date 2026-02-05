# News-Session: Macro-Trend with LTF Rotational Noise

## Distortion Principles
A "Macro-Trend" is a dominant flow of capital on H4/Daily timeframes. This flow is often obscured on Lower Timeframes (M1-M15) by session-specific rotation or reactions to minor news events. Misinterpreting this noise as a structural reversal is a primary cause of premature exit or counter-trend losses.

- **Session Churn**: The natural ebb and flow of liquidity during session overlaps or lunch hours that looks like a reversal but is just inventory management.
- **Minor News Reactions**: Algos reacting to Tier-2/3 data (e.g., Jobless Claims) with a liquidity spike that hits stops but doesn't change value.

## Session Churn Characteristics
*   **Asia Drift**: The Asian session often drifts counter to the NY trend to gather liquidity. This is not a reversal; it is a reload.
*   **Lunch Hour Chop**: Between 12:00 and 13:30 NY, price often enters a tight range or drifts aimlessly. Trading trend continuation here creates "death by 1000 cuts."

## Minor News Reactions
"Knee-jerk" moves that are quickly faded.
*   **Event Type**: Low impact data (Orange/Yellow folders).
*   **Signature**: A single large M1 candle that violates a local swing point but is immediately engulfed by the next 2-3 candles.
*   **Rule**: If the macro structure (H1) is intact, ignore the M1 spike.

## Macro Continuity vs. LTF Chaos
How to tell if the trend is still alive despite the noise.
*   **The Anchor**: The H1 swing low (in an uptrend) must hold.
*   **The Restoration**: After a noise event, price should return to the pre-event mean within 30 minutes. If it lingers below the spike, the trend may be in trouble.

## Regime Disable Conditions
**output = DISABLE_LTF_REVERSAL_SIGNALS** when:
1.  **Lunch Hour**: Time is 12:00-13:00 NY. (Ignore all BOS signals).
2.  **Minor Data Spike**: A <20 pip spike occurs on a Tier-3 news release. (Wait for 15 min candle close).
3.  **Asia Counter-Drift**: Price moves slowly against the Daily trend during Asia hours. (Do not short the drift, look for the London reversal).
