# Strategy Invalidation: Contraction After Expansion

**Topic:** E2.3 — Volatility Contraction after Expansion
**Role:** Strategy_Gatekeeper
**Target:** Continuation (Flag) and Reversal strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE** (Unresolved Aftermath)
When the market enters a **Post-Expansion Contraction** phase, all **Immediate Continuation** (Flag) and **Reversal** strategies are **DISABLED** until the new value area is confirmed.

### Scope
-   **No "Flag" Assumption:** Automatically treating a pause as a continuation flag is forbidden (50% fail into deep reversals).
-   **No "Fade" Assumption:** Assuming the contraction is distribution/topping is forbidden.
-   **Reality:** The market is "catching its breath" (Profit Taking + confusion). Direction is temporarily null.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on normalization assumptions:

### A. The "Dead Cat" Drift
-   **Condition:** Post-shock, price drifts against the impulse on decreasing volume, retracing < 23.6% of the move.
-   **Logic:** This is not a structural pullback. It is a liquidity vacuum. Liquidity providers have widened spreads; retail is trapped.

### B. Structural "Hangover" (Broken Levels)
-   **Condition:** The expansion candle broke multiple levels, but the contraction is occurring *floating* in no-man's land (nowhere near a retest level).
-   **Logic:** Price has no anchor. Without a structural anchor, risk cannot be defined.

### C. News Aftershock Risk
-   **Condition:** Time < 1 Hour after high-impact news release.
-   **Logic:** Volatility echoes (secondary shocks) are common. Contraction here is the "Eye of the Storm", not peace.

---

## 3. Enablement Criteria (Normalization)

Strategies are **RE-ENABLED** only when the regime transitions from "Shock" to "Structure":

### A. The "Anchor" Test
-   **Condition:** Price forcefully tests a known structural level (e.g., Breakout Origin or Previous Resistance) and **rejects** it.
-   **Logic:** This confirms that the Order Book has rebuilt itself and passive buyers/sellers are active again.

### B. The "Time-Price" Square (Stability)
-   **Condition:** Price establishes a clear High and Low bound that holds for > 5 candles.
-   **Logic:** Value acceptance. The panic is over; negotiation has restarted.

---

## 4. Re-enablement Prerequisites (Directional)

To trade out of the contraction:
1.  **Continuation:** Requires a **New Ignition** candle (breaking the contraction high) + Volume expansion.
2.  **Reversal:** Requires a **Structure Break** (breaking the contraction low) + Acceptance below.

**CRITICAL:** Do NOT anticipate the break. Post-expansion ranges are notorious for "Bart Simpson" patterns (Full round trips).

---

## 5. Failure Patterns (The Aftershock Victim)

### The "Bull Flag" Trap
-   **Context:** Price rallies 50 pips, then pauses for 3 candles.
-   **Mistake:** Buying the "Flag".
-   **Outcome:** Price collapses 100% of the move (V-Reversal). The "Flag" was just lack of bids, not buying pressure.

### The "Return to Mean" Gambit
-   **Context:** Price is extended.
-   **Mistake:** Shorting because "it has to pull back".
-   **Outcome:** Price consolidates sideways for 4 hours (Time Correction), resetting oscillators without dropping price, then rallies again.

### The "Volatility" Illusion
-   **Context:** Looking at ATR.
-   **Mistake:** Thinking ATR is high means opportunity.
-   **Outcome:** ATR is trailing. The *current* reality is dead spread. You are paying high-vol costs for low-vol movement.
