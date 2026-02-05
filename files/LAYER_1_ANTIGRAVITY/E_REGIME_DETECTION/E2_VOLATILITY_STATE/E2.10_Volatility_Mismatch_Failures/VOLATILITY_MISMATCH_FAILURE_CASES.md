# Volatility Mismatch: Strategy Failure Cases

> **Context**: E2.10 — Strategy Failure under Volatility Mismatch
> **Role**: Volatility_Analyst
> **Objective**: Document specific failure modes where valid strategies collapse because they are applied in an incompatible volatility regime.

---

## 1. The "Tight Stop" in Expansion Regime
- **Failure**: Stopped out of a correct directional move immediately after entry.
- **Volatility State**: **High-Volatility Expansion** (ATR > 2x Baseline).
- **Assumption Violated**: "Price moves efficiently; a tight stop protects me."
- **Why it failed**: In Expansion, "Noise" range > "Standard" Stop distance. The market *must* swing widely to find liquidity.
- **Ignored Signal**: Candle bodies were overlapping significantly despite high range (The Thrasher).

## 2. The "Breakout" in Compression Regime
- **Failure**: Buying a high break that immediately reverses 100%.
- **Volatility State**: **Low-Volatility Compression** (<0.5 ATR).
- **Assumption Violated**: "Expansion signals trend start."
- **Why it failed**: Compression seeks **Release** (liquidity hunt), not **Displacement** (value shift). The break was just probing for stops to fuel a return to the mean.
- **Ignored Signal**: The breakout candle had no follow-through volume or immediately printed a top wick.

## 3. The "Technical Level" in Shock Regime
- **Failure**: Buying support during a crash, only to see price gap through it.
- **Volatility State**: **Sudden Volatility Shock** (Discontinuity).
- **Assumption Violated**: "Structure holds price."
- **Why it failed**: Shocks create **Liquidity Vacuums**. Structure requires *participation* to hold. In a shock, participants pull orders. Support doesn't exist.
- **Ignored Signal**: Spreads widened massively before price even reached the level (Invisible Instability).

## 4. The "Legacy" Stop in Drift Regime
- **Failure**: Repeatedly stopped out by "just one pip" on swing trades.
- **Volatility State**: **Rising Drift** (Baseline Creep).
- **Assumption Violated**: "My 20-pip stop has worked for 6 months."
- **Why it failed**: The baseline "Noise" floor drifted from 15 pips to 25 pips. The strategy didn't adapt to the new volatility floor.
- **Ignored Signal**: Average daily range had been climbing 5% per day for two weeks (The Boiling Frog).
