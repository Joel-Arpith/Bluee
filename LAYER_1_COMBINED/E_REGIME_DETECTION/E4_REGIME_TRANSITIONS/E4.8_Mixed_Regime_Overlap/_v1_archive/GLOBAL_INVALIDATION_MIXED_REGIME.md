# Global Invalidation: Mixed-Regime Overlap

**Topic:** E4.8 — Mixed-Regime Overlap
**Role:** Strategy_Gatekeeper / Conflict_Arbiter
**Target:** GLOBAL SYSTEM DISABLE (Decision Paralysis).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (The Grinder)**
When the market exhibits conflicting Regime Signals simultaneously (e.g., Trend Structure on H1 + Overbought Divergence on M15 + Volatility Contraction), **ALL** Directional Strategies are **DISABLED**.

### Philosophy
-   **No Arbitration:** We do not guess which signal will win. We step aside until one *does* win.
-   **The "Whipsaw" Factory:** Overlapping regimes generate valid buy signals and valid sell signals in the same hour. Both get stopped out.
-   **Clarity is the Edge:** If you have to squint to see the regime, there is no regime.

---

## 2. Invalidation Conditions (Force DISABLE)

The following signatures confirm the Market is Confused. Immediate **DISABLE** required:

### A. The "Conflict" Signal
-   **Condition:** Trend Logic generates a "BUY" while Range Logic generates a "SELL" (at a resistance band) within the same 15-minute window.
-   **Diagnosis:** Algo War. Different timeframes are fighting.
-   **Action:** **LOCK** both strategies. Do not take the "best" one.

### B. Moving Average Spaghetti
-   **Condition:** Fast (20), Medium (50), and Slow (200) Moving Averages are intertwined and flat/horizontal.
-   **Diagnosis:** No Trend. No Momentum. Pure Random Walk.
-   **Action:** **LOCK** Trend Following.

### C. The "Diamond" Volatility Pattern
-   **Condition:** Price makes a Higher High (Expansion) followed immediately by a Lower Low (Expansion), then contracts (Inside Bar).
-   **Diagnosis:** Broadening Formation (Megaphone). The most dangerous pattern in trading.
-   **Action:** **LOCK**. Volatility is expanding in *both* directions. There is no safe stop loss.

---

## 3. Enablement Criteria (The Victor)

Strategies are **RE-ENABLED** only when one Regime dominates the other:

### A. The "Fanning" (Trend Win)
-   **Condition:** Moving Averages untangle and fan out in correct order (20 > 50 > 200).
-   **Action:** Enable Trend Logic.

### B. The "Channel" (Range Win)
-   **Condition:** Price respects parallel boundaries for 3 touches.
-   **Action:** Enable Range Logic.

### C. Resolution Break
-   **Condition:** Price breaks the "Diamond/Megaphone" High or Low and *holds*.
-   **Action:** Enable Breakout Logic.

---

## 4. Failure Clusters (The "Analysis" Trap)

### The "Timeframe" Blender
-   **Context:** Daily is Bullish. Hourly is Bearish. 5-Minute is Ranging.
-   **Mistake:** "I'll trade the Daily bias on the 5-minute."
-   **Outcome:** You get chopped by the Hourly correction. Mixing regimes without alignment is un-survivable.

### The "Bias" Confirmation
-   **Context:** Conflicting signals.
-   **Mistake:** Picking the signal that matches your opinion ("I think it's going up, so I'll ignore the Bearish Divergence").
-   **Outcome:** The market exploits your bias. The ignored signal is usually the one that pays.

### The "Hedging" Illusion
-   **Context:** Buying and Selling simultaneously to "capture the breakout".
-   **Mistake:** Thinking you are hedged.
-   **Outcome:** Spread expansion and volatility stop you out on *both* sides (The Diamond Pattern killer).
