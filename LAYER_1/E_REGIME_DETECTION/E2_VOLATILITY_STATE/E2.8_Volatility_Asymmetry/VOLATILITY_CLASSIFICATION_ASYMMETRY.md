# Volatility Classification: Volatility Asymmetry (Up vs Down)

> **Context**: E2.8 — Volatility Asymmetry
> **Role**: Volatility_Analyst
> **Objective**: Identify market conditions where the energy profile is fundamentally lopsided, creating specific risks for symmetric strategies.

---

## 1. Observable Asymmetry Signatures
*Recognizing the Lopsided Market.*

### 1.1 The "Staircase vs Elevator" Effect
- **Condition**: 
  - **Bullish Skew**: Price grinds up slowly (Low Volatility) but crashes down explicitly (High Volatility). 
  - **Bearish Skew**: Price crashes down (High Volatility) and rallies aggressively (High Volatility) but fails to hold.
- **Metric**: **Volatility Ratio (Up/Down)**. E.g., Average Green Candle = 10 pips; Average Red Candle = 30 pips. Ratio = 0.33.
- **Reality**: The market is "Long" but "Nervous." It takes little effort to buy, but massive effort to absorb the panic selling.

### 1.2 One-Way Expansion
- **Condition**: Volatility expands *only* in the direction of the trend.
- **Behavior**: With-trend candles are 2x-3x ATR. Counter-trend candles are <0.5 ATR.
- **Significance**: Total dominance. The counter-party has ceased to defend/attack aggressively. They are only providing passive liquidity.

---

## 2. Degree of Asymmetry
*Grading the Skew.*

### 2.1 Mild Skew (Tradable Bias)
- **Ratio**: ~1.5:1.
- **Implication**: Pullbacks exist but are shallow.
- **Strategy Risk**: Counter-trend trades require perfect timing; with-trend allows sloppy timing.

### 2.2 Strong Skew (Dominance)
- **Ratio**: >2:1.
- **Implication**: Counter-trend moves are just "Pause" candles (Inside Bars), not retracements.
- **Strategy Risk**: Fading this market is suicide. There is no "Reversion" until the skew breaks.

### 2.3 Extreme Skew (Liquidation)
- **Ratio**: >5:1 (e.g., Flash Crash or Parabolic Blow-off).
- **Implication**: Market function is breaking down. Order book on one side is empty.
- **Action**: Do not touch. Technical analysis is invalid.

---

## 3. Common Misreads: The "Confirmation" Trap
*Mistaking skew for signal.*

### 3.1 The "Exhaustion" Misread
- **Misread**: "The up-candles are huge; buyers are exhausting themselves."
- **Reality**: In a Skewed Volatility regime, huge candles are the **Norm**, not the exception. They signal "Ease of Movement," not "Effort."
- **Trap**: Shorting the first big green candle in a Bull Vol skew.

### 3.2 The "Correction" Illusion
- **Misread**: "Price is dropping fast (High Vol); the trend is changing."
- **Reality**: In a "Staircase UP, Elevator DOWN" skew, the drop is just a **Liquidity Reset**. It cleans the leverage, resets the RSI, and allows the slow grind to resume.
- **Trap**: Selling the breakdown of the "Staircase," only to watch the "Elevator" floor hold and the grind restart.
