# Strategy Invalidation: Failed Breakout Regime

**Topic:** E1.7 — Failed Breakout Regime
**Role:** Strategy_Gatekeeper
**Target:** Breakout, Trend-Confirmation, and Momentum strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE**
When a breakout attempt fails (Trap/Fakeout), all **Directional Breakout** and **Momentum Continuation** strategies are **DISABLED INSTANTLY**.

### Scope
-   **Retest Entries:** Buying the "support flip" after a failed break is forbidden.
-   **Momentum Chasing:** Entering on the next "strong candle" is forbidden.
-   **Bias Persistence:** Maintaining a directional bias after a clear rejection is forbidden.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on breakout logic:

### A. The "V" Rejection (SFP)
-   **Condition:** Price breaks a level but immediately reverses (within 1-2 candles) to close deep within the prior range.
-   **Logic:** This is a Swing Failure Pattern (SFP). It indicates the level was used for liquidity (Stop Run), not for initiation. Market intent is **Rotational**, not Directional.

### B. Volatility Divergence
-   **Condition:** Breakout candle occurs on declining volume or contracting volatility (Small body breakout).
-   **Logic:** True breakouts require aggression. A "quiet" break is a trap.

### C. News Whip
-   **Condition:** Breakout occurs strictly due to a news spasm and is fully retraced within the same session.
-   **Logic:** Event-driven liquidity gaps do not represent structure. If the price isn't accepted at the new level immediately, the level is rejected.

---

## 3. Enablement Criteria (Range/Reversal Only)

Since Directional Breakouts are disabled, the only ENABLED logic is:

### A. Fade the Failure (Reversal)
-   **Condition:** Price closes back inside the range with displacement.
-   **Target:** The *opposite* side of the range (Liquidate the early breakout traders).

### B. Wait for Reset (Neutral)
-   If the fade is not taken, **STAND ASIDE** until the range resolves.

---

## 4. Re-enablement Prerequisites (True Breakout)

Breakout strategies can be **RE-ENABLED** only if the market proves the failure was a fluke (Rare):
1.  **Full Absorption:** Price must grind back to the failed level and *hold* there (Build Cause).
2.  **No V-Shape:** The re-attempt must be slow and structural, not a second spike.
3.  **Expansion Confirmation:** A NEW breakout candle must print with > 1.5x the volume of the failed attempt.

**Rule of Thumb:** If a level fails once, it is "Liquidity". If it fails twice, it is a "Wall". Stop trying to break it.

---

## 5. Common Failure Patterns

### The "Retest" Mirage
-   **Context:** Failed Breakout.
-   **Mistake:** Price breaks back *into* the range, then ticks up to the level. Trader shorts the "retest".
-   **Outcome:** Price simply re-enters the range and chops. The "level" is no longer valid support/resistance because it was just abused.

### The "Bias" Lock
-   **Context:** Bullish SFP on Highs.
-   **Mistake:** "I'm still bullish because we made a higher high".
-   **Outcome:** Ignoring that the "Higher High" was a stop run. Trader buys the pullback into the range, becoming the liquidity for the rotation lower.

### The "Hope" Stop
-   **Context:** Caught in a fakeout.
-   **Mistake:** Widening the stop loss because "it's just a test".
-   **Outcome:** The "test" is actually a reversal. Loss proves catastrophic.
