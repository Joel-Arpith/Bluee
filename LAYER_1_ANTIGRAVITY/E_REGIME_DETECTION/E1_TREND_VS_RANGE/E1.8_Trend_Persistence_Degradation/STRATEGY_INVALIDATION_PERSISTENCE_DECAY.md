# Strategy Invalidation: Trend Persistence Degradation

**Topic:** E1.8 — Trend Persistence Degradation
**Role:** Strategy_Gatekeeper
**Target:** Trend-Following (High-Frequency/Scalping) and Momentum strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE** (Decay Dominates)
When a trend enters a state of **Persistence Decay**, all **Immediate Continuation** and **Momentum Scalping** strategies are **DISABLED**.

### Scope
-   **Aggression:** Buying at market on minor pullbacks is forbidden.
-   **Targets:** Expecting "Runner" or "Home Run" extensions is forbidden.
-   **Logic:** The trend is no longer "Self-Reinforcing". It requires effort to maintain. The "Easy Money" phase is over.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on persistence assumptions:

### A. Impulse/Pullback Ratio Decay
-   **Condition:** Impulse legs are getting shorter, while Pullbacks are getting deeper and longer.
-   **Logic:** $Effort > Result$. If buyers have to work harder (volume) to achieve less distance, efficiency is lost.

### B. Overlap Contamination
-   **Condition:** Price structure begins to overlap significantly. Buying tails intersect with previous Selling tails.
-   **Logic:** Clean trends do not allow the "middle" to be revisited. Overlap indicates a shift from `ORDER_FLOW_IMBALANCE` to `TWO_WAY_AUCTION`.

### C. News Saturation
-   **Condition:** The fundamental driver (News) has been fully priced in (Hours after event).
-   **Logic:** The "Shock" value is gone. Market participants are now taking profits, not initiating new risk. The trend has degraded from "Information Repricing" to "Speculative Drift".

---

## 3. Enablement Criteria (Scalp Only / Range Mode)

To override the `DISABLE` status, expectations must shift from **Trend** to **Rotation**.

### Required Confidence: MEDIUM (Reduced Size)
1.  **Deep Discount:** Entries only allowed at Deep Pullback levels (61.8% or Structure Origin).
2.  **Confirmation:** Must wait for a candle close confirmation (No Limit Orders).
3.  **Quick TPs:** Targets must be contracted (First trouble area, not New Highs).

---

## 4. Re-enablement Prerequisites (Restored Persistence)

Full Trend strategies can be **RE-ENABLED** only if usage efficiency returns:
1.  **Velocity Lock:** An Impulse leg prints *without* overlap (Clean candles).
2.  **Time Compression:** Price moves fast again (Time spent at levels decreases).
3.  **Volume Sync:** Volume expands on moves *with* the trend, not just at the ends.

---

## 5. Common Failure Patterns

### The "Forever" Bull
-   **Context:** 5th Leg of a trend.
-   **Mistake:** Assuming the 5th leg will be as strong as the 3rd.
-   **Outcome:** Buying the top of a degradation phase. Price moves up 2 pips, then chops for 3 hours, eventually hitting the stop due to spread/whipsaw.

### The "Breakout" Addict
-   **Context:** Degraded Persistence (Overlap).
-   **Mistake:** Buying a breakout of a consolidated high.
-   **Outcome:** SFP (Swing Failure). In a degraded trend, breakouts are liquidity traps for reversals/complex corrections.

### The "Trailing" Stop
-   **Context:** Grinding higher.
-   **Mistake:** Tight trailing stop behind "recent lows".
-   **Outcome:** Wicks become deeper during degradation. The stop is tagged, and trend continues slowly without the trader.
