# Structural Instability Post-News (Immediate Post-News Distortion)

**Regime Label:** `POST_NEWS_INSTABILITY_SHOCK`

## Objective
To identify the chaotic market state immediately following a news release (T+0 to T+30 minutes). In this regime, standard structural rules (BOS, Retests, Order Blocks) are temporarily suspended as the market physically seeks new liquidity to match the new fundamental reality.

## Structural Instability Patterns

### 1. The "Whiff" (Liquidity Gap)
- **Instability:** Price jumps over a key structural level without trading at it.
- **Why:** The order book is pulled during the release. There is literally no counter-party at the "Support" level, so value teleports to where liquidity exists.
- **Result:** Stops are filled at terrible prices (Slippage), and Limit entries are skipped entirely.

### 2. The "Algo Fight" (Rapid Alternation)
- **Instability:** Massive green candle followed instantly by massive red candle (or vice versa).
- **Why:** Different algorithms are interpreting the data differently (or hunting each other's liquidity). One Algo buys the headline, another sells the details/revises.
- **Result:** "Whipsaw" chaos that destroys both Long and Short breakout attempts within seconds.

### 3. The "Ghost" Structure (Overlapping Impulse)
- **Instability:** Price makes a huge move (Impulse) but then immediately overlaps 80-90% of it, effectively staying in the same range but with wider boundaries.
- **Why:** Volatility expanded, but "Value" did not shift meaningfully. The market is just shouting louder, not saying anything new.
- **Result:** Structural traders see an "Impulse" and buy the pullback, only to be dragged back into the original range.

## Structural Assumptions Invalidated Immediately Post-Release

1.  **"Breakout Confirmation":** A candle closing outside a range during news is *not* confirmation. It is often just a liquidity grab mechanism.
2.  **"Respect for Order Blocks":** Post-news shockwaves often slice through Order Blocks like butter. Responsiveness is zero until the shock fades.
3.  **"Symmetric Pullbacks":** Expecting a standard 50% retracement is fooling. Post-news moves are either "Go and never look back" or "Full fade".

## Time Windows of Maximum Misclassification Risk

- **T+0 to T+5 Mins:** "Casino Zone". Pure gambling. No structure exists.
- **T+5 to T+15 Mins:** "Settling Phase". Stops have been run, but direction is still fighting. False signals are highest here.
- **T+15 to T+30 Mins:** "Emergence". Real structure begins to form, but legacy volatility can still produce fake breaks.

## Failure Clusters from Post-News Instability

- **Cluster:** The "News Scalper".
    - *Error:* Trying to scalp M1 structure during the release.
    - *Outcome:* Death by Slippage and Spread widening.
- **Cluster:** The "Fader".
    - *Error:* Fading the first spike because "it moved too far".
    - *Outcome:* Getting run over by a multi-leg repricing event that extends 3x further than technical ATR limits.
