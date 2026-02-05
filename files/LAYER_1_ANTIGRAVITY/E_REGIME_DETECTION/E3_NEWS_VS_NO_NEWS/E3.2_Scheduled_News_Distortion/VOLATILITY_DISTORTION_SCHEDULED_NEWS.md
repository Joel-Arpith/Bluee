# Volatility Behavior: Scheduled News Distortion

> **Context**: E3.2 — Scheduled News Distortion
> **Role**: Volatility_Analyst
> **Objective**: Identify the artificial distortion of volatility metrics caused by scheduled event risk, distinguishing "Event Noise" from "Market Flow."

---

## 1. The Pre-Release Compression (The Hush)
*The artificial suppression of energy.*

### 1.1 The "Event Shadow"
- **Condition**: Volatility collapses to < 0.5 ATR in the 1-2 hours preceding a high-tier release (e.g., NFP, CPI).
- **Behavior**: Price enters a tight range. Volume drops. The order book thins out.
- **Distortion**: This is not "Stability" or "Agreement." It is **Fear**. Participants are removing liquidity to avoid the event risk.
- **Risk**: Trading technical patterns inside this compression is a gamble. The "breakout" will be random and violent.

---

## 2. Instantaneous Expansion (The Shock)
*The discontinuity of price.*

### 2.1 The "Gap" Execution
- **Condition**: At T=0 (News Release), price jumps from Price A to Price B without trading in between.
- **Volatility Signature**: Infinite Variance. A single tick moves price 20-50 pips.
- **Distortion**: Technical levels between A and B are ignored. Stops located there are filled at B (Slippage).
- **Reality**: Volatility here is **Structural Failure**. The matching engine cannot pairs buyers and sellers fast enough.

### 2.2 Asymmetric Volatility Response
- **Condition**: Price spikes 50 pips up, then 70 pips down in the same minute.
- **Behavior**: "Whipsaw" or "Liquidity Clearing."
- **Meaning**: The initial move is often just hitting the nearest pocket of liquidity (Stops), regardless of the news direction.

---

## 3. Post-Release Decay (The Aftershocks)
*When is it safe to swim?*

### 3.1 Irregular Decay Profile
- **Standard Decay**: Smooth exponential drop in range.
- **Event Decay**: Jagged. High Vol -> Low Vol -> Sudden High Vol ("Echo Spikes").
- **Danger Zone**: The first 15-30 minutes post-news are statistically unreliable. Volatility has not "settled" into a readable flow. structure is fluid.

### 3.2 The "Fake-Out" Extension
- **Condition**: High volatility continues in the direction of the initial spike for 5-10 mins, then reverses 100%.
- **Diagnosis**: The volatility was driven by "Stop Runs" (Forced Liquidity), not "Value Repricing." Once stops are cleared, the move dies.

---

## 4. Failure Patterns: Misreading Distortion
*Common errors during event windows.*

### 4.1 The "Reactive Entry"
- **Focus**: Buying the first big green candle.
- **error**: Ignoring that spreads are 10x normal width.
- **Result**: You enter at the top of the wick. Even if price goes up, you are underwater due to the "Volatility Tax" (Spread/Slippage).

### 4.2 The "Technical Hold"
- **Focus**: Holding a trade through news because "Support is strong."
- **Error**: Volatility shocks erase support.
- **Result**: Support is breached by a wick, stop is triggered, and price reclaims the level 1 minute later. The level held, but you didn't.
