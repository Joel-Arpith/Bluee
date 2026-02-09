# Global Invalidation: Regime Mismatch

**Topic:** E5.1 — Regime Mismatch (Global Invalidation)
**Role:** Strategy_Gatekeeper / System_Guardian
**Target:** GLOBAL SYSTEM DISABLE (Fundamental Error).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (System Lock)**
When there is a confirmed mismatch between the **Detected Regime** and the **Deployed Strategy Logic**, the **ENTIRE SYSTEM** is locked.

### Philosophy
-   **Round Peg, Square Hole:** Running a Mean Reversion strategy in a Trend Regime is not "bad luck"; it is a configuration error.
-   **Zero Tolerance:** Mismatches bleed capital faster than bad entries. An entry is a tactical error; mismatch is a strategic failure.
-   **Automated Kill Switch:** If the Regime Classification changes (e.g., Range -> Trend), all Range-based bots must be killed *instantly*, regardless of open PnL.

---

## 2. Invalidation Conditions (Force DISABLE)

The following mismatch signatures trigger an immediate **SYSTEM DISABLE**:

### A. The "Fight" Signature (Counter-Regime Trading)
-   **Condition:** Strategy opens a "Limit Sell" (Fade) at a Resistance level while Regime = "Strong Uptrend" (Impulse).
-   **Diagnosis:** Suicide Trade. Selling into momentum.
-   **Action:** **LOCK**. Cancel Order.

### B. The "Static" Blindness
-   **Condition:** Volatility (ATR) increases by > 50%, but Strategy Stop Loss remains fixed (e.g., 10 pips).
-   **Diagnosis:** Parameter Mismatch. The stop is now within the noise floor.
-   **Action:** **LOCK**. Strategy must re-calibrate or shut down.

### C. The "Liquidity" Vacuum
-   **Condition:** Strategy attempts "Breakout" entry during a "Dead Zone" (Low Volatility / No News).
-   **Diagnosis:** Context Blindness. Breakouts require fuel. There is no fuel.
-   **Action:** **LOCK**.

---

## 3. Escalation Thresholds

1.  **Level 1 (Warning):** Single Trade Mismatch.
    *   *Action:* Kill specific trade. Log Warning.
2.  **Level 2 (Sector Lock):** Multiple Mismatches in one Asset Class.
    *   *Action:* Disable Asset Class (e.g., Disable all Forex Pairs).
3.  **Level 3 (Global Shutdown):** Widespread Mismatch via Correlation.
    *   *Action:* **HARD RESET**. Stop all trading. Manual Review required.

---

## 4. Enablement Criteria (The Clean Slate)

Strategies are **RE-ENABLED** only when Alignment is verified:

### A. Regime Synchronization
-   **Condition:** Strategy Logic matches Regime Tag.
    *   *Trend Strategy* <-> *Trend Regime* (Confirmed).
    *   *Range Strategy* <-> *Range Regime* (Confirmed).
-   **Action:** Enable Execution.

### B. Parameter Audit
-   **Condition:** Risk Parameters (Stops/Targets) utilize *current* Volatility metrics (ATR).
-   **Action:** Pass Validation.

---

## 5. Failure Clusters (The "Optimization" Trap)

### The "Over-Fitted" Bot
-   **Context:** Bot worked perfectly last month (Range).
-   **Mistake:** Letting it run this month (Trend).
-   **Outcome:** It keeps shorting the new highs. Account destroyed.

### The "Lagging" Switch
-   **Context:** Regime shifts from Low Vol to High Vol.
-   **Mistake:** Slow reaction time (Lag).
-   **Outcome:** Taking 3 stops before recognizing the change. The system must be proactive (Volatility Alert), not reactive (PnL Stop).

### The "Hidden" Mismatch
-   **Context:** Trading a "Trend" strategy on a 1-minute chart during a Daily Range.
-   **Mistake:** "It's trending on the 1-minute!"
-   **Outcome:** Scope Mismatch. The 1-minute trend is just noise inside the Daily Range. Structure overrides Noise.
