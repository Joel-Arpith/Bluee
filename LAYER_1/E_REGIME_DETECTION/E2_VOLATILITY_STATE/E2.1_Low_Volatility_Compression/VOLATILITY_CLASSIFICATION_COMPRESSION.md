# Volatility Classification: Low-Volatility Compression

> **Context**: E2.1 — Low-Volatility Compression
> **Role**: Volatility_Analyst
> **Objective**: Identify conditions where volatility suppression dominates and constrains price, regardless of structural intent.

---

## 1. Observable Compression Conditions
*Defining the "Suffocated" market state.*

### 1.1 The "Barbed Wire" Signature
- **Condition**: Overlapping true range. The high of the current bar barely exceeds the high of the previous bar, and the low is contained or slightly lower.
- **Metric**: **Displacement Ratio** is near zero. (Total Distance Traveled / Total Range Volume) < 0.1.
- **Visual**: A dense block of price action where 5-10 candles fit inside the range of one normal candle.
- **Reality**: Total suppression. No party is willing to pay up (offer) or hit the bid (sell).

### 1.2 Failed Expansion Attempts (The Turtle Head)
- **Condition**: Price briefly pokes above the compression block (suppression lid).
- **Reaction**: Immediate lack of follow-through. The breakout candle closes back inside the block or the next candle reverses it fully.
- **Significance**: The market is not "breaking out"; it is "checking for interest" and finding none.

---

## 2. Duration and Persistence
*How long the suppression lasts.*

### 2.1 The "Volatility Coma"
- **Threshold**: Volatility remains < 0.5x ATR for an extended period (e.g., >4 hours in a session).
- **Persistence**: Once established, this state tends to persist until an exogenous shock (News/Open) forces a change.
- **Rule**: "An object at rest stays at rest." Do not anticipate the wake-up; wait for it.

### 2.2 Time-of-Day Context (Dead Zones)
- **High Probability**: Asian Lunch, Late US Session (post-16:00 ET).
- **Characteristic**: Volatility suppression here is structural, not technical. It is a lack of humans, not a coiling of energy.

---

## 3. Common Misreads: The "Coiling" Trap
*Mistaking death for potential life.*

### 3.1 The "Triangle" Bias
- **Misread**: "It's making a symmetrical triangle; it's coiling for a massive move."
- **Reality**: It's just getting duller. The range is shrinking because interest is dying, not because energy is building for a directional explosion.
- **Outcome**: The "Breakout" is often a fake-out into a slightly wider range (The Accordion), stopping out anticipation traders on both sides.

### 3.2 The "Flag" Illusion
- **Misread**: "Tight compression after a move is a Bull Flag."
- **Reality**: Sometimes it is just **Acceptance**. The move happened, and now the market is happy to sleep there.
- **Risk**: Buying the "Flag" leads to time-decay losses (Theta) or getting shaken out by random noise spikes that don't result in trend continuation.
