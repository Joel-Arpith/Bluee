# Global Invalidation: Data Sufficiency Failure

**Topic:** E5.8 — Data Sufficiency Failure (Global Invalidation)
**Role:** Strategy_Gatekeeper / Data_Officer
**Target:** GLOBAL SYSTEM DISABLE (Blind Flight).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (Blind Flight)**
When the **Market Data Feed** is compromised, incomplete, or statistically insufficient to generate a valid signal, the **ENTIRE SYSTEM** is locked.

### Philosophy
-   **No Data = No Signal:** A signal generated from bad data is a hallucination.
-   **Gaps are Cliffs:** Missing data points (gaps) destroy Technical Analysis (Moving Averages, RSI). You cannot average what isn't there.
-   **Don't Guess:** If the data is missing, we do not interpolate. We stop.

---

## 2. Invalidation Conditions (Force DISABLE)

The following Data Failure Signatures trigger an immediate **SYSTEM DISABLE**:

### A. The "Frozen" Quote
-   **Condition:** Bid/Ask prices do not update for > 5 seconds (Forex/Crypto) or > 60 seconds (Stocks).
-   **Diagnosis:** Feed Latency / Disconnect.
-   **Action:** **HARD LOCK**. Trading on stale prices guarantees slippage/rejection.

### B. The "Gap" Distortion (Math Failure)
-   **Condition:** A price gap > 3x ATR occurs between consecutive candles (e.g., Weekend Gap or Data Glitch).
-   **Diagnosis:** Indicator Corruption. All MAs and Oscillators are now skewed by the jump.
-   **Action:** **LOCK** until Indicators normalize (N periods passed).

### C. The "History" Void
-   **Condition:** Algorithm requires 200 bars for calculation but only 50 are available (Fresh Symbol / Download Error).
-   **Diagnosis:** Insufficient Sample Size.
-   **Action:** **LOCK**. Cannot calculate edge on thin air.

---

## 3. Cooldown Requirements

| Failure Type | Cooldown Duration | Rationale |
| :--- | :--- | :--- |
| **Feed Freeze** | 30 Seconds post-recovery | Ensure stability before execution. |
| **Data Gap** | Indicator Period Length (e.g., 20 bars) | Wait for "math" to cycle out the bad data. |
| **History Void** | Until Download Complete | No provisional trading. |

---

## 4. Enablement Criteria (The Green Light)

Strategies are **RE-ENABLED** only when Data Integrity is Verified:

### A. The "Heartbeat" Check
-   **Condition:** Feed tick latency < 200ms for 60 consecutive seconds.
-   **Action:** Connection is Stable.

### B. The "Fill" Audit
-   **Condition:** Back-fill complete. No gaps > 1 ATR in the Lookback Period.
-   **Action:** Technical Analysis is valid.

---

## 5. Failure Clusters (The "Assume" Trap)

### The "Glitch" Trade
-   **Context:** A bad tick spikes price up 1000 pips then back down.
-   **Mistake:** Limit Sell order triggers on the bad tick.
-   **Outcome:** Broker deletes the trade later, or worse, you get filled and the position is underwater instantly. Never trade a glitch.

### The "Reconnect" Rush
-   **Context:** Internet disconnects for 5 mins. Reconnects.
-   **Mistake:** Strategy instantly enters a trade based on the "Gap" formed during disconnect.
-   **Outcome:** The gap was just missing data, not market movement. Logic fails.

### The "Thin" Chart
-   **Context:** Trading a new IPO or illiquid pair.
-   **Mistake:** "It looks like a trend." (On 10 bars of data).
-   **Outcome:** No statistical significance. You are gambling on noise.
