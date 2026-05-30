# Strategy Invalidation: Micro-Trend Inside Macro-Range (Scope Mismatch)

**Topic:** E1.5 — Micro-Trend inside Macro-Range
**Role:** Strategy_Gatekeeper
**Target:** Trend-Continuation and Multi-Timeframe Alignment strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE**
When a valid **Micro-Trend** (LTF) is detected within the boundaries of a verified **Macro-Range** (HTF), higher-timeframe Trend Continuation strategies are **DISABLED**.

### Scope
-   **Projection Mismatch:** Expecting the LTF trend to break the HTF range.
-   **Targeting:** Setting profit targets outside the current Macro boundary.
-   **Alignment:** Treating local alignment as global confirmation.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on trend extension logic:

### A. Proximity to Macro Boundary
-   **Condition:** LTF Trend approaches the HTF Range High (Bullish) or Range Low (Bearish).
-   **Logic:** As price nears the Macro boundary, the probability of rotation (Mean Reversion) exceeds the probability of breakout. The "Trend" is effectively walking into a concrete wall.

### B. Volatility Containment
-   **Condition:** LTF volatility expansion is strictly contained within previous HTF structure pivots.
-   **Logic:** The energy is local. Without a Macro volatility expansion event (e.g., News), the LTF trend lacks the power to shift the HTF regime.

### C. Participation Clash
-   **Condition:** Micro-Trend occurs during low-liquidity sessions (e.g., Asia) inside a Macro structure formed in high-liquidity sessions (e.g., NY).
-   **Logic:** Weak money cannot break Strong money levels.

---

## 3. Enablement Criteria (Scalp Only)

To override the `DISABLE` status, expectations must be strictly limited to the **Internal** range.

### Required Confidence: HIGH (for internal targets only)
1.  **Room to Run:** Distance to Macro Boundary > 3x Risk.
2.  **Definition:** Micro-Trend must have clear, non-overlapping structure (`TREND_STRONG_IMPULSIVE` on LTF).
3.  **Target Cap:** Hard exit MUST be set *before* the Macro Boundary.

**CRITICAL:** Any strategy expecting a Breakout is **DISABLED** until the boundary is physically broken.

---

## 4. Re-enablement Prerequisites (Macro Break)

HTF Trend strategies can be **RE-ENABLED** only when the Scope Mismatch is resolved:
1.  **Macro Breakout:** Price validates a break of the HTF Range boundary.
2.  **Regime Sync:** Both LTF and HTF classify as `TREND` (e.g., HTF Range transitions to HTF Trend).
3.  **Support Validation:** Previous Range Boundary is retested and holds as support (Resistance Flip).

---

## 5. Common Failure Patterns

### The "Fractal" Trap
-   **Context:** LTF Strong Trend.
-   **Mistake:** Assuming LTF momentum implies HTF breakout.
-   **Outcome:** Trader buys the "strongest" part of the micro-move, which happens to be the exact top of the Macro Range.

### The "Runway" Error
-   **Context:** Buying near Resistance.
-   **Mistake:** Entering properly on LTF but ignoring that the HTF ceiling is 5 pips away.
-   **Outcome:** Trade hits slightly positive, hits the wall, and reverses violently. R:R is negative.

### The "Hopeful" Hold
-   **Context:** Micro-Trend hits Macro-Resistance.
-   **Mistake:** Holding full position expecting potential breakout.
-   **Outcome:** Profits evaporate as the Macro rotation takes over.
