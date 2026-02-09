# News-Induced False Trends

## Distortion Principles
Markets often display directional drift during periods of low participation or pre-news anxiety. These moves mimic trends but lack the structural backing of committed capital.
- **Vacuum Drift**: Price moves simply because there is no opposing liquidity.
- **Participation Gap**: A trend that exists only because major players have stepped aside.

## Vacuum Drift (No-News)
Slow, grinding directional movement that occurs when order books are thin.
*   **Characteristics**:
    *   Consistent direction but very low volume/momentum.
    *   Candles are small, often overlapping mixed colors.
    *   Price "floats" towards the path of least resistance.
*   **Reliability**: **ZERO**.
    *   This is not a trend; it is a drift.
    *   Stops placed below recent lows are often hunted immediately when volume returns.

## Pre-News Positioning
A "Fakeout Trend" that occurs 30-60 minutes before a release as speculative positions are taken.
*   **Characteristics**:
    *   Sharp, impulsive move against the prevailing daily structure.
    *   Often targets a visible liquidity pool (High/Low) right before the news.
*   **Behavior**: This move is designed to trap retail traders into the wrong direction before the real move reverses it.

## Distortion Duration
*   **Drift Phase**: Can last for the entire Asian session or the "Dead Zone" (18:00 - 02:00 UTC).
*   **Pre-Release Fakeout**: 15 minutes to 1 hour before the event.

## Structural Invalidation
"Trends" formed under these conditions are structurally invalid.
- **No Commitment**: Breaks of structure (BOS) during drift phases are not confirmation signals.
- **V-Reversal Risk**: 80% of pre-news positioning moves are fully retraced within 5 minutes of the news release.

## Regime Disable Conditions
**output = DISABLE_TREND_DETECTION** when:
1.  **Vacuum Drift**: Price has moved < 10% of Daily ATR over 4 hours, yet shows a directional bias.
2.  **Pre-News Positioning**: A strong directional move begins < 30 mins before a High Impact event (fade candidate).
3.  **Volume Divergence**: Price is making new Highs/Lows while volume is making new lows (Drift signature).
