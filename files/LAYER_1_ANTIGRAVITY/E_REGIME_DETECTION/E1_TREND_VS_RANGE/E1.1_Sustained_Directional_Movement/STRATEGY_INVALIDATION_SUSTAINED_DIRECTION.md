# Strategy Invalidation: Sustained Directional Movement

**Topic:** E1.1 — Sustained Directional Movement
**Role:** Strategy_Gatekeeper
**Target:** Range-Based, Mean-Reversion, and Counter-Trend strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE**
When sustained directional movement (Trend) is detected, all **Range** and **Counter-Trend** strategies are **DISABLED** by default.

### Scope
-   **Range Fades:** Attempts to sell highs / buy lows.
-   **Mean Reversion:** Betting on a return to VWAP/Average.
-   **Oscillator Extremes:** RSI/Stochastics "Overbought" signals.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on mean-reversion logic:

### A. Regime Classification: `TREND_STRONG_IMPULSIVE`
-   **Condition:** Price is printing clean Higher Highs (Bullish) or Lower Lows (Bearish) with minimal overlap.
-   **Velocity:** Candles are large, unidirectional, and closing near extremes.
-   **Logic:** In a strong impulse, "Overbought" is a sign of strength, not a reversal signal.

### B. Volatility Mismatch
-   **Condition:** Current volatility state is **Expansion**.
-   **Logic:** Ranges require *Contraction*. Attempting to define range boundaries during Expansion is a high-probability failure.

### C. News Distortion
-   **Condition:** Movement is driven by a High-Impact news catalyst (Post-News Shock).
-   **Logic:** Fundamental repricing ignores technical "overextension" levels.

---

## 3. Enablement Criteria (Reversal / Fade Logic)

To override the `DISABLE` status and attempt a Fade/Reversal, **ALL** of the following must be true:

### Required Confidence: HIGH
1.  **Structural Break:** Must wait for a confirmed `TREND_STRUCTURE_BREAK` (e.g., strong CHoCH against the trend).
2.  **Climax Signature:** Visible Blow-off Top or Selling Climax event (Volume spike + Wick rejection).
3.  **Time Alignment:** Reversal setup occurs during a key session reversal window (e.g., London Close, NY Lunch reversal).

**Note:** "Price is too high/low" is **NOT** a valid enablement reason.

---

## 4. Re-enablement Prerequisites (Return to Range)

Range strategies can be **RE-ENABLED** only when:
1.  **Momentum Decay:** Candle bodies shrink, overlap increases (`TREND_WEAK_GRINDING` transition).
2.  **Boundary Establishment:** Price establishes TWO clear touch points on both sides (High/Low) without breaking.
3.  **Volatility Contraction:** ATR decreases, indicates market is accepting new value area.

---

## 5. Common Failure Patterns

### The "Top Picker" Trap
-   **Context:** `TREND_STRONG_IMPULSIVE`
-   **Mistake:** Selling the first red candle or resistance level.
-   **Outcome:** Stopped out as price flags and continues higher.

### The "Oscillator" Fallacy
-   **Context:** Sustained Direction.
-   **Mistake:** Buying because RSI is < 20.
-   **Outcome:** Price continues lower while RSI stays "Oversold" for extended period (Embedded).

### The "News Fade"
-   **Context:** Post-News Repricing.
-   **Mistake:** Fading the initial impulse assuming it's an overreaction.
-   **Outcome:** Market trends for the entire session to price in new data.
