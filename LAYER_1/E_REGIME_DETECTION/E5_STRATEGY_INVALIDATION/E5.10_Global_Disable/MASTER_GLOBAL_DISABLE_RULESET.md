# Master Global Disable Ruleset (The Circuit Breaker)

**Topic:** E5.10 — Global Disable Conditions (MASTER RULESET)
**Role:** Strategy_Gatekeeper / Supreme_Commander
**Target:** TOTAL SYSTEM DEACTIVATION.

---

## 1. The Supreme Directive

**"If in doubt, FLAT."**

This Master Ruleset overrides **ALL** other logic. If *any* condition in this document is met, the Global System Status is set to **DISABLED** immediately. No Strategy, Agent, or Optimization routine may override this status.

### Hierarchy of Safety
1.  **Capital Survival** (Circuit Breakers)
2.  **Platform Integrity** (Data/Connection)
3.  **Regime Alignment** (Strategy Viability)
4.  **Signal Quality** (Optimization)

---

## 2. Absolute Disable Triggers (The "Kill Switch")

The following conditions force a **HARD SYSTEM SHUTDOWN**.

### Priority 1: Catastrophic Failure (Immediate Close All)
*These events require exiting all positions immediately to prevent ruin.*
1.  **Equity Drawdown Breach:** Global Equity drops > 5% in a single session (e.g., London).
2.  **Broker Disconnect:** Heartbeat lost for > 60 seconds while holding open positions.
3.  **Black Swan Volatility:** 1-Minute ATR spikes > 500% of the 20-period average.
4.  **Execution Loop:** > 10 Orders filled in < 1 minute (Algo Malfunction).

### Priority 2: Operational Lock (No New Entries)
*These events prevent new risk but allow existing risk to manage out.*
1.  **News Window:** T-15 minutes to T+15 minutes of Tier-1 Event.
2.  **Spread Expansion:** Bid-Ask Spread > 3x Average.
3.  **Data Corruption:** Price gaps > 2x ATR detected in feed.
4.  **Regime Conflict:** Conflicting signals from Trend vs. Momentum modules (Invalidation E5.9).

### Priority 3: Psychological Lock (Trader Timeout)
*These events gate the human element.*
1.  **The "Tilt" Series:** 3 consecutive manual overrides of system logic.
2.  **The "Sizing" Breach:** Attempting to trade > Max Lot Size.
3.  **Drawdown limit:** Daily loss limit hit.

---

## 3. Simultaneous Failure Logic

If multiple failures occur simultaneously, the **Highest Severity** action takes precedence.

**Scenario:**
-   *Condition A:* Regime Mismatch (Lock New Entries).
-   *Condition B:* 5% Equity Drop (Close All).

**Result:**
-   **CLOSE ALL** takes precedence. The system does not just "stop entering"; it flees.

---

## 4. Mandatory Cooldown States

| Trigger | Cooldown Period | Reset Requirement |
| :--- | :--- | :--- |
| **Equity Breach (-5%)** | 1 Week | Manual Review of all Logs & Logic. |
| **black Swan Volatility**| 4 Hours | Volatility normalization (< 1.5x Baseline). |
| **Algo Loop** | Indefinite | Code Patch & Backtest Verification. |
| **News Event** | 30 Mins | Structure formation post-news. |
| **Daily Loss Limit** | Until Next Session | Sleep. |

---

## 5. Strict Re-Enablement Prerequisites

The System **CANNOT** self-enable after a Priority 1 Breach.

**Manual Interaction Protocol:**
1.  **Review:** Trader must manually review the "Cause of Death" log.
2.  **Ack:** Trader must physically acknowledge the breach.
3.  **Reset:** System requires a specific command/toggle to reset the "Kill Switch" flag.

**Automated Re-Enablement (Priority 2 Only):**
1.  **Conditions Met:** All metrics (Spread, Volatility, Data) must return to Green Zone for > 15 consecutive minutes.
2.  **Provisional Mode:** Next trade taken at 50% size (Risk Step-Up).

---

## 6. The "Zero Trust" Policy

**We do not "Trust" the market. We "Verify" it.**
If the System cannot Verify the state of the market (due to Data, Chaos, or Mismatch), it assumes the state is **HOSTILE**.

*   **Hostile = DISABLED.**
*   **Disabled = CASH.**
*   **Cash = SURVIVAL.**
