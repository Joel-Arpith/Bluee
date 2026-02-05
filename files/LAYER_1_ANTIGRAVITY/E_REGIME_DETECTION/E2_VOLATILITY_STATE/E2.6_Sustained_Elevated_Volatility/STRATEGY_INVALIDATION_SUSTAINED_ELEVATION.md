# Strategy Invalidation: Sustained Elevated Volatility

**Topic:** E2.6 — Sustained Elevated Volatility
**Role:** Strategy_Gatekeeper
**Target:** Standard Range, Precision, and Tight-Stop strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE** (Structural Logic)
When the market enters a **Sustained Elevated Volatility** regime (High ATR persistence > 4 hours), all **Precision-Based** and **Fixed-Risk** strategies are **DISABLED**.

### Scope
-   **No Tight Stops:** Using standard stop loss pip-distances is forbidden (Stop hunting is guaranteed).
-   **No "Clean" Tests:** Expecting hair-trigger reactions to levels is forbidden. Levels act as "Zones" of 20-30 pips.
-   **Reality:** The market is "wide and loose". Transaction costs (Stop width + Slippage) destroy standard R:R models.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on precision execution:

### A. ATR Plateau (The High Road)
-   **Condition:** ATR rises to > 2x Baseline and *stays* there for > 4 hours (does not revert).
-   **Logic:** Volatility has become structural. This is a new "Normal". Old parameters (Stop Loss, Take Profit) are obsolete.

### B. The "Wick" Jungle
-   **Condition:** > 50% of recent candles have wicks exceeding the average body size.
-   **Logic:** High-frequency algo battling. Price is sweeping both sides constantly. Directional conviction is low; range expansion is high.

### C. The "Round Number" Violation
-   **Condition:** Psychological levels (e.g., 1.2000) are broken and reclaimed multiple times in a session.
-   **Logic:** Key pivots are being used as liquidity pools, not structural barriers.

---

## 3. Enablement Criteria (Adapt or Die)

Standard strategies remain **DISABLED**. Trading is allowed ONLY with **ADAPTED** parameters:

### A. Wide-Range Mode (Volatility Adjustment)
-   **Condition:** Stop Loss must be widened by a factor of volatility increase (e.g., if ATR is 2x, Stop is 2x).
-   **Constraint:** Position size must be reduced proportionally to maintain risk.

### B. The "Climax" Scalp
-   **Condition:** Entering only at the absolute extremes of the elevated range (3-Sigma bands).
-   **Logic:** In sustained high vol, mean reversion only works at the edges of the chaos.

---

## 4. Re-enablement Prerequisites (Normalization)

Standard Precision strategies are **RE-ENABLED** only when the fever breaks:
1.  **Compression Signal:** A sequence of 3+ "Inside Bars" or NR7 pattern.
2.  **Structuring:** Price creates a tight flag/pennant that holds for > 1 hour.
3.  **ATR Decay:** ATR drops back below the 1.5x Baseline threshold.

---

## 5. Failure Patterns (The Grinder)

### The "Fixed Stop" Trader
-   **Context:** ATR is 40 pips (Normal is 15).
-   **Mistake:** Using a 10 pip stop loss.
-   **Outcome:** 10 consecutive losses. The setup was right; the parameters were suicidal.

### The "Breakout" Victim
-   **Context:** Sustained whip (Wick Jungle).
-   **Mistake:** Buying the "breakout" of the range high.
-   **Outcome:** Price expands 10 pips, reverses, expands 10 pips lower. It's an expanding megaphone, not a breakout.

### The "Fatigue" Entry
-   **Context:** 6 hours of violent chopping.
-   **Mistake:** "It has to stabilize now."
-   **Outcome:** It doesn't. Markets can remain irrational longer than you can remain solvent.
