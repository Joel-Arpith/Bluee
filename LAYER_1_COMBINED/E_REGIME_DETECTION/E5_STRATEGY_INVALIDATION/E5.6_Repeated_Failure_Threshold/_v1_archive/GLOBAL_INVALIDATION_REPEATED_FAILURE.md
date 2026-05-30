# Global Invalidation: Repeated Failure Threshold

**Topic:** E5.6 — Repeated Failure Threshold (Global Invalidation)
**Role:** Strategy_Gatekeeper / Circuit_Breaker
**Target:** GLOBAL SYSTEM DISABLE (Performance Gating).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (Performance Stop)**
When a Strategy, Asset, or the Global Account breaches the **Defined Failure Tolerance**, execution is **PERMANENTLY LOCKED** for the session/period.

### Philosophy
-   **The "Broken Compass":** If you lose 3 times in a row, you are not "unlucky"; you are *wrong*. Your reading of the regime is inverted.
-   **The "Tilt" Guard:** The probability of a successful trade *decreases* with each consecutive loss due to psychological degradation (Revenge Trading).
-   **Preservation First:** It is better to miss a recovery than to dig a deeper hole.

---

## 2. Invalidation Conditions (Force DISABLE)

The following Performance Signatures trigger an immediate **SYSTEM DISABLE**:

### A. The "Three-Strike" Asset Lock
-   **Condition:** 3 Consecutive Stop Losses on the *Same Asset* within a 4-Hour window.
-   **Diagnosis:** Asset/Strategy Mismatch. The Asset is doing something the Strategy does not understand.
-   **Action:** **LOCK Asset** for 24 Hours.

### B. The "Session" Bleed (Global)
-   **Condition:** Global Equity Drawdown > 2% of Account Balance within a Single Session (e.g., London).
-   **Diagnosis:** Regime Mismatch. The entire market environment is hostile to the current portfolio.
-   **Action:** **LOCK Global Execution** until Next Session Open.

### C. The "Frequency" Overload
-   **Condition:** > 5 Trades Executed in < 15 Minutes (Churning).
-   **Diagnosis:** Execution Error / Algo Loop / Tilt.
-   **Action:** **EMERGENCY STOP**. High-Frequency Churn kills via spread/fees.

---

## 3. Cooldown Requirements

| Breach Level | Cooldown Duration | Reset Requirement |
| :--- | :--- | :--- |
| **Asset Lock (3 Strikes)** | 24 Hours | No Override. Must wait. |
| **Session Lock (2% DD)** | 8 Hours | Next Major Session Open. |
| **Global Lock (5% DD)** | 1 Week | Manual Review of all Logic. |

---

## 4. Enablement Criteria (The Reset)

Strategies are **RE-ENABLED** only after the Penalty Box period expires AND:

### A. The "Paper" Test
-   **Condition:** Trader successfully calls 3 "Paper" trades (mental/sim) in a row.
-   **Action:** Confidence Restored. Unlock Live Execution.

### B. The "Fresh" Start
-   **Condition:** A new Daily Open occurs.
-   **Action:** Reset Daily Loss Counters. Yesterday is gone.

---

## 5. Failure Clusters (The "Revenge" Victim)

### The "Martingale" Recovery
-   **Context:** Down 3R.
-   **Mistake:** "Refusing to accept the loss" and doubling size.
-   **Outcome:** The 4th trade loses. Account is now down 10R. Unrecoverable.

### The "One More" Try
-   **Context:** Locked out by the system.
-   **Mistake:** Manually overriding the lock because "The setup is perfect".
-   **Outcome:** Murphy's Law. The override trade often loses, and the psychological damage of breaking one's own rules is catastrophic.

### The "Breakeven" Chase
-   **Context:** Down 1.5% for the day.
-   **Mistake:** "I just want to get back to flat."
-   **Outcome:** You force trades in low-volatility conditions. You end the day down 4%. Accept the small red day; it is a victory compared to the big red day.
