# Strategy Invalidation: Trend Exhaustion (No Reversal)

**Topic:** E1.4 — Trend Exhaustion without Reversal
**Role:** Strategy_Gatekeeper
**Target:** Continuation (Trend) AND Reversal strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE ALL**
When a trend enters an **Exhaustion** phase, **BOTH** Trend-Continuation and Counter-Trend Reversal strategies are **DISABLED** by default.

### Scope
-   **Trend Continuation:** Buying "high" expecting further expansion.
-   **Reversal Fades:** Selling "tops" expecting a collapse.
-   **Exhaustion != Reversal**: Exhaustion implies a loss of *drive*, not necessarily a change in direction. Price often transitions to `RANGE_UNDEFINED_CHOP` or `TREND_WEAK_GRINDING` (Distribution) rather than reversing.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on all directional execution:

### A. Regime Classification: `EXHAUSTION_STATE`
-   **Condition:** Divergence between Price (making Highs) and Momentum/Volume (declining).
-   **Structure:** Candle bodies shrinking (Doji/Spinning Tops) at structure highs.
-   **Logic:** The "fuel" is gone. Continuation is low probability, but sellers are not yet present to force a reversal.

### B. Volatility Decay (Compression High)
-   **Condition:** Price makes a new high, but Volatility (ATR) is contracting significantly.
-   **Logic:** The trend is "drifting" on inertia. There is no aggression to sustain a breakout (Trap risk), nor enough volatility to fund a profitable reversal move.

### C. Participation Vacuum
-   **Condition:** Move extends into a "Dead Zone" (e.g., late NY session / Post-Close).
-   **Logic:** Major players have ceased participation. Any movement here is algorithmic noise or retail chasing, prone to unrelated random walk behavior.

---

## 3. Enablement Criteria (Stand Aside)

The default action in Exhaustion is **WAIT**.

To Enable **Continuation** (Re-Trend):
1.  **Reset:** Price must pull back and consolidate (build cause).
2.  **Ignition:** Fresh expansion candle breaks the exhaustion range.

To Enable **Reversal** (Fade):
1.  **Structure Break:** Must see a visible structural shift (`TREND_STRUCTURE_BREAK`).
2.  **Momentum Injection:** Bearish displacement candle larger than the preceding 3 bullish candles.

---

## 4. Re-enablement Prerequisites (Transition)

Strategies are **RE-ENABLED** only when the regime transitions out of Exhaustion:
1.  **To Range:** Price establishes clear boundaries (Enable Range Strategies).
2.  **To Trend:** Price resets via deep pullback and prints freshness (Enable Trend Strategies).
3.  **To Reversal:** Price validates a reversal structure (Enable Reversal Strategies).

**CRITICAL:** Do NOT anticipate the next state. Exhaustion can persist as a "Zombie Trend" for hours.

---

## 5. Common Failure Patterns

### The "Tired Trend" Buy
-   **Context:** `EXHAUSTION_STATE`
-   **Mistake:** Buying a breakout because "the trend is strong".
-   **Outcome:** Price pokes the high, finds no buyers, and drifts back down (SFP).

### The "Premature" Top
-   **Context:** Divergence present.
-   **Mistake:** Shorting immediately because "momentum is dying".
-   **Outcome:** Price grinds higher slowly (Zombie Trend) for another 20 points, stopping out early shorts before eventually turning.

### The "Drift" Death
-   **Context:** Low Volatility drift.
-   **Mistake:** Entering any trade expecting a move.
-   **Outcome:** Price moves nowhere; spread and swap costs eat capital; mental capital drained by boredom/anxiety.
