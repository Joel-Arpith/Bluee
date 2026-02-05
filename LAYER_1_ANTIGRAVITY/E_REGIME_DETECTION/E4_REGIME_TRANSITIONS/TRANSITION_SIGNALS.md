# Regime Transition Signals

## Transition: Range to Trend (Breakout)
**Label:** `TRANSITION_RANGE_TO_TREND`

### Supporting Conditions
- **Break:** Price closes strongly outside the defined range boundaries.
- **Retest:** Price retests the broken boundary (now support/resistance) and holds.
- **Acceptance:** Price starts accepting value at new levels, rather than instantly reverting (Rotational to Directional).
- **Volume:** Increases on the break and hold.

### Confidence Level
- **High:** Clean break + Hold + Continuation.
- **Medium:** Break is messy, but price refuses to return to EQ.
- **Low:** Break lacks displacement (creep).

---

## Transition: Trend to Range (Climax/Exhaustion)
**Label:** `TRANSITION_TREND_TO_RANGE`

### Supporting Conditions
- **Climax:** A final vertical impulsive move (buying/selling climax) followed by a sharp rejection.
- **Structure Break:** Price breaks the most recent higher low (bullish) or lower high (bearish) - CHoCH.
- **Stall:** Price fails to make a new high/low and enters equilibrium.
- **Momentum:** Distinct divergence between price and momentum indicators.

### Confidence Level
- **High:** Strong rejection from a HTF level + Structure shift.
- **Medium:** Trend slows down into a drift (weak trend) before ranging.
- **Low:** Single candle rejection without structural follow-through.

---

## Misclassification Risk
- **Fakeout:** Determining a transition has occurred when it is merely a stop hunt (Range -> Trend fakeout).
- **Complex Pullback:** Mistaking a deep pullback for a trend-to-range transition.
