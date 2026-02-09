# Global Invalidation: News-Based Invalidation

**Topic:** E5.3 — News-Based Invalidation (Global Invalidation)
**Role:** Strategy_Gatekeeper / Event_Marshal
**Target:** GLOBAL SYSTEM DISABLE (Event Risk).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (Event Window)**
Approaching, during, and immediately following a **High-Impact News Event**, the **ENTIRE SYSTEM** is locked.

### Philosophy
-   **Gambling vs. Trading:** Betting on the outcome of a binary event (Data Release) is gambling. We don't do that.
-   **Liquidity Withdrawal:** Spreads widen, and depth vanishes seconds before news. Fills become random.
-   **Structure Irrelevance:** Technical levels (Support/Resistance) mean nothing to an inflation print. The number dictates the price, not the chart.

---

## 2. Invalidation Conditions (Force DISABLE)

The following Event Signatures trigger an immediate **SYSTEM DISABLE**:

### A. The "Pre-Buffer" Lock (Anticipation)
-   **Condition:** Time < T-minus-15 minutes to High Impact Event.
-   **Diagnosis:** Liquidity decay. Smart money pulls bids/offers.
-   **Action:** **LOCK** New Entries. Tighten Stops on existing positions.

### B. The "Impact" Shock (Release)
-   **Condition:** Time = T-0 to T+5 minutes.
-   **Diagnosis:** Chaos. Price discovery is violent.
-   **Action:** **HARD LOCK**. No execution allowed.

### C. The "Whipsaw" Extension (Post-Shock)
-   **Condition:** Price breaks High and Low of the T-1 minute candle within T+2 minutes (Bart Simpson Pattern).
-   **Diagnosis:** Indecision/Stop Hunt.
-   **Action:** **LOCK** until Structure Stabilizes.

---

## 3. Buffer Durations (Mandatory)

| Event Tier | Pre-Lock | Post-Lock | Rationale |
| :--- | :--- | :--- | :--- |
| **Tier 1 (NFP, CPI, FOMC)** | 60 Mins | 30 Mins | Structural Reset needed. |
| **Tier 2 (PMI, Retail Sales)** | 15 Mins | 15 Mins | Liquidity return. |
| **Tier 3 (Bond Auctions)** | 5 Mins | 5 Mins | Spread normalization. |

---

## 4. Enablement Criteria (The Dust Settle)

Strategies are **RE-ENABLED** only when Physics returns to the market:

### A. Spread Normalization
-   **Condition:** Spreads return to < 1.5x of the 20-day Average.
-   **Action:** Liquidity is back.

### B. Structural Anchor
-   **Condition:** A new 5-minute High/Low is established *after* the news candle range is respected significantly.
-   **Action:** Technicals apply again.

---

## 5. Failure Clusters (The "Reaction" Victim)

### The "Straddle" Suicide
-   **Context:** Placing Buy Stop and Sell Stop bracket orders before news.
-   **Mistake:** Assuming unidirectional volatility.
-   **Outcome:** Both stops triggered by spread widening + whipsaw. Double Loss in 1 second.

### The "First Tick" Fade
-   **Context:** Number is bad. Price drops.
-   **Mistake:** Buying the "overshoot" instantly.
-   **Outcome:** The first move is algorithmic. The real move (Institutional Re-alignment) can run for 2 hours. You are stepping in front of a freight train.

### The "Drift" Trap
-   **Context:** T-minus-2 hours to FOMC.
-   **Mistake:** Trading a "Breakout".
-   **Outcome:** Price drifts into the breakout level, triggers you, then dies. Nothing moves for real until the event.
