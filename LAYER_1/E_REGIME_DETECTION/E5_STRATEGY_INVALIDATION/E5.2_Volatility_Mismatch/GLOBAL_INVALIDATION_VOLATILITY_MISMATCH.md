# Global Invalidation: Volatility Mismatch

**Topic:** E5.2 — Volatility Mismatch (Global Invalidation)
**Role:** Strategy_Gatekeeper / Risk_Manager
**Target:** GLOBAL SYSTEM DISABLE (Risk Model Failure).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (Risk Model Failure)**
When the **Market Volatility (ATR/Sigma)** exceeds or falls below the **Strategy's Design Envelope**, the **ENTIRE SYSTEM** is locked.

### Philosophy
-   **Risk is Dynamic:** A strategy designed for 10-pip moves cannot survive 100-pip moves, and vice versa.
-   **The "Grind" vs. "Shock":** Low Volatility strategies get crushed by Shocks. High Volatility strategies starve in the Grind (Spread decay).
-   **Mandatory Calibration:** There is no "All-Weather" parameter set. Mismatch = Death.

---

## 2. Invalidation Conditions (Force DISABLE)

The following mismatch signatures trigger an immediate **SYSTEM DISABLE**:

### A. The "Spreads" Death (Low-Vol Trap)
-   **Condition:** Average Win Size < (2x Spread + Commission).
-   **Diagnosis:** Mathematical Ruin. The volatility is too low to cover the cost of business.
-   **Action:** **LOCK** All Trading. Minimum Volatility Threshold not met.

### B. The "Steamroller" (High-Vol Trap)
-   **Condition:** Current 1H ATR > 4x Strategy Stop Loss distance.
-   **Diagnosis:** Noise Exposure. Normal market breathing will trigger the stop loss.
-   **Action:** **LOCK**. Stop Loss is statistically insignificant.

### C. The "Gap" Exposure
-   **Condition:** Strategy holds positions through a weekend or major holiday during a "High Volatility" regime tag.
-   **Diagnosis:** Unquantifiable Risk. Gaps can exceed account equity.
-   **Action:** **Force Close** All Positions. **LOCK** Entry logic.

---

## 3. Escalation Thresholds

1.  **Level 1 (Volatility Alert):** ATR deviates by > 20% from Strategy Baseline.
    *   *Action:* Disable Re-Entries. Allow current trade to manage.
2.  **Level 2 (Risk Breach):** Slippage on execution > 20% of projected Stop Loss.
    *   *Action:* **HARD LOCK**. Market liquidity is insufficient for the volatility.
3.  **Level 3 (Black Swan):** 5-Sigma Move in < 1 minute.
    *   *Action:* **EMERGENCY SHUTDOWN**. Pull all quotes/orders.

---

## 4. Enablement Criteria (The Safe Zone)

Strategies are **RE-ENABLED** only when the Environment is within Spec:

### A. Envelope Verification
-   **Condition:** Current ATR is within [Min_ATR, Max_ATR] bounds defined in the Strategy Config.
-   **Action:** Enable Execution.

### B. Slippage Assessment
-   **Condition:** Average Slippage over last 5 ticks is < 10% of Target Spread.
-   **Action:** Execution Environment is Stable.

---

## 5. Failure Clusters (The "Static" Victim)

### The "Fixed Lot" Failure
-   **Context:** Volatility doubles.
-   **Mistake:** Trading the same lot size.
-   **Outcome:** Dollar Risk doubles. Risk of Ruin increases exponentially. Position Sizing *must* be inverse to Volatility.

### The "Tight Stop" in Crisis
-   **Context:** News Event (High Vol).
-   **Mistake:** Using a tight technical stop.
-   **Outcome:** Slippage triggers the stop 20 pips worse than planned. The fill determines the loss, not the order.

### The "Night" Grind
-   **Context:** Asian Session (Low Vol).
-   **Mistake:** Running a "Breakout" strategy.
-   **Outcome:** Breakout fails (no follow-through). Cost of spread eats the account alive. Strategies must sleep when Volatility sleeps.
