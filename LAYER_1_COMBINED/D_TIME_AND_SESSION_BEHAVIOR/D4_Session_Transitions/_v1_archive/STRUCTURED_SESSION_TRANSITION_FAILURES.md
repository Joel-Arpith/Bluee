# STRUCTURED SESSION TRANSITION FAILURES

> **Role:** D_STRUCTURER
> **Topic:** TIME_AND_SESSION_BEHAVIOR
> **Focus:** Session Transitions (D4)

## 1. Handoff & Continuity Traps
*Failures caused by assuming seamless cooperation between sessions.*

- **Condition:** Expecting London trend to continue seamlessly into NY Open.
    - **Context:** [HANDOFF_REJECTION] NY participants often view London prices as "wholesale" opportunity for reversal.
    - **Outcome:** "Relay Failure"; NY reverses the entire London move instead of continuing it.
    - **Tags:** `[HANDOFF_FAIL]`, `[NY_REVERSAL]`, `[TREND_REJECTION]`

- **Condition:** Entry on Frankfurt (Pre-London) breakout.
    - **Context:** [PRE_MARKET_BLUFF] Early moves often serve as liquidity generation for the "true" open.
    - **Outcome:** London Open reverses the Frankfurt move to fuel the real session drive.
    - **Tags:** `[FRANKFURT_FAKE]`, `[PRE_OPEN_LIQUIDITY]`

- **Condition:** Holding Asia drift direction into London Open.
    - **Context:** [OPPOSITE_FILL] Passive Asia drift often fills orders for the opposing London move.
    - **Outcome:** Volatility injection at 3:00 AM reverses drift immediately.
    - **Tags:** `[ASIA_DRIFT_REVERSAL]`, `[SESSION_INVERSION]`

## 2. Overlap & Volatility Failures
*Failures caused by conflicting flows during session overlaps.*

- **Condition:** Trading the London/NY Overlap (8:00–11:00 AM ET) with standard stops.
    - **Context:** [VOLUME_CHURN] Simultaneous opening (NY) and closing (London) flows create incoherent volatility.
    - **Outcome:** "Rear View Mirror Liquidity"; price whipsaws to clear both sides before choosing direction.
    - **Tags:** `[OVERLAP_WHIPSAW]`, `[CONFLICTING_FLOWS]`

- **Condition:** Trading the "London Fix" window (10:30–11:30 AM ET).
    - **Context:** [MECHANICAL_FLOW] Portfolio rebalancing ignores technical structure for time-based execution.
    - **Outcome:** Sharp, counter-technical moves that snap back immediately after the window closes.
    - **Tags:** `[FIX_TRAP]`, `[NON_TECHNICAL_FLOW]`

- **Condition:** Entering on "Pre-NY Lull" (7:00–8:00 AM ET) breakout.
    - **Context:** [COMPRESSION_DEATH] Volatility dies before the 8:30/9:30 injection.
    - **Outcome:** Zero follow-through; caught in spread chop until the real volume arrives.
    - **Tags:** `[PRE_NY_STASIS]`, `[FALSE_BREAKOUT]`

## 3. Dead Zones & Liquidity Gaps
*Failures caused by trading when no one is home.*

- **Condition:** Trading during the "Lunch Hour" (12:00–1:00 PM ET).
    - **Context:** [LIQUIDITY_DROP] European traders go home; NY traders go to lunch. Volume halves.
    - **Outcome:** "Execution Graveyard"; price stagnates or hunts stops in a tight range.
    - **Tags:** `[LUNCH_DEATH]`, `[MID_DAY_STALL]`

- **Condition:** Holding positions through the 5:00 PM ET Daily Close.
    - **Context:** [ROLLOVER_RISK] Spreads widen significantly as banking systems reset.
    - **Outcome:** Stop loss triggered by Bid/Ask spread widening despite price not moving.
    - **Tags:** `[ROLLOVER_STOP]`, `[SPREAD_WIDENING]`

- **Condition:** Trading the Post-Close / Pre-Asia Gap (5:00–6:00 PM ET).
    - **Context:** [SPREAD_WIDOW] Zero liquidity environment.
    - **Outcome:** Erratic price jumps on single orders; phantom signals.
    - **Tags:** `[GHOST_ZONE]`, `[NO_LIQUIDITY]`

## 4. JSON-Ready Filters & Classifiers
*Standardized labels for algorithmic filtering.*

| Filter ID | Context Label | Volatility State | Actionable State |
| :--- | :--- | :--- | :--- |
| `TRANS_01` | `HANDOFF_REVERSAL` | `HIGH_VOL_INJECTION` | `WAIT_CONFIRM` |
| `TRANS_02` | `LUNCH_LULL` | `VOL_DROP_50PCT` | `PAUSE_EXEC` |
| `TRANS_03` | `LONDON_FIX` | `MECHANICAL_SPIKE` | `IGNORE_TECH` |
| `TRANS_04` | `ROLLOVER` | `MAX_SPREAD` | `FLAT_NO_HOLD` |

## 5. Global Failure Tags
`[HANDOFF_FAIL]`
`[OVERLAP_CHOP]`
`[LUNCH_STAGNATION]`
`[FIX_MANIPULATION]`
`[ROLLOVER_SPREAD]`
