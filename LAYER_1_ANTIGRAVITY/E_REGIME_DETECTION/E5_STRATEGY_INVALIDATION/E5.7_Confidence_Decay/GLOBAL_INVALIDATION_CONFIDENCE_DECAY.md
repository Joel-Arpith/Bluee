# Global Invalidation: Confidence Decay Conditions

**Topic:** E5.7 — Confidence Decay Conditions (Global Invalidation)
**Role:** Strategy_Gatekeeper / Psychology_Monitor
**Target:** GLOBAL SYSTEM DISABLE (Trader Compromised).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (Psychological Compromise)**
When the **Trader's Confidence Metrics** show signs of degradation (Hesitation, Impulse, Deviation from Plan), the **ENTIRE SYSTEM** is locked.

### Philosophy
-   **The "Execution Gap":** A perfect strategy executed with hesitation is a losing strategy.
-   **Internal Volatility:** When a trader's internal state is volatile (fear/greed/frustration), they project noise onto the chart.
-   **Protection:** The system protects the capital from the trader.

---

## 2. Invalidation Conditions (Force DISABLE)

The following Confidence Decay Signatures trigger an immediate **SYSTEM DISABLE**:

### A. The "Hesitation" Drag (Paralysis)
-   **Condition:** Time between Signal Generation and Execution > 1 minute (for M1/M5 charts).
-   **Diagnosis:** Fear of Loss. You don't trust the edge.
-   **Action:** **LOCK**. Late entry ruins Risk/Reward.

### B. The "Impulse" Override (Boredom)
-   **Condition:** Executing a trade *outside* of defined Setup Zones (No Signal).
-   **Diagnosis:** Boredom / Gambling. Trading for dopamine, not profit.
-   **Action:** **HARD LOCK** for Session.

### C. The "Size" Deviation (Desperation/Arrogance)
-   **Condition:** Changing Lot Size by > 50% without a corresponding change in Stop Loss distance or Volatility.
-   **Diagnosis:** Emotional Sizing (Martingale or "YOLO").
-   **Action:** **LOCK**. Risk Management Violation.

---

## 3. Cooldown Requirements

| Decay Type | Cooldown Duration | Rationale |
| :--- | :--- | :--- |
| **Hesitation** | 1 Hour | Re-center and trust the numbers. |
| **Impulse** | End of Session | Dopamine detox required. |
| **Sizing Violation** | 24 Hours | Serious breach of discipline. |

---

## 4. Enablement Criteria (The Restoration)

Strategies are **RE-ENABLED** only when Discipline is Restored:

### A. The "Checklist" Validation
-   **Condition:** Trader must manually confirm adherence to the Pre-Trade Checklist for the next 3 setup alerts *without* executing.
-   **Action:** Prove you can see the setup without needing to click.

### B. The "Small" Reset
-   **Condition:** Next trade executed at 25% of normal size.
-   **Action:** Re-build confidence with low stakes. Exposure therapy.

---

## 5. Failure Clusters (The "Spiral" Victim)

### The "Gun Shy" Trader
-   **Context:** Took 2 losses. Setup 3 appears.
-   **Mistake:** Staring at the button, sweating, and missing the entry.
-   **Outcome:** Setup 3 was the winner. Now you are frustrated (FOMO) and chase the entry late (Loser).

### The "God Mode" Complex
-   **Context:** Won 5 trades in a row.
-   **Mistake:** "I can't lose. Triple the size."
-   **Outcome:** Market regime shifts. You give back 10 trades worth of profit in one "God Mode" loss.

### The "Make Back" Mentality
-   **Context:** Down for the day.
-   **Mistake:** creating "Setups" where there are none.
-   **Outcome:** You are trading your PnL, not the chart. The market doesn't care about your PnL.
