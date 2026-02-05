# Sweep During Wrong Session: Regime Analysis

## Definition
A **Wrong Session Sweep** occurs when a liquidity raid happens during a session or time-of-day that lacks the institutional participation to sustain a reversal or a dedicated expansion. These sweeps are often "noise" or "price exploration" rather than high-probability setups.

## Session-Based Observations

### Asia Session (00:00 - 08:00 GMT)
*   **Behavior**: High Failure Rate.
*   **Observation**: Sweeps of previous day extremes during Asia often fail to reverse the market. 
*   **Significance**: Without the London volume, these sweeps are easily re-taken or filled. Reversal traders entering on Asia sweeps frequently get stopped out when London opens and drives price back through the level.
*   **Verdict**: "Works for ranges, fails for daily reversals."

### Late New York Session (17:00 - 21:00 GMT)
*   **Behavior**: The "Algo Drift" Sweep.
*   **Observation**: Sweeps occurring after 16:30 GMT (post-London close) are notoriously unreliable.
*   **Reasoning**: These moves are often driven by settlement algos or low-liquidity drifts. There is no large-scale capital sponsorship to hold the move.
*   **Outcome**: Price often sweeps a level and just stays there, or reverses instantly only to re-sweep at the next Asian open.

### Pre-News Timing (T-Minus 30-60 mins)
*   **Behavior**: The "Wick Trap."
*   **Observation**: A sweep occurring 15-30 minutes before a high-impact news release (CPI, FOMC) is almost 100% a fakeout.
*   **Mechanism**: The market is clearing the deck of orders before the news volatility. Any "reversal signal" here will be totally invalidated by the news candle.
*   **Rule**: Sweeps occurring in "Dead Zones" (quiet periods before catalysts) are non-tradable.

## Regime-Conditioned Behaviors

### Active Session vs. Dead Session
*   **Active (London Open / NY Open)**: Sweeps are high-conviction because they happen during volume peak.
*   **Dead (Late Asia / Late NY)**: Sweeps lack follow-through. They are "Liquidity Vacuums" rather than "Liquidity Hunts."

### Volatility Regime Context

| Feature | Active Session Sweep (Valid) | Wrong Session Sweep (Invalid) |
| :--- | :--- | :--- |
| **Participation** | Institutional Desks Active | Retail / Algos Only |
| **Volume Profile** | Spiking | Flat or Decelerating |
| **Slippage** | Moderate / Expected | High (Thin order book) |
| **Follow-through** | Clear displacement | Messy chop / No direction |

## Logic Gates ("Works in X, Fails in Y")

| Condition | Works (Valid Setup) | Fails (Wrong Session) |
| :--- | :--- | :--- |
| **Time of Day** | 07:00 - 10:00 GMT | 18:00 - 21:00 GMT |
| **Vol Environment**| High / Rising | Low / Stagnant |
| **Catalyst** | Session Open / Data Release | Pre-News Compression |
| **Price Action** | Impulse Reversal | Drift / Lack of Reaction |
