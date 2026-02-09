# Global Disable Conditions (System Blindness)

**Regime Label:** `INVALIDATION_SYSTEM_BLINDNESS_OVERRIDE`

## Objective
To identify the catastrophic failure state where the market triggers multiple, stacked "Do Not Trade" (Global Disable) signals, but the trader actively overrides the safety protocol because of "Narrative Persistence" or "Bias Locking."

## Blindness Patterns Enabling Override

### 1. Narrative Persistence (The Thesis Bunker)
- **Disable Signal:** "Vol < 5th %tile" + "News Pending" + "Conflicting Trends." (Clear Code Red).
- **Override:** "But the Weekly chart is bullish, and I *know* funds have to buy this dip."
- **Mechanism:** The Narrative is increasingly valued *more* as the data contradicts it. The trader retreats into the "Thesis Bunker," ignoring the tactical reality that the environment is un-tradable.

### 2. The "One Signal" Bias (Desperation Filter)
- **Disable Signal:** 4 out of 5 metrics say "Stay Out" (e.g., Low Vol, High Cost, Choppy Delta, News Risk).
- **Override:** "But RSI is oversold! That's my signal!"
- **Mechanism:** The trader effectively "shops" for the one metric that allows them to trade, filtering out the overwhelming consensus of the system to Stop.

### 3. Escalation After Warnings (The "Doubling Down")
- **Disable Signal:** Strategy takes 2 losses in 10 minutes (Time Invalidation).
- **Override:** "The strategy is fine; I just timed it wrong. I'm increasing size to catch the turn."
- **Mechanism:** The warnings from the PnL are reinterpreted as "Execution Errors" rather than "Regime Invalidations."

## Time Windows of Maximum Blindness risk

| Context Window | Override Source | Risk Factor |
| :--- | :--- | :--- |
| **All-Day Chop** | "Need Action" | Overriding "Low Volatility" logic |
| **Blow-Off Tops** | "Top Calling" | Overriding "Strong Trend" logic |
| **Post-Crash** | "Value Investing" | Overriding "Falling Knife" logic |

## Suppressed Invalidation Signals

- **"Spread Width > Target":** Ignored because "The move is big enough to cover it." The cost of doing business is disregarded.
- **"Correlations Broken":** Ignored because "This asset is decoupling." The breakdown of inter-market logic is spun as a positive trait.

## Time-to-Catastrophe Sequences

- **Sequence:** The "Boiling Frog".
    1.  **Warning:** Volatility drops (Ignored).
    2.  **Warning:** Spreads widen (Ignored).
    3.  **Warning:** First loss on chop (Rationalized).
    4.  **Catastrophe:** "Fat Finger" or "News Spike" sweeps the account because exposure was maintained in a Zone of Death.
