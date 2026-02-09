# Global Invalidation: Scheduled News Distortion

**Topic:** E3.2 — Scheduled News Distortion
**Role:** Strategy_Gatekeeper / Event_Risk_Manager
**Target:** GLOBAL SYSTEM DISABLE (Event Window).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (Event Window)**
When approaching a **Scheduled High-Impact Data Release** (Check Economic Calendar), **ALL** Structural, Trend, and Mean-Reversion strategies are **DISABLED**.

### Philosophy
-   **Gamble vs. Edge:** Trading *before* news is gambling on the number. Trading *during* news is gambling on liquidity.
-   **Technical Irrelevance:** Technical levels (Support/Resistance) are dissolved by the news shock. They do not exist until the dust settles.
-   **Latency Risk:** Retail execution speed is slower than the spread expansion. You are the liquidity for the institutions.

---

## 2. Invalidation Conditions (Force DISABLE)

The following time-based and structural conditions trigger a **HARD LOCK**:

### A. T-Minus 60 Minutes (Structural Decay)
-   **Condition:** 60 minutes before High-Impact News (NFP, CPI, FOMC, Rate Decision).
-   **Diagnosis:** Pre-news drifts ("Pricing In") often fake direction.
-   **Action:** **DISABLE** New Entries. Tighten stops on existing swing positions.

### B. T-Minus 5 Minutes (Liquidity Vacuum)
-   **Condition:** 5 minutes before release.
-   **Diagnosis:** Market Makers pull liquidity. Spreads widen 5x-10x.
-   **Action:** **HARD LOCK**. Cancel ALL pending orders immediately to prevent slippage fills.

### C. The "Inside Bar" Trap
-   **Condition:** Price forms a tight coil immediately prior to news.
-   **Diagnosis:** Storing energy for a violent, bi-directional whip.
-   **Action:** **DISABLE** Breakout Logic. Ensure no stop orders are bracketing this range.

---

## 3. Enablement Criteria (The Aftermath)

Strategies are **RE-ENABLED** only when the "news" becomes "structure":

### A. T-Plus 15 Minutes (Volatility Assessment)
-   **Condition:** Minimum 15 minutes post-release.
-   **Check:** Has the 1-minute candle range returned to < 2x Average?
-   **Action:** If Yes, assess Structure. If No (Continued Shock), maintain Lock.

### B. Structural Acceptance (The "Real" Move)
-   **Condition:** Price breaks the "News Candle" High/Low and holds for > 5 minutes.
-   **Logic:** The initial knee-jerk moves are often faded. Sustained acceptance outside the shock range indicates the true institutional bias.

---

## 4. Failure Clusters (The News Victim)

### The "Prediction" Gamble
-   **Context:** "Analyst expects lower CPI."
-   **Mistake:** Shorting before the number.
-   **Outcome:** Number comes in lower, but price rallies anyway ("Sell the Rumor, Buy the Fact"). Fundamental logic often defies retail intuition.

### The "Straddle" Suicide
-   **Context:** Placing Buy Stop and Sell Stop orders around price pre-news.
-   **Mistake:** Hoping to catch the breakout in either direction.
-   **Outcome:** Slippage fills the Buy at the Top, price reverses, slippage fills the Sell at the Bottom. You are now hedged at a massive loss.

### The "Fading the First Tick"
-   **Context:** Algos spike price up.
-   **Mistake:** Selling immediately because "it moved too much".
-   **Outcome:** It was just the first leg of a 100-pip run. Volatility expansion has no mean reversion until exhaustion.
