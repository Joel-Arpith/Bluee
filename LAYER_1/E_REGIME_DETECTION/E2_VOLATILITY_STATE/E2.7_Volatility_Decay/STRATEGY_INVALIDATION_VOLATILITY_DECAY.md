# Strategy Invalidation: Volatility Decay

**Topic:** E2.7 — Volatility Decay
**Role:** Strategy_Gatekeeper
**Target:** Volatility Breakout, Trend Continuation, and "Safe" Range Fades.

---

## 1. Gatekeeper Status

### Default Stance: **DISABLE** (Deceptive Calm)
When the market enters a **Volatility Decay** phase (Slow slide into apathy), **ALL** Directional and Breakout strategies are **DISABLED**.

### Scope
-   **No "Safety" Assumption:** Low volatility $\neq$ Safety. It often masks poor liquidity.
-   **No "Drift" Trading:** Trying to scalp the tiny movements is forbidden (Commission/Spread Drag > Profit Potential).
-   **No "Breakout" Anticipation:** Decay phases often end in "False Wakes" before the real move.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **DISABLE** lock:

### A. The "Heartbeat" Flatline
-   **Condition:** ATR drops continuously for > 6 hours without forming a structural coil.
-   **Logic:** This is not compression (energy storage); it is apathy (interest loss). There is no "spring" to release.

### B. Volume Evaporation
-   **Condition:** Volume drops to < 50% of the session average.
-   **Logic:** Smart money has left the building. The remaining flow is retail noise and HFT ping-pong.

### C. The "Spread" Ratio Danger
-   **Condition:** The Bid-Ask Spread > 10% of the average candle body size.
-   **Logic:** Statistical edge is mathematically impossible. A 2-pip spread on a 5-pip candle requires 40% immediate profit just to break even.

---

## 3. Enablement Criteria (The Wake Up)

The only valid action is **WAIT**. Strategies are **RE-ENABLED** only upon confirmed **Re-Engagement**:

### A. Volatility Injection
-   **Condition:** A single candle range exceeds the previous 10-candle average range.
-   **Confirmation:** Must be backed by a Volume Spike (Participation verification).

### B. Structure Formation
-   **Condition:** Price transitions from "Drift" to "Structure" (e.g., defines a clear Support line).
-   **Logic:** Buyers/Sellers are stepping in to defend levels, indicating intent.

---

## 4. Re-enablement Prerequisites (Post-Decay)

To resume trading:
1.  **Ignore the First Spike:** The first move out of decay is often a "Liquidity Puke" (random stop hunt).
2.  **Wait for Flow:** Look for a sequence of 3 consecutive candles in the same direction (Momentum returns).
3.  **Check Time:** Is this a session open? (Valid). Is it 2 PM on a Friday? (Invalid - Stay deactivated).

---

## 5. Failure Patterns (The Boredom Killer)

### The "Lunch" Scalp
-   **Context:** 12:30 PM NY Session. Volatility Decay.
-   **Mistake:** "I can scrape 3 pips here."
-   **Outcome:** Trade sits open for 2 hours. Swap fees accumulate. Mental capital drains. Eventually stops out on a random tick.

### The "Coil" Misread
-   **Context:** Decay (Drift) vs. Compression (Coil).
-   **Mistake:** Treating Decay like a Symmetrical Triangle.
-   **Outcome:** Buying the "breakout" of the drift channel. Price immediately falls back asleep. There was no pressure to release.

### The "Safe" Range
-   **Context:** Slow decay.
-   **Mistake:** Selling highs/Buying lows because "it's stable".
-   **Outcome:** One random large order sweeps the book because liquidity is thin. "Safe" market gaps 20 pips against you instantly.
