# Strategy Invalidation: Sudden Volatility Shocks

**Topic:** E2.5 — Sudden Volatility Shocks
**Role:** Strategy_Gatekeeper / Risk_Manager
**Target:** ALL Active Strategies (Immediate Intervention).

---

## 1. Gatekeeper Status

### Default Stance: **HARD STOP (EMERGENCY BRAKE)**
When a **Sudden Volatility Shock** is detected, **ALL** execution logic is **SUSPENDED IMMEDIATELY**. Pending orders must be pulled; active stops must be verified.

### Scope
-   **No "Reaction" Trading:** Trying to trade the shock candle is prohibited.
-   **No "Analysis":** Technical levels are temporarily null and void.
-   **Reality:** The market order book has thinned or evaporated. Price discovery is broken.

---

## 2. Invalidation Conditions (Force DISABLE)

The following conditions automatically trigger a **HARD STOP**:

### A. The "Black Swan" Sigma
-   **Condition:** Current candle range > 5x ATR (Average True Range).
-   **Logic:** This is an outlier event (Fat Tail). Statistical models based on normal distribution are now useless.

### B. The "Gap" Dislocation
-   **Condition:** Price gaps > 0.5% in a single tick (or between closes) during liquid hours.
-   **Logic:** Liquidity Providers have pulled their quotes. The spread is likely massive.

### C. News "Surprise"
-   **Condition:** High Impact News Release *without* scheduled calendar warning (Flash Crash/Breaking News).
-   **Logic:** Information asymmetry is at max. We are the last to know.

---

## 3. Enablement Criteria (The Dust Settles)

The only valid action is **PROTECTION**. Re-engagement logic is **STRICTLY DELAYED**.

### A. The "Cooldown" Timer
-   **Condition:** Minimum 60 Minutes passed since the shock event.
-   **Logic:** Allow algorithms to re-populate the book and spreads to normalize.

### B. Volatility Normalization
-   **Condition:** Candle ranges return to < 2x ATR for at least 3 consecutive closes.
-   **Logic:** Proof that panic has subsided.

---

## 4. Re-enablement Prerequisites (The New Reality)

Trading can resume only after a **RESET**:
1.  **Redraw Levels:** Old support/resistance may be obsolete. Identify the new "Post-Shock" range.
2.  **Bias Reset:** Forget the pre-shock trend. The shock *is* the new fundamental reality.
3.  **Volume Confirmation:** Volume must taper off from the climax peak (V-shape volume profile).

---

## 5. Failure Patterns (The Hero)

### The "Knife Catcher"
-   **Context:** Price drops 100 pips in 1 minute.
-   **Mistake:** "It's oversold! Buying now!"
-   **Outcome:** Price drops another 100 pips in the next minute. Liquidity gaps have no floor.

### The "Arbitrage" Illusion
-   **Context:** Data feed lag.
-   **Mistake:** Thinking you see a price delay between brokers.
-   **Outcome:** Execution slippage eats the profit + 50% of the account.

### The "System" Trust
-   **Context:** Running a mean-reversion bot during a war announcement.
-   **Mistake:** Leaving the bot on because "backtests show it handles volatility".
-   **Outcome:** Margin Call. Backtests rarely include 6-sigma events.
