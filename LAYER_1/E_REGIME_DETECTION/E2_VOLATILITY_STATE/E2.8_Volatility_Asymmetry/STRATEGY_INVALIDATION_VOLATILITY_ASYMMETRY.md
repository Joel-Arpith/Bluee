# Strategy Invalidation: Volatility Asymmetry

**Topic:** E2.8 — Volatility Asymmetry
**Role:** Strategy_Gatekeeper
**Target:** Mean-Reversion, Range-Bound, and Standard Trend strategies.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE** (Unbalanced Auction)
When the market exhibits **Volatility Asymmetry** (Violent moves in one direction, grinding moves in the other), **ALL** Mean-Reversion and Standard Response strategies are **DISABLED**.

### Scope
-   **No Scaling:** Adding to positions against the violent side is forbidden.
-   **No "Normal" Response:** Standard support/resistance will break on the violent side and hold on the grinding side.
-   **Reality:** The order book is lopsided. One side has aggression (Market Orders); the other side has passivity (Limit Orders).

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock on symmetric assumptions:

### A. The "Elevator vs. Stairs" Signature
-   **Condition:** One direction moves 3x faster (Time/Velocity) than the other.
    *   *Example:* Price grinds up for 30 minutes (Stairs), then erases all gains in 1 minute (Elevator).
-   **Logic:** The "Grind" is distribution to the "Elevator" liquidity providers. The fast move is the dominant sentiment.

### B. Wick Asymmetry
-   **Condition:** Candles display long wicks on ONE side only (e.g., Upper Wicks only).
-   **Logic:** Constant rejection. Supply is aggressive; Demand is tentative.

### C. Spread/Volume Divergence
-   **Condition:** Volume is High on Red candles, Low on Green candles (or vice versa).
-   **Logic:** Participation is asymmetric. The trend against volume is a "Hollow Move".

---

## 3. Enablement Criteria (The Only Play)

Standard two-way trading is disabled. The **ONLY** Enabled logic is **Asymmetric Participation**:

### A. Join the "Fast" Side (Momentum)
-   **Condition:** Only trade in the direction of the High-Velocity moves.
-   **Entry:** Sell the "Stairs" breakdown; Buy the "Elevator" continuation.

### B. Stand Aside (Neutral)
-   If you cannot identify the fast side, **DO NOT TRADE**. Asymmetry often precedes a major break.

---

## 4. Re-enablement Prerequisites (Symmetry Restoration)

Normal strategies are **RE-ENABLED** only when the auction re-balances:
1.  **Velocity Match:** Up and Down legs show similar speed and range.
2.  **Candle Body Balance:** Green and Red candles have roughly equal average body sizes.
3.  **Two-Way Wicks:** Rejections appear on both highs and lows (Range established).

---

## 5. Failure Patterns (The Value Trap)

### The "Dip Buyer" in a Crash
-   **Context:** Asymmetric Drop (Crash).
-   **Mistake:** "Price is too low, I'll buy the bounce."
-   **Outcome:** There is no bounce. The "Elevator" goes to the basement. Asymmetry implies the bid-side has evaporated.

### The "Top Picker" in a Grind
-   **Context:** Asymmetric Grind Up (Squeeze).
-   **Mistake:** Shorting because "It's slow and overlapping."
-   **Outcome:** The "Grind" destroys bears by never offering a pullback deep enough to exit. It dies a death by 1000 cuts.

### The "Oscillator" Divergence
-   **Context:** Asymmetry.
-   **Mistake:** RSI Divergence.
-   **Outcome:** Asymmetry *creates* divergence by definition (Slow price rise = lower momentum). It is a feature, not a reversal signal.
