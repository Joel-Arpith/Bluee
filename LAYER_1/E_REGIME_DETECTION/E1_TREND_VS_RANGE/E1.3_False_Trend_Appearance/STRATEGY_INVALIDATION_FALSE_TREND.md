# Strategy Invalidation: False Trend Appearance

**Topic:** E1.3 — False Trend Appearance
**Role:** Strategy_Gatekeeper
**Target:** Breakout, Trend-Following, and Momentum strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE**
When price action exhibits signs of a "False Trend" (Grinding, Overlap, or Fakeouts), all **Trend-Following** and **Breakout** strategies are **DISABLED**.

### Scope
-   **Breakout Trades:** Buying breaches of resistance / selling support.
-   **Trend Continuation:** Buying pullbacks in a grind.
-   **Momentum:** Entering on "strong" candle closes that lack displacement.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on trend logic:

### A. Regime Classification: `TREND_WEAK_GRINDING`
-   **Condition:** Price is technically making HH/HL or LL/LH, but with deep overlap (> 50%) between legs.
-   **Appearance:** Trends looks "heavy" or "labored".
-   **Logic:** A grinding trend is often a complex correction (flag) on a higher timeframe. It lacks the imbalance required for sustained continuation.

### B. The "Trap" Signature (Fakeout)
-   **Condition:** A strong impulsive candle breaks a key level but is immediately followed by an opposing candle of equal or greater size (Railroad Tracks / Engulfing).
-   **Logic:** This is a Stop Run (Liquidity Sweep). The "breakout" was false; momentum is invalid.

### C. Volatility Mismatch (Exhaustion)
-   **Condition:** Trend continues but Volatility (ATR) is expanding rapidly into a climatic peak (Parabolic move).
-   **Logic:** Volatility spikes at the *end* of a trend often signal exhaustion, not initiation. Entering here is chasing the top.

---

## 3. Enablement Criteria (Reversal / Fade Logic)

Since Trend strategies are disabled, the focus shifts to **Fade/Reversal** or **Stand Aside**. To Enable a Fade:

### Required Confidence: VERY HIGH
1.  **Clear Rejection:** Price must close back *inside* the previous range or breakdown level.
2.  **Breadth:** A "False Trend" is confirmed when specific correlated assets (e.g., DXY vs EURUSD) diverge (SMT Divergence).
3.  **Structure Shift:** Lower Low printed *after* the fake "Higher High".

---

## 4. Re-enablement Prerequisites (True Trend)

Trend strategies can be **RE-ENABLED** only if the False Trend resolves into a clear Impulse:
1.  **Separation:** Price must break the "Grind Channel" with a strong displacement candle.
2.  **Clean Pullback:** A subsequent pullback must result in a Higher Low *without* overlapping the previous consolidation zone.
3.  **Sustained Velocity:** The "laborious" movement must be replaced by fluid, rapid expansion.

---

## 5. Common Failure Patterns

### The "Grind" Bleed
-   **Context:** `TREND_WEAK_GRINDING`
-   **Mistake:** Buying the "dip" in a grinding uptrend.
-   **Outcome:** Price drifts lower slowly, triggering stops before eventually moving up (or rolling over completely). Overlap kills precision.

### The "SFP" Victim (Swing Failure Pattern)
-   **Context:** False Breakout.
-   **Mistake:** Buying the breakout candle closing high.
-   **Outcome:** Next candle reverses 100% of the move. Trader is trapped at the absolute high.

### The "Correction" Confusion
-   **Context:** Complex Correction (ABC).
-   **Mistake:** Mistaking the C-leg of a correction for a new Trend Impulse.
-   **Outcome:** "Trend" ends abruptly as the higher timeframe correction completes.
