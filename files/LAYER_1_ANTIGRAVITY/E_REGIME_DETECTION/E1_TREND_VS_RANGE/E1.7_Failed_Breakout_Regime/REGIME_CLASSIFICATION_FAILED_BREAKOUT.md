# Regime Classification: Failed Breakout Regime

**Regime Label:** `TRAP_FAILED_BREAKOUT`

## Objective
To identify market conditions where price violates a defined structural boundary (Support/Resistance or Range Edge) but fails to sustain the move, resulting in a rapid return to the previous value area. This classification separates "traps" (fakeouts) from genuine regime transitions.

## Observable Failed Breakout Conditions

### 1. Rapid Re-Entry into Prior Structure
- **Condition:** Price closes outside the boundary but immediately reverses and closes back inside within 1-2 candles.
- **Detail:** The "Breakout Candle" is often the "High/Low of the Day".
- **Significance:** The breakout found liquidity (stops), not acceptance. The auction was rejected at the new price.

### 2. Lack of Structural Expansion
- **Condition:** A boundary is breached, but no new structural legs (HL/HH) form outside the boundary.
- **Detail:** Price makes a "pole" (straight shot) out and a "pole" back in, without flagging or building base.
- **Significance:** No new participants are defending the new level.

### 3. Overlap Persistence
- **Condition:** Even if price lingers outside the level, the candles remain overlapped and range-bound (Micro-Range outside Macro-Range).
- **Detail:** Momentum dies instantly upon crossing the line.
- **Significance:** The market is unsure; hesitation at a breakout point usually resolves against the breakout.

### 4. Volume Climax without Follow-Through
- **Condition:** High volume on the breakout candle, but the *next* candle has zero follow-through or is a reversal.
- **Significance:** This indicates absorption (Selling into the buying breakout).

## Differentiation: Probe vs. Transition

- **Probe (Failed Break):** Price tests the water (liquidity grab) and retreats. It validates the strength of the *old* regime boundaries.
- **Transition (Successful Break):** Price breaks, holds, and *uses* the broken level as a launchpad for the next leg (Support becomes Resistance).

## Early Invalidation Signals

1.  **Immediate Engulfing:** The breakout candle is immediately engulfed by the subsequent reversal candle.
2.  **Wick Rejection:** The candle pushes out but closes back inside, leaving only a long wick (Pinbar) outside the structure.
3.  **Divergence:** The breakout makes a new high in price but a lower high in momentum, signaling exhaustion at the exact moment of the break.

## Misclassification Risk
- **The "Retest" Confusion:** Mistaking a failure (re-entry deep into range) for a "deep retest" of the breakout level.
    - *Rule:* A successful retest usually holds the *edge* of the broken structure. A failure travels *through* it to the other side.
