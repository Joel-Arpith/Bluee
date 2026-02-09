# Global Invalidation: Low-Vol → High-Vol Transition

**Topic:** E4.3 — Low-Vol → High-Vol Transition
**Role:** Strategy_Gatekeeper / Shock_Manager
**Target:** GLOBAL SYSTEM DISABLE (Expansion Shock).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (Expansion Shock)**
When the market transitions from a **Low-Volatility** (Compressed) state to a **High-Volatility** (Expansion) state, all strategies calibrated to the previous regime are **DISABLED**.

### Philosophy
-   **Drift vs. Drive:** Strategies working in Low-Vol rely on "Drift" (slow moves). High-Vol relies on "Drive" (violent moves). The parameters are incompatible.
-   **The "Stop" Graveyard:** Fixed-pip stops safe in Low-Vol are noise in High-Vol. They will be swept instantly.
-   **Ignition Lag:** The initial burst of volatility is often directional *discovery*, not directional *commitment*.

---

## 2. Invalidation Conditions (Force DISABLE)

The following signatures confirm the Regime has shifted violently. Immediate **DISABLE** required:

### A. The "Sigma" Break
-   **Condition:** Current candle range > 3x the average of the last 20 candles.
-   **Diagnosis:** Regime Shift. The "Quiet" market is dead.
-   **Action:** **LOCK** All active strategies. Cancel pending orders.

### B. ATR Explosion
-   **Condition:** 1-Hour ATR increases by > 50% in a single session.
-   **Diagnosis:** Structural Instability. Risk models based on yesterday's ATR are undefined.
-   **Action:** **LOCK**. Re-calibration needed.

### C. Volume Shock
-   **Condition:** Volume spike > 400% of the previous hour average.
-   **Diagnosis:** New Participants (Institutions/Algos) have entered. The "Retail" game is over.
-   **Action:** **LOCK**. Stand aside until the Titans finish fighting.

---

## 3. Enablement Criteria (Re-Calibration)

Strategies are **RE-ENABLED** only when the System adapts to the new Energy:

### A. Parameter Dilution (Wide Mode)
-   **Condition:** Stop Loss and Take Profit levels are widened by the *Expansion Factor* (e.g., if Vol doubles, Stops double).
-   **Action:** Enable **Momentum** strategies with reduced position size (to maintain risk constant).

### B. The "Retest" Validation
-   **Condition:** Price pulls back to the origin of the expansion and holds.
-   **Action:** Enable **Trend Following** strategies. This proves the expansion wasn't a "Stop Run".

---

## 4. Failure Clusters (The "Optimized" Fail)

### The "Scalper" Death
-   **Context:** Low-Vol range trading signals.
-   **Mistake:** Continuing to fade the edges as Volatility expands.
-   **Outcome:** The "Fade" is run over by an expansion candle. Account blown because the "Stop" was mental, based on "it never moves that far".

### The "Fixed Risk" Ruin
-   **Context:** Using a 10-pip stop because "it worked all week".
-   **Mistake:** Ignoring that ATR just jumped to 60 pips.
-   **Outcome:** Stopped out by random noise. The setup was valid, but the stops were priced for a different market.

### The "Breakout" Chase
-   **Context:** Initial volatility burst.
-   **Mistake:** Buying the tip of the Sigma candle.
-   **Outcome:** Volatility works both ways. The "Snap-back" (mean reversion of volatility) drags price back, stopping out the chaser before the real trend begins.
