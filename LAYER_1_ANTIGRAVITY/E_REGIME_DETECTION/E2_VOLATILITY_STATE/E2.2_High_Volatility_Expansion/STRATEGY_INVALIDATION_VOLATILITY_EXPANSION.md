# Strategy Invalidation: High-Volatility Expansion

**Topic:** E2.2 — High-Volatility Expansion
**Role:** Strategy_Gatekeeper
**Target:** Mean-Reversion, Range Fades, and Structural Precision strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE (Structural Logic)**
When a state of **High-Volatility Expansion** (Uncontrolled) is detected, all **Structural Precision** and **Counter-Trend Fade** strategies are **DISABLED**.

### Scope
-   **No Fading:** Selling a "Resistance" level in the face of expansion is forbidden.
-   **No Precision:** Expecting price to respect a specific pip/tick level is forbidden (Slippage/Blow-through risk).
-   **No Stabilization:** Assuming the market will "calm down" immediately is forbidden.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on stability assumptions:

### A. The "Parabolic" Lift
-   **Condition:** 3+ Consecutive candles (time-agnostic) closing near their highs/lows with increasing range ($Range_3 > Range_2 > Range_1$).
-   **Logic:** Feedback loop activation. Price is chasing price. Previous value zones are irrelevant.

### B. Structural Obliteration
-   **Condition:** Price slices through a major H4/Daily pivot without a single reaction tick.
-   **Logic:** The order book is thin/empty. Technical levels exist only in hindsight. Real-time liquidity is being pulled.

### C. Shock Volatility (News/Event)
-   **Condition:** Price moves > 2x Daily ATR in < 1 hour.
-   **Logic:** Fundamental repricing event. Technical analysis is temporarily suspended until equilibrium is found.

---

## 3. Enablement Criteria (Ride or Die)

The only valid action is **MOMENTUM CONTINUATION** (with wide variances).

### A. Momentum Alignment
-   **Strategy:** Breakout / Trend Following.
-   **Constraint:** Stops must be widened to account for higher vol (Reduced Size).

### B. The "V" Reversal (Only on Climax)
-   **Condition:** Can only Enable Reversal logic if a **Blow-off Top/Bottom** is confirmed (Volume Climax + Displacement Reversal).
-   **Strict Rule:** Never short the *front* of the parabola. Short the *back* (after the break).

---

## 4. Re-enablement Prerequisites (Stabilization)

Structural/Precision strategies are **RE-ENABLED** only when the Expansion cools:
1.  **Volatility Contraction:** ATR begins to curve down.
2.  **Two-Way Flow:** Price prints overlapping candles (Auctions occurring on both sides).
3.  **Level Respect:** Price reacts visibly to a standard technical level (Proof that limit orders have returned to the book).

---

## 5. Failure Patterns (The Steamroller)

### The "Overextended" Fade
-   **Context:** Price is up 3 standard deviations.
-   **Mistake:** "It can't go higher."
-   **Outcome:** It goes 3 more deviations. Expansion creates its own gravity.

### The "Precision" Limit
-   **Context:** Expansion phase.
-   **Mistake:** Placing a limit order at a specific support level.
-   **Outcome:** Price blows through by 20 pips, stops you out, then reverses. Volatility requires Zones, not Lines.

### The "News" Scalp
-   **Context:** CPI Release.
-   **Mistake:** Trying to scalp 5 pips in a 50-pip spread environment.
-   **Outcome:** Execution delay + Slippage = instant loss regardless of direction.
