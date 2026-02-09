# Strategy Invalidation: Expansion After Compression

**Topic:** E2.4 — Volatility Expansion after Compression
**Role:** Strategy_Gatekeeper
**Target:** Breakout, Reversal, and Momentum strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE** (Fakeout Protection)
When volatility violently expands out of a compression zone, all **Directional Commitments** are **DISABLED** for the initial impulse (The "First Move").

### Scope
-   **No Chasing:** Buying the first candle out of the gate is forbidden (Fakeout probability > 60%).
-   **No Fading:** Selling the breakout is forbidden (Steamroller risk).
-   **Reality:** The "First Move" is often a stop run (Liquidity Hunt) to fuel the *real* move.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on immediate action:

### A. The "Pop and Drop" (Wick Rejection)
-   **Condition:** Breakout candle pierces the range boundary but leaves a wick > 50% of the body.
-   **Logic:** Supply/Demand was present immediately outside the range. The breakout failed to displace the aggressors.

### B. Volume Mismatch
-   **Condition:** Price breaks out, but Volume is flat or decreasing (Divergence).
-   **Logic:** No professional participation. This is a "Retail Breakout" susceptible to algorithmic fading.

### C. Session Misalignment
-   **Condition:** Major compression breaks during a "Dead Zone" (e.g., 5 PM EST).
-   **Logic:** Low liquidity allows price to drift easily. Without volume backing, the move is hollow.

---

## 3. Enablement Criteria (Confirmation)

Strategies are **RE-ENABLED** only when the "Real Move" is identified:

### A. The "Acceptance" Phase (Support Flip)
-   **Condition:** Price pulls back to the breakout origin and *holds* (Candle Close protection).
-   **Logic:** Resistance has flipped to Support. The new value area is accepted.

### B. The "Follow-Through" (Momentum Lock)
-   **Condition:** A SECOND expansion candle prints in the same direction, clearing the high of the first.
-   **Logic:** Proof of sustained aggression. The "Fakeout" risk is mitigated.

---

## 4. Re-enablement Prerequisites (The True Trend)

To trade the sustained move:
1.  **Wait for the shakeout:** If the first move reverses (Fakeout), wait for the **Breakout of the Opposite Side** (The "Real" Move).
2.  **Volatility Align:** ATR must remain elevated (Expansion Mode). If ATR collapses, return to Compression rules.

---

## 5. Failure Patterns (The Breakout Trap)

### The "Sucker" Buy
-   **Context:** Zero-volatility coil explodes Up.
-   **Mistake:** Market buy order.
-   **Outcome:** Price fills the order, then immediately reverses to take out the lows of the coil. (The "Bart Simpson" pattern).

### The "Hesitation" Fade
-   **Context:** Breakout holds.
-   **Mistake:** Shorting the retest because "it moved too far".
-   **Outcome:** The retest holds, and displacement accelerates. Trader is trapped in a trend day.

### The "News" Spike
-   **Context:** Data release during compression.
-   **Mistake:** Trading the first tick.
-   **Outcome:** Spread widening + Whipsaw. Both stops (Long and Short) are taken before the market picks a direction.
