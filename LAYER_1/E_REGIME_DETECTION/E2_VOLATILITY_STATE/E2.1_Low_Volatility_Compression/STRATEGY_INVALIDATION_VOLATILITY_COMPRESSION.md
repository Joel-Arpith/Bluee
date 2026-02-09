# Strategy Invalidation: Low-Volatility Compression

**Topic:** E2.1 — Low-Volatility Compression
**Role:** Strategy_Gatekeeper
**Target:** Momentum, Breakout, and Structure-Based strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE ALL**
When a state of **Low-Volatility Compression** is detected, **ALL** Standard Technical Strategies are **DISABLED**.

### Scope
-   **No "Pre-Positioning":** Attempting to guess the expansion direction is forbidden.
-   **No Structure Reads:** Structure inside compression is noise (fractal chaos).
-   **No Oscillators:** Overbought/Oversold signals in compression are meaningless.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock:

### A. The "Coil" State (NR7 / Inside Bars)
-   **Condition:** Series of candles where High-Low range is strictly diminishing (Inside Bars) or historically low (NR7 - Narrowest Range in 7 candles).
-   **Logic:** The market is storing energy. The "spring" is tightening. Current price levels are irrelevant; only the *release* matters.

### B. ATR Collapse
-   **Condition:** Average True Range (ATR) drops below the 20-period minimum baseline.
-   **Logic:** Volatility impacts spread/commission efficiency. Trading here guarantees negative expectancy due to transaction costs relative to potential range.

### C. The "Hollow" Flatline
-   **Condition:** Price moves horizontally with near-zero volume participation (e.g., Post-Close Fri, Holiday Pre-Open).
-   **Logic:** Absence of participants. Any movement is algorithmic drift or spread widening.

---

## 3. Enablement Criteria (The Release)

The only valid action is **WAIT**. Strategies are **RE-ENABLED** only up on a verified **Expansion Event**:

### A. Volatility Expansion (Ignition)
-   **Condition:** A candle prints with Range > 2x the average of the compression zone.
-   **Requirement:** Must CLOSE near the extreme (No wick rejection).

### B. Level Displacement
-   **Condition:** Price forcefully clears the accumulation bounds.
-   **Confirmation:** Volume spike accompanies the break.

---

## 4. Re-enablement Prerequisites (Post-compression)

Transitions from Compression can be violent. To trade the aftermath:
1.  **Wait for First Pullback:** Never chase the ignition candle.
2.  **Verify Acceptance:** Price must hold the breakout level (Resistance becomes Support) on the first test.
3.  **Expansion Phase:** Gatekeeper shifts status from `DISABLE` to `ENABLE_MOMENTUM`.

---

## 5. Failure Patterns (The Premature Entrant)

### The "Anticipator"
-   **Context:** Symmetrical Triangle coil.
-   **Mistake:** "It looks bullish, I'll buy early to get a good price."
-   **Outcome:** 70% of coils open with a "Fakeout" (stop hunt) in the opposite direction before the real move. Anticipator provides the liquidity for the stop hunt.

### The "Boredom" Trade
-   **Context:** 2 hours of flat movement.
-   **Mistake:** forcing a trade to "feel productive".
-   **Outcome:** Death by spread. Churning account for 0.5R wins and 1R losses.

### The "Reversal" Fade
-   **Context:** Coil breaks out hard.
-   **Mistake:** Fading the expansion candle because it "moved too fast".
-   **Outcome:** Getting run over by the volatility release. Compressed energy release creates sustained runs, not mean reversion.
