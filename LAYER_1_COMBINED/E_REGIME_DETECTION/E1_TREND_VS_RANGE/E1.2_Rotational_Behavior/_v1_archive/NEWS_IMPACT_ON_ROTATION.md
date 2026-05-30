# News Distortion on Rotational Behavior

## Distortion Principles
Rotational behavior during news-heavy windows is often a byproduct of uncertainty rather than genuine value acceptance.
- **Artificial Compression**: Range contraction is driven by a lack of participation, not structural balance.
- **Liquidity Withdrawal**: Order books thin out, creating an appearance of stability that is extremely fragile.

## No-News Compression
Periods where price compresses simply because major players are absent ahead of an event.
*   **Characteristics**:
    *   Extremely low volatility (inside ATR lower bounds).
    *   "Perfect" respect for minor technical levels due to lack of aggression.
    *   Volume declines consistently as the event approaches.
*   **Reliability**: **LOW**.
    *   Breakouts from this compression are random and violent.
    *   Do not treat as a "Value Area" or "Accumulation".
    *   Fade logic (selling tops/buying bottoms) works until it suddenly doesn't.

## False Stability
The deceptive calm immediately preceding a High Impact release.
*   **Characteristics**:
    *   Price pins to a round number or specific price pivot.
    *   Oscillation becomes microscopic (25% of average session rotation).
*   **Behavior**: This is not stability; it is the "eye of the storm". Any rotational trade taken here is gambling on the spread.

## Distortion Duration
The window where rotational analysis is deceptive.
*   **Pre-event (Wait-and-See)**: 1-4 hours before FOMC or NFP.
*   **Post-event (Indecision)**: If news is mixed, price may whip violently within a wide range without true rotation logic.

## Structural Fragility
Ranges formed during pre-news compression have no structural integrity.
- **Paper Walls**: Support/Resistance levels formed during the compression phase are easily sliced through by the news impulse.
- **Triggered Breakouts**: The first move out of the range is often a stop-run on early positions, not a genuine directional break.

## Regime Disable Conditions
**output = DISABLE_ROTATION_DETECTION** when:
1.  **Pre-News Compression**: Global volatility is < 50% of the 20-day average leading into a Tier 1 event.
2.  **Event-Triggered Breakout**: An impulsive breakout occurs exactly at the news release time (ignore standard breakout validation).
3.  **Spread Expansion**: Bid-Ask spread exceeds the average range of the last 5 M1 candles (indicating liquidity vanished).
