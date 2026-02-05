# Global Invalidation: Transition-Induced Failure Clusters

**Topic:** E4.9 — Transition-Induced Failure Clusters
**Role:** Strategy_Gatekeeper / Circuit_Breaker
**Target:** GLOBAL SYSTEM DISABLE (System Melt-Down).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (Circuit Breaker Trip)**
When a **Cluster of Failures** (3+ consecutive losses or invalid signals) occurs during a detected Regime Transition, the **ENTIRE SYSTEM** is **DISABLED** for a mandatory cool-down period.

### Philosophy
-   **The "Tilt" Prevention:** Transitions are confusing. Confusion leads to loss. Loss leads to frustration (Tilt). Frustration leads to forced trades.
-   **The "Broken Compass" Theory:** If you are wrong 3 times in a row on the same asset, your "Regime Compass" is broken. You are reading the map upside down.
-   **Capital Preservation:** It is mathematically impossible to recover from a "Death Spiral" without stopping the spiral first.

---

## 2. Invalidation Conditions (Force DISABLE)

The following signatures confirm the System is out of sync. Immediate **CIRCUIT BREAKER** required:

### A. The "Three-Strike" Rule
-   **Condition:** 3 Consecutive Stop-Loss hits (or invalidations) on the same asset within a 2-hour window.
-   **Diagnosis:** Regime Blindness. You are fighting the flow.
-   **Action:** **LOCK** Asset for 24 Hours.

### B. The "Paper Cut" Bleed
-   **Condition:** Account Equity drops by > 2% in small increments (e.g., 10 breakeven/small loss trades) during a transition.
-   **Diagnosis:** Overtrading/Churning. You are trading noise.
-   **Action:** **LOCK** Trading Session. Return tomorrow.

### C. The "Reversal" Chain
-   **Condition:** Buying Support (Stopped Out) -> Selling Breakout (Stopped Out) -> Buying Reclaim (Stopped Out).
-   **Diagnosis:** Whipsaw Victim. The market is hunting liquidity on both sides (Broadening Formation).
-   **Action:** **LOCK**. The market is currently "Un-tradeable".

---

## 3. Enablement Criteria (The Reset)

Strategies are **RE-ENABLED** only after a Hard Reset:

### A. Time Buffer (Cool-Down)
-   **Condition:** Minimum 4 Hours (Intraday) or 24 Hours (Swing) of inactivity.
-   **Action:** Allow the trader's brain (and the market structure) to reset.

### B. New Thesis (Fresh Analysis)
-   **Condition:** A new "Implementation Plan" or Trade Idea must be generated from scratch, ignoring previous bias.
-   **Action:** Re-evaluate Regime (Trend vs Range).

---

## 4. Failure Clusters (The "Revenge" Trap)

### The "Martingale" Recovery
-   **Context:** Down 2R.
-   **Mistake:** Doubling size on the 3rd trade to "Get it back".
-   **Outcome:** 3rd trade fails (Transition Choppiness). Down 4R. Psychological damage is now permanent.

### The "Thesis" Rigidness
-   **Context:** "The Weekly is Bullish!"
-   **Mistake:** Buying every dip even as 4HR structure breaks down.
-   **Outcome:** The Weekly thesis might be right, but the Monthly correction wipes out the account first.

### The "Hurry"
-   **Context:** Lost money in the morning.
-   **Mistake:** "I need to fix this before the close."
-   **Outcome:** Desperation lowers standards. You take D-grade setups. You lose more.
