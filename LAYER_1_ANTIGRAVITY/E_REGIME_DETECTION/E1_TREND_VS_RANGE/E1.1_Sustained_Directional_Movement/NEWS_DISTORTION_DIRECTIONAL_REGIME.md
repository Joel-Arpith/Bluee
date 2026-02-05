# News Distortion in Directional Regimes

## Distortion Principles
Directional movement during news windows is often non-structural. It is driven by liquidity gaps and repricing rather than order flow absorption.
- **Disconnect from Structure**: Price moves without respect for previous swing points or established trendlines.
- **Velocity Anomaly**: Speed of movement exceeds the average volatility of the current session by >200%.

## News-Induced Bursts
Bursts are rapid, high-range expansions triggered immediately at the release time.
*   **Characteristics**:
    *   Vertical or near-vertical expansion.
    *   Lack of pullbacks or consolidations on LTF (M1-M5).
    *   Often leaves large Fair Value Gaps (FVG) or imbalances.
*   **Reliability**: **LOW**.
    *   Do not treat as a "Strong Trend".
    *   Do not assume continuation.
    *   High probability of full or partial retrace (V-Reversal).

## Post-News Decay
The period immediately following the initial burst.
*   **Characteristics**:
    *   Momentum dries up abruptly.
    *   Price enters a tight range or "chop" zone.
    *   Previous structural points formed during the burst are easily violated.
*   **Behavior**: Deep retracement to the origin of the move is common if the burst was purely speculative.

## Distortion Duration
The window where standard regime analysis is unreliable.
*   **Pre-News**: 15-60 minutes before major events (High Impact). Structure is "Paused".
*   **Active Event**: The release minute + 5-15 minutes. Structure is "Broken/Irrelevant".
*   **Post-News**: Until a new M15 swing high/low forms and holds. Structure is "Reformulating".

## Structural Failure
News events often absorb structural levels without confirming a reversal.
- **Absorption vs. Break**: A level violated on a news spike is likely an absorption of liquidity, not a structural break (BOS/CHoCH).
- **False Trend Regimes**: A news candle breaking a range boundary often mimics a breakout but fails to sustain, trapping breakout traders.

## Regime Disable Conditions
**output = DISABLE_REGIME_DETECTION** when:
1.  **Pre-News Silence**: Volume drops <50% average during the hour preceding a scheduled event.
2.  **Active Event Spiking**: Price range > 3x ATR (Average True Range) in < 1 minute.
3.  **Whiplash**: Price breaks both a recent High and Low within the same 15-minute window surrounding news.
