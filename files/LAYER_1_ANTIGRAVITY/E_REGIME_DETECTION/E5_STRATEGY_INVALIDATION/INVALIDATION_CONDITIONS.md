# Strategy Invalidation Conditions

## Invalidation: Trend Strategies in Range Regime
**Label:** `INVALID_TREND_FOLLOWING`

### Supporting Conditions
- **Regime:** `RANGE_DEFINED_BOUNDARIES` or `RANGE_UNDEFINED_CHOP`
- **Failure Mode:** Buying breakouts at resistance or selling breakdowns at support.
- **Outcome:** Immediate reversal after entry; stop loss hit during "whipsaw".
- **Signal:** Moving averages crossover frequently (false signals).

## Invalidation: Reversion Strategies in Trend Regime
**Label:** `INVALID_MEAN_REVERSION`

### Supporting Conditions
- **Regime:** `TREND_STRONG_IMPULSIVE`
- **Failure Mode:** Selling overbought conditions or buying oversold conditions against the strong trend.
- **Outcome:** Price ignores oscillators; "overbought" becomes "more overbought".
- **Signal:** Fading a breakout that has real displacement.

## Invalidation: Structural Strategies in Low Volatility
**Label:** `INVALID_STRUCTURE_TRADING`

### Supporting Conditions
- **Regime:** `VOLATILITY_COMPRESSION` or Dead Hours (e.g., late Friday).
- **Failure Mode:** Expecting BOS/CHoCH to have follow-through.
- **Outcome:** Structure breaks are shallow and lack momentum; price drifts aimlessly.

---

## Misclassification Risk
- **Premature Activation:** Using trend strategies before the range is confirmed broken.
- **Lag:** Failing to disable reversion strategies until the trend is already obvious (and capital is lost).
