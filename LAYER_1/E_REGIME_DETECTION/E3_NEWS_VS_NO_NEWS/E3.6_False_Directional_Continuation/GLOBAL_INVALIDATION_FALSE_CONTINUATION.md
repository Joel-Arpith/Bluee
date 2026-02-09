# Global Invalidation: False Directional Continuation (Post-News)

**Topic:** E3.6 — False Directional Continuation after News
**Role:** Strategy_Gatekeeper / Trap_Detector
**Target:** GLOBAL SYSTEM DISABLE (The "Sucker's Rally").

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (Trap Detection)**
When an immediate post-news move fails to hold its extension (Validation Failure), **ALL** Momentum and Continuation Strategies are **DISABLED**.

### Philosophy
-   **The "Head-Fake":** Algo 1 drives price up to trigger Stops. Algo 2 sells into that liquidity. The result is a false continuance.
-   **One-Way Door:** True trend moves do not look back. If price looks back (deep retracement), it's not a trend; it's a trap.
-   **Volume Lie:** High volume on a breakout that instantly retraces is not "Support"; it is "Distribution".

---

## 2. Invalidation Conditions (Force DISABLE)

The following signatures confirm a False Continuation. Immediate **DISABLE** required:

### A. The "U-Turn" Breakout
-   **Condition:** Price breaks the "News High" but *immediately* closes back inside the range on the next candle.
-   **Diagnosis:** Failed Breakout / Bull Trap.
-   **Action:** **LOCK** Buy Logic. Enable Sell Logic *only* if the News Low is subsequently broken.

### B. Momentum Divergence (The "Engine Stalls")
-   **Condition:** Price makes a new High, but RSI/Momentum indicator makes a lower High (within 30 mins of news).
-   **Diagnosis:** Exhaustion. The second push lacked participation.
-   **Action:** **LOCK** Continuation Logic.

### C. The "Wick" Rejection (Extension Failure)
-   **Condition:** The "Continuation Candle" leaves a wick > 60% of its total range (Shooting Star / Inverted Hammer).
-   **Diagnosis:** Aggressive Selling at the new high.
-   **Action:** **LOCK**. The path of least resistance has flipped.

---

## 3. Enablement Criteria (The Reset)

Strategies are **RE-ENABLED** only when the False Signal is fully purged:

### A. The "Trap" Clearing
-   **Condition:** Price breaks the *Opposite* side of the News Range (e.g., False Breakout Up -> Reversal Down -> Breaks Low).
-   **Action:** Enable Reversal Strategies. The trapped traders are now fuel for the move down.

### B. Consolidation Reset
-   **Condition:** Price enters a tight range for > 2 hours (clearing the short-term volatility).
-   **Action:** Treat as a new "No-News" regime (Standard Logic).

---

## 4. Failure Clusters (The "FOMO" Victim)

### The "Breakout" Add-On
-   **Context:** News Candle was Green. Candle 2 breaks the high.
-   **Mistake:** Adding to the position on the break.
-   **Outcome:** Candle 2 reverses instantly (U-Turn). The trade goes from "Winner" to "Loser" in seconds.

### The "Pullback" Buy
-   **Context:** False Continuation Up -> Drop.
-   **Mistake:** Buying the "Pullback" to the EMA.
-   **Outcome:** It's not a pullback; it's a trend reversal. The False Breakout confirmed the Top. Buying here is catching a falling knife.

### The "Validation" Bias
-   **Context:** News was bullish.
-   **Mistake:** Ignoring the bearish price action because "It should go up".
-   **Outcome:** Fundamental bias blinds the trader to the Technical Reality (Liquidity Exit).
