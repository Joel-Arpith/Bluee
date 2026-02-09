# Global Invalidation: Regime Misclassification

**Topic:** E1.10 — Regime Misclassification
**Role:** Strategy_Gatekeeper / System_Guardian
**Target:** GLOBAL SYSTEM SHUTDOWN (All Strategies).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (SYSTEM LOCK)**
When **Regime Misclassification** is detected, the entire decision engine is **LOCKED**. No new trades, no re-entries, no "recovery" logic.

### Philosophy
-   **System Failure:** If we don't know *where* we are, we cannot know *what* to do.
-   **Preservation:** Capital preservation is the only objective when inputs are corrupt.
-   **Escalation:** Misclassification is not a "trading signal"; it is a system integrity error.

---

## 2. Global Invalidation Conditions (Force SYSTEM LOCK)

The following conditions imply fundamental loss of awareness. Immediate **SYSTEM DISABLE** required:

### A. The "Oscillating Label" (State Flickering)
-   **Condition:** Regime label flips > 3 times within 1 hour (e.g., `TREND` -> `RANGE` -> `TREND` -> `CHOP`).
-   **Diagnosis:** The algorithm is overfitting noise.
-   **Action:** **LOCK** for remainder of session.

### B. The "Inversion" Event (Reality Check Failure)
-   **Condition:** Strategy expects `TREND` (Long), but price makes a Lower Low of > 3x ATR (Violent Rejection).
-   **Diagnosis:** We are on the wrong side of the market's primary driver.
-   **Action:** **LOCK** immediately. Do NOT reverse. We are blind to the real flow.

### C. Contextual Decoupling (Correlated Asset Mismatch)
-   **Condition:** Primary asset signals `TREND_STRONG_IMPULSIVE`, but Correlated benchmarks (DXY, BTC, SPX) are in `RANGE_UNDEFINED_CHOP` or opposing Trend.
-   **Diagnosis:** Anomaly / Squeezes / Manipulation. High probability of Snap-back.
-   **Action:** **LOCK** until correlation is restored (> 0.8).

---

## 3. Escalation Thresholds

1.  **Level 1 (Warning):** Misread Direction.
    *   *Action:* Disable current setup.
2.  **Level 2 (Error):** Misread Regime (Trend vs Range).
    *   *Action:* Disable session.
3.  **Level 3 (Critical):** Consecutive Losses on "High Confidence" Setups.
    *   *Action:* **GLOBAL LOCK**. Halt trading for 24 hours. Codebase/Logic audit required.

---

## 4. Re-enablement Prerequisites (System Reset)

The System can **NEVER** "auto-correct" from a Misclassification Lock. Re-enablement requires a **HARD RESET**:

1.  **Time Gap:** Minimum 4-hour cooling period (New Session).
2.  **Fresh Structure:** Price must form a *new* structure (Base) distinct from the error zone.
3.  **Manual Override (Concept):** Acknowledgment that the previous read was wrong (`FALSE_POSITIVE` tag applied).

---

## 5. Failure Clusters (Common Traps)

### The "Algorithm" Ego
-   **Context:** System believes it is in a Bull Trend.
-   **Reality:** Market crashes.
-   **Mistake:** Buying the dip on the way down because "The Algo says Bullish".
-   **Outcome:** Ruin. When Price contradicts Label, Price is God.

### The "Adjustment" Spiral
-   **Context:** Label flickering.
-   **Mistake:** Changing parameters (Timeframe, Sensitivity) to "fit" the current noise.
-   **Outcome:** Curve fitting in real-time. Guarantees losses in the next regime change.

### The "News" Blindness
-   **Context:** Technical Regime implies Range.
-   **Reality:** Geopolitical war break out. Trend explodes.
-   **Mistake:** Selling resistance because "Technicals" said so.
-   **Outcome:** Fundamental shock overrides all technical regimes.
