# Volatility Classification: Sudden Volatility Shocks

> **Context**: E2.5 — Sudden Volatility Shocks
> **Role**: Volatility_Analyst
> **Objective**: Identify market discontinuities characterized by abrupt energy release without preparatory structure.

---

## 1. Observable Shock Signatures
*Recognizing the "Bolt from the Blue."*

### 1.1 The "Gap" Candle
- **Condition**: Price jumps significantly from one tick to the next, often leaving a literal gap or a "virtual gap" (a massive Marubozu with zero volume inside the body).
- **Behavior**: Technical levels are skipped. Limit orders in the path are filled at unfavorable prices (slippage) or skipped entirely.
- **Metric**: **Variance Delta** is infinite (Instant change from State A to State B).

### 1.2 The "Liquidity Vacuum" Whipsaw
- **Condition**: Price flash-crashes and recovers instantly (e.g., Flash Crash behavior).
- **Signature**: A candle with a massive tail (e.g., 100 pips) and a tiny body (e.g., 5 pips).
- **Reality**: There was no "trading" in the tail. Price simply fell until it hit a bid, then returned. It represents **Fragility**, not **Rejection**.

---

## 2. Shock Intensity Tiers
*Grading the discontinuity.*

### 2.1 Tier 1: The News Spike
- **Source**: Scheduled Data release.
- **Behavior**: 2-way expansion destroying local stops.
- **Duration**: < 15 minutes.
- **Aftermath**: Often returns to pre-shock structure.

### 2.2 Tier 2: The Liquidity Break
- **Source**: Large unexpected order or "Fat Finger."
- **Behavior**: One-sided move that ignores correlations.
- **Duration**: 1-4 Hours.
- **Aftermath**: Leaves a "Scar" (Price Vacuum) that the market slowly fills over session.

### 2.3 Tier 3: The Black Swan
- **Source**: Geopolitical/Macro Event.
- **Behavior**: Fundamental repricing. Volatility remains extreme for Days/Weeks.
- **Aftermath**: The old chart structure is irrelevant.

---

## 3. Duration of Shock Influence
*How long does the trauma last?*

### 3.1 The "Half-Life" of Volatility
- **Rule**: Volatility shocks decay exponentially, not linearly.
- **Implication**: The period immediately following a shock is risky because spreads remain wide even if price action slows ("Invisible Volatility").
- **Classification**: **Unstable**. Do not assume "Normal" rules apply until ATR returns to baseline.

---

## 4. Common Misreads: The "Initiation" Trap
*Mistaking a car crash for a race start.*

### 4.1 The "Chase"
- **Misread**: "Price is moving fast; I must get in."
- **Reality**: You are entering at the moment of maximum chaos and maximum cost (Spreads + Slippage).
- **Risk**: Shocks often lack follow-through because they empty the order book. The "Move" is over by the time you see it.

### 4.2 The "Technical Break" Illusion
- **Misread**: "The shock broke the 200-day MA; it's bearish."
- **Reality**: Shocks do not respect moving averages. The break was accidental (vacuum), not technical (intent).
- **Outcome**: Price snaps back above the MA once liquidity returns, trapping the breakdown trader.
