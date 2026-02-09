# Global Invalidation: Volatility Mismatch Failures

**Topic:** E2.10 — Strategy Failure under Volatility Mismatch
**Role:** Strategy_Gatekeeper / System_Guardian
**Target:** GLOBAL SYSTEM SHUTDOWN (Mismatch Error).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (SYSTEM LOCK)**
When a fundamental **Volatility-Strategy Mismatch** is detected, the entire decision engine is **LOCKED**.

### Philosophy
-   **Wrong Tool for the Job:** You cannot use a Hammer (Trend Strategy) to turn a Screw (Chop Regime).
-   **No Fitting:** Trying to "tweak" a trend strategy to survive chop is a recipe for curve-fitting and eventual ruin.
-   **Capital Preservation:** It is cheaper to miss a move than to bleed death by a thousand cuts.

---

## 2. Global Invalidation Conditions (Force SYSTEM LOCK)

The following mismatch conditions imply fundamental blindness. Immediate **SYSTEM DISABLE** required:

### A. The "Grind" Trap (High Vol Strategy in Low Vol Regime)
-   **Condition:** Strategy expects Breakout/Extension, but ATR is in the bottom 10th percentile.
-   **Diagnosis:** Trying to sprint in mud.
-   **Action:** **LOCK** all Breakout/Momentum logics. Enable *only* extreme Mean Reversion (if at all).

### B. The "Steamroller" Trap (Low Vol Strategy in High Vol Regime)
-   **Condition:** Strategy expects Mean Reversion (Fading edges), but Price is making 3-sigma moves.
-   **Diagnosis:** Standing in front of a freight train.
-   **Action:** **LOCK** all Fade/Reversal logics using tight stops.

### C. The "Spreads" Death (Profit < Cost)
-   **Condition:** Average Win Size (in pips) < 2x Spread + Commission.
-   **Diagnosis:** Mathematical insolvency. Even with a high win rate, the "House Edge" (Spread) will consume the account.
-   **Action:** **LOCK** all active trading until Volatility expands.

---

## 3. Escalation Thresholds

1.  **Level 1 (Warning):** Single Strategy Mismatch.
    *   *Action:* Disable specific strategy family (e.g., Disable Breakouts).
2.  **Level 2 (Error):** Multiple Strategies failing due to Context.
    *   *Action:* Disable Session.
3.  **Level 3 (Critical):** "Forcing" Trades (Overtrading to compensate).
    *   *Action:* **GLOBAL LOCK**. 24-Hour "Cool-off" period.

---

## 4. Re-enablement Prerequisites (System Reset)

The System can **NEVER** "auto-correct" from a Volatility Mismatch Lock. Re-enablement requires:

1.  **Regime Alignment:** The Market Volatility *must* match the Strategy Profile.
    *   *Trend Strategy* requires *Expansion*.
    *   *Range Strategy* requires *Compression/Stability*.
2.  **Manual Override:** Acknowledgment that the previous "Loss Cluster" was due to Mismatch, not Bad Luck.

---

## 5. Failure Clusters (The "Why")

### The "All-Weather" Myth
-   **Context:** Thinking one system works everywhere.
-   **Mistake:** Running a Grid Bot in a Trend, or a Trend Bot in a Range.
-   **Outcome:** 100% Account Drawdown. Specialization is survival.

### The "Recency" Bias
-   **Context:** Yesterday was a Trend Day (High Vol).
-   **Mistake:** aggressive sizing today (Low Vol / Holiday).
-   **Outcome:** Giving back 50% of yesterday's profits in chop.

### The "Desperation" Trade
-   **Context:** Account is flat for 3 days (Low Vol).
-   **Mistake:** Lowering the timeframe to "find" volatility.
-   **Outcome:** Trading noise. The lower timeframe does not create volatility; it only magnifies spread costs.
