# Trend Identification

## Regime: Strong Trend (Impulsive)
**Label:** `TREND_STRONG_IMPULSIVE`

### Supporting Conditions
- **Structure:** Clear sequence of Higher Highs/Higher Lows (Bullish) or Lower Lows/Lower Highs (Bearish) with minimal overlap between legs.
- **Displacement:** Candles show large bodies, closing near highs/lows, indicating strong directional conviction.
- **Pullbacks:** Shallow retracements (typically < 38.2% or < 50% of the impulse leg).
- **Consolidation:** Brief pauses (flags/pennants) rather than protracted ranges.
- **Velocity:** Price moves away from equilibrium rapidly; time spent at specific price levels is low.

### Confidence Level
- **High:** When all conditions align across multiple timeframes (e.g., M15 and H1).
- **Medium:** Strong displacement but deep pullbacks.
- **Low:** Impulsive moves lacking structural continuity (possible stop hunts).

---

## Regime: Weak Trend (Grinding / Channelling)
**Label:** `TREND_WEAK_GRINDING`

### Supporting Conditions
- **Structure:** Technically making HH/HL or LL/LH, but with deep overlap between swings.
- **Displacement:** Small candle bodies, frequent wicks/rejections against the trend direction.
- **Pullbacks:** Deep retracements (often testing the origin of the previous move).
- **Momentum:** Divergence often present; price "drifts" rather than "runs".
- **Boundaries:** Price action is contained within a clear parallel channel.

### Confidence Level
- **High:** Clear channel boundaries respected with multiple touches.
- **Medium:** Directional bias exists, but channel boundaries are messy or frequently pierced.
- **Low:** "Trend" is barely distinguishable from a broad range; 50/50 probability of reversal.

---

## Misclassification Risk
- **Fakeout/Trap:** A strong impulsive move that immediately reverses (e.g., stop run) can be misclassified as a `TREND_STRONG_IMPULSIVE` start.
- **Range Extension:** A range expansion can look like a trend initiation but fail back into the range.
