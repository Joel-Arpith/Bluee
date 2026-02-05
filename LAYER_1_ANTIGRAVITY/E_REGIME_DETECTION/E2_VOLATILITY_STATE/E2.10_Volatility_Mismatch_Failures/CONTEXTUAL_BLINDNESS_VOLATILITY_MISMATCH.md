# Contextual-Blindness: Volatility Mismatch Failures

## Distortion Principles
Volatility Mismatch Failure occurs when a trader attempts to apply a strategy designed for one volatility state (e.g., Range Trading) to a market that is currently in a conflicting volatility state (e.g., Shock). The failure is not technical; it is "Contextual Blindness." The trader ignores the volatility regime because they are blinded by Narrative, Pattern, or Session habits.

- **The "Perfect Pattern" Trap**: A technical setup looks perfect, but the volatility context (e.g., impending news) makes it suicidal.
- **Narrative Anchoring**: Believing "Price must go up" so strongly that the trader ignores the fact that volatility has collapsed (checking out).

## News Proximity Blindness
Trading a breakout setup 5-15 minutes before a Tier-1 release.
*   **The Mismatch**: Valid Technical Breakout vs. Pre-News Compression.
*   **Outcome**: The breakout fails immediately because the "Expansion" was just a vacuum move, not a structural break.
*   **Rule**: Technicals are effectively disabled < 30 mins before Tier-1 news.

## Shock Aftermath Blindness
Assuming volatility has normalized just because the candles have shrunk.
*   **The Illusion**: "The big move is over, now I can scalp the range."
*   **The Reality**: Spreads are still 3x normal, and Order Book depth is zero. Small trades cause massive whipsaws.
*   **Result**: Death by a thousand cuts (spread costs + slippage).

## Session False Confidence
Assuming standard session rules apply during non-standard contexts.
*   **Holiday Drift**: "It's London Open, I expect expansion." (But it's a Bank Holiday in UK/US).
*   **Policy Waits**: "It's New York overlap." (But the Fed speaks at 2 PM, so the market is dead until then).

## Regime Disable Conditions
**output = DISABLE_STRATEGY_EXECUTION** when:
1.  **Event Proximity**: Time to Tier-1 News is < 15 minutes.
2.  **Liquidity Mismatch**: Volatility is low (small candles) but Spread is > 2x Average (Hidden Risk).
3.  **Context Conflict**: A "Breakout" signal triggers during a known "Low Participation" window (e.g., 17:00 NY).
