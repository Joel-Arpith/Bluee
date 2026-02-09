# Strategy Invalidation: Rotational & Mean-Reverting Behavior

**Topic:** E1.2 — Rotational / Mean-Reverting Behavior
**Role:** Strategy_Gatekeeper
**Target:** Trend-Following, Breakout, and Momentum strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE**
When rotational behavior (Range/Chop) is detected, all **Trend-Following** and **Breakout** strategies are **DISABLED** by default.

### Scope
-   **Breakout Systems:** Entering on new Highs/Lows.
-   **Trend Continuation:** Buying pullbacks (Flags) expecting expansion.
-   **Momentum:** Chasing large candles.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on directional logic:

### A. Regime Classification: `RANGE_DEFINED_BOUNDARIES`
-   **Condition:** Price is respecting two clear horizontal boundaries (Support/Resistance).
-   **Structure:** Swings are failing to displace; frequently returning to Equilibrium (EQ).
-   **Logic:** In a defined range, "New Highs" are failure points (Liquidity Sweeps), not breakout signals.

### B. Regime Classification: `RANGE_UNDEFINED_CHOP`
-   **Condition:** Moving Averages are entangled (flat slope).
-   **Candles:** Excessive overlap (>70%), mixed colors, long wicks on both sides.
-   **Logic:** Chop destroys trend premia. Directional signals here are noise/random walk.

### C. Volatility Mismatch
-   **Condition:** Current volatility state is **Contraction** (Low Volatility).
-   **Logic:** Trends require Expansion energy. Trading breakouts in low volatility leads to "fakeouts" as price lacks the energy to escape the range.

---

## 3. Enablement Criteria (Breakout Logic)

To override the `DISABLE` status and attempt a Breakout/Trend trade, **ALL** of the following must be true:

### Required Confidence: HIGH
1.  **Valid Build-Up:** Price must compress *tightly* against the boundary (Pre-Breakout Contraction) prior to the move.
2.  **Ignition Event:** A strong displacement candle *closes* clearly outside the range (no wicks).
3.  **Volume/Velocity:** Volatility state must shift from Contraction to **Expansion** simultaneously with the break.

**Note:** A "wick" above the range high is **NOT** a breakout; it is a range rotation signal.

---

## 4. Re-enablement Prerequisites (Return to Trend)

Trend strategies can be **RE-ENABLED** only when:
1.  **Techncial Acceptance:** Price holds above/below the breakout level on a retest (Resistance becomes Support).
2.  **Moving Average Separation:** Averages untangle and fan out with slope.
3.  **Structure Sync:** New Higher High / Lower Low sequence begins away from the range.

---

## 5. Common Failure Patterns

### The "breakout" Chase
-   **Context:** `RANGE_DEFINED_BOUNDARIES`
-   **Mistake:** Buying the break of the Range High immediately without build-up.
-   **Outcome:** Price sweeps liquidity, reverses, and rotates to the Range Low (Fakeout).

### The "Chop" Grind
-   **Context:** `RANGE_UNDEFINED_CHOP`
-   **Mistake:** Trying to trade a "trend" on lower timeframes because the Higher Timeframe is "flat".
-   **Outcome:** Multiple stop-losses as price whipsaws both ways; death by a thousand cuts.

### The "Early" Anticipation
-   **Context:** Late Range.
-   **Mistake:** Anticipating the breakout before the range is broken.
-   **Outcome:** Stuck in dead money or stopped out on a final rotation.
