# Global Invalidation: Transition-Period Invalidation

**Topic:** E5.4 — Transition-Period Invalidation
**Role:** Strategy_Gatekeeper / Flux_Controller
**Target:** GLOBAL SYSTEM DISABLE (State of Flux).

---

## 1. Gatekeeper Status

### Default Stance: **HARD DISABLE (Flux State)**
When the market is identified as being "In Transition" (Moving between defined Regimes), **ALL** Strategy Logic is **DISABLED**.

### Philosophy
-   **The "No-Man's Land":** Strategies are binary; they work in Regime A or Regime B. The space *between* A and B is undefined.
-   **Lag Kills:** Transitions are by definition volatile and deceptive. Using yesterday's logic on today's transition is the primary cause of drawdown.
-   **Patience is Profit:** Money is not made during the change; it is made after the change is accepted.

---

## 2. Invalidation Conditions (Force DISABLE)

The following Transition Signatures trigger an immediate **SYSTEM DISABLE**:

### A. The "Conflict" Zone
-   **Condition:** Trend Indicators (e.g., MA Cross) say "UP" but Volatility Indicators (e.g., Bollinger Squeeze) say "Contracting".
-   **Diagnosis:** Signal Contradiction. The market hasn't decided yet.
-   **Action:** **LOCK**. Wait for alignment.

### B. The "Range Expansion" (Broadening)
-   **Condition:** Price breaks High, then breaks Low, on expanding volume.
-   **Diagnosis:** Structure Search. The market is violently searching for value limits.
-   **Action:** **LOCK**. There is no edge in a broadening formation.

### C. The "Indecision" Cluster
-   **Condition:** 5+ Candles in a row with Body size < 20% of Range (Dojis).
-   **Diagnosis:** Equilibrium. Potential energy is building, but direction is unknown.
-   **Action:** **LOCK**. Betting on the breakout direction is gambling (50/50).

---

## 3. Transition Tolerances

| Transition Type | Max Duration | Invalidation Action |
| :--- | :--- | :--- |
| **Trend -> Range** | 6 Hours | If no Range defined > 6H, flag as "Drift". |
| **Range -> Trend** | 2 Hours | If no Trend accepted > 2H, flag as "Fakeout". |
| **Vol Shock** | 30 Mins | If no Stability > 30M, flag as "Crisis". |

---

## 4. Enablement Criteria (The Resolution)

Strategies are **RE-ENABLED** only when the Transition is **RESOLVED**:

### A. Regime Acceptance
-   **Condition:** A new Regime Tag is officially applied (e.g., "Confirmed Uptrend").
-   **Action:** Load "Uptrend" Strategy Profile.

### B. Volatility Stabilization
-   **Condition:** ATR slope flattens (Change < 5% per hour).
-   **Action:** Risk Models can now accurately price stops.

---

## 5. Failure Clusters (The "Early" Bird)

### The "Prediction" Trade
-   **Context:** "It looks like it's transitioning to a Bull Trend."
-   **Mistake:** Buying before new Highs are confirmed.
-   **Outcome:** The "Transition" was actually a Bear Flag. Price collapses.

### The "Impatience" Scalp
-   **Context:** Market is chopping during transition.
-   **Mistake:** "I'll just scalp the noise."
-   **Outcome:** Spread costs and random wicks destroy the PnL.

### The "Old Regime" Hangover
-   **Context:** Trend is ending.
-   **Mistake:** "Buying the dip" one last time.
-   **Outcome:** The dip keeps dipping. You just bought the start of the Reversal.
