# Strategy Invalidation: Volatility Regime Drift

**Topic:** E2.9 — Volatility Regime Drift
**Role:** Strategy_Gatekeeper
**Target:** Algorithmic, Fixed-Parameter, and Mechanical strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE** (Calibration Failure)
When **Volatility Regime Drift** (Slow, persistent change in baseline volatility) is detected, all **Fixed-Parameter** strategies (calibrated to the previous regime) are **DISABLED**.

### Scope
-   **No "Legacy" Parameters:** Using last month's ATR for this week's stops is forbidden.
-   **No "Memory" Bias:** Assuming the market will "snap back" to previous volatility norms is forbidden.
-   **Reality:** The market is evolving. The "Goalposts" (Stop width, Target distance, Cycle length) are moving silently.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on legacy calibration:

### A. The "Creep" (Baseline Shift)
-   **Condition:** The 20-day Average of the Daily Range shifts by > 20% over a 5-day period (Up or Down).
-   **Logic:** The playing field has resized. A 20-pip stop in a 50-pip daily range is safe; in a 100-pip range, it is noise.

### B. Efficiency Loss (Win Rate Decay)
-   **Condition:** Strategy Win Rate drops > 15% below historical average without a change in market Direction.
-   **Logic:** The direction is right, but the *fit* is wrong. The strategy is being stopped out by noise (Drift Up) or starving for targets (Drift Down).

### C. Time-Based Distortion
-   **Condition:** Average Trade Duration increases/decreases significantly (> 50%) without strategy adjustment.
-   **Logic:** Volatility dictates speed. If vol drifts lower, trades take longer. If vol drifts higher, trades end faster. Rigid time-based exits will fail.

---

## 3. Enablement Criteria (Re-Calibration)

Strategies are **RE-ENABLED** only after **PARAMETER ADJUSTMENT**:

### A. Dynamic Resizing
-   **Action:** Update all "Pip-based" values to "ATR-based" values.
    *   *Example:* Change "20 Pip Stop" to "0.5 ATR Stop".
-   **Logic:** Makes the strategy resistant to drift.

### B. The "Fresh" Sample
-   **Action:** Recalculate baseline expectancy using only the last 5 days of data.
-   **Logic:** Ignore the "Legacy" data. The last 5 days represent the current reality.

---

## 4. Re-enablement Prerequisites (Drift Stabilization)

If parameters cannot be adjusted (Fixed System), trade ONLY when Drift halts:
1.  **Plateau:** The Moving Average of Volatility flattens (Slope = 0).
2.  **Consistency:** 3 consecutive days with similar Daily Ranges (+/- 10%).

---

## 5. Failure Patterns (The Boiling Frog)

### The "Starvation" Death (Drift Down)
-   **Context:** Volatility slowly decreases (100 pips -> 60 pips).
-   **Mistake:** Keeping a 50-pip Target.
-   **Outcome:** Price hits +40 pips, reverses, and stops out. The target is now statistically impossible to hit in one swing.

### The "Noise" Death (Drift Up)
-   **Context:** Volatility slowly increases (50 pips -> 80 pips).
-   **Mistake:** Keeping a 15-pip Stop.
-   **Outcome:** Stopped out by random wicks before the move starts. The stop is now inside the noise floor.

### The "Yesterday" Fallacy
-   **Context:** Sharp regime shift (e.g., Summer Doldrums -> Autumn Volatility).
-   **Mistake:** "I'll wait for it to go back to normal."
-   **Outcome:** Missed opportunity. The new volatility *is* normal. Adapt or perish.
