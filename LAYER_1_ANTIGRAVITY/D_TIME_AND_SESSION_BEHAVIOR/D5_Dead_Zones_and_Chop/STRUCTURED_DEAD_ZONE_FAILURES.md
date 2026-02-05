# STRUCTURED DEAD ZONE & CHOP FAILURES

> **Role:** D_STRUCTURER
> **Topic:** TIME_AND_SESSION_BEHAVIOR
> **Focus:** Dead Zones and Chop (D5)

## 1. Time-Based Inactivity Zones
*Failures caused by trading when major participants are offline.*

- **Condition:** Entering breakout trades during NY Lunch (12:00–1:00 PM EST).
    - **Context:** [VOLUME_VOID] Institutional volume drops by ~50%; algorithms switch to maintenance/neutrality.
    - **Outcome:** "Lunch Trap"; price breaks locally but returns to mean, chopping stops on both sides.
    - **Tags:** `[LUNCH_CHOP]`, `[MID_DAY_TRAP]`, `[VOLUME_DROP]`

- **Condition:** Trading the "Witching Hour" (5:00–6:00 PM EST).
    - **Context:** [ROLLOVER_SPREAD] Daily close transition; liquidity is pulled for settlement.
    - **Outcome:** Spread widening (5-10x) kills positions without price movement; executable liquidity is zero.
    - **Tags:** `[WITCHING_HOUR]`, `[SPREAD_DEATH]`, `[UNEXECUTABLE_PRICE]`

- **Condition:** Entering "Continuation" setups on Bank Holidays.
    - **Context:** [THIN_DEPTH] Lack of counter-party depth leads to erratic, non-structural pricing.
    - **Outcome:** "Vacuum Wicks"; price spikes randomly to fill single orders and snaps back.
    - **Tags:** `[HOLIDAY_THINNESS]`, `[VACUUM_NOISE]`, `[NON_STRUCTURAL]`

## 2. Event-Based Compression
*Failures caused by algorithmic paralysis before major data.*

- **Condition:** Anticipating breakouts during Pre-FOMC "Lockdown" (Wait Period).
    - **Context:** [EVENT_HORIZON] Algorithms enter specific "Neutral/Hold" modes awaiting data.
    - **Outcome:** "The Ping-Pong Loop"; price ranges aggressively within a defined tight box until release.
    - **Tags:** `[FED_LOCK]`, `[EVENT_COMPRESSION]`, `[NEUTRAL_ALGO]`

- **Condition:** Trading immediately after News Impact "Settles".
    - **Context:** [POST_NEWS_HANGOVER] Market enters compression to digest the new pricing bracket.
    - **Outcome:** "Wick City"; erratic volatility continues without directionality.
    - **Tags:** `[POST_EVENT_CHOP]`, `[DIGESTION_PHASE]`

## 3. Drift & Vacuum Failures
*Failures caused by low-volume movement masquerading as trend.*

- **Condition:** Buying support during a "Low Volume Melt-Down".
    - **Context:** [VACUUM_DROP] Price falling due to *lack of bids* rather than heavy selling.
    - **Outcome:** "Knife Catch"; price slices through support levels like butter (no absorption).
    - **Tags:** `[VACUUM_FALL]`, `[NO_RESISTANCE]`

- **Condition:** Trading the "Asia Drift" with tight stops.
    - **Context:** [PASSIVE_ORDER_FILL] Slow, low-volume creep filling passive limits.
    - **Outcome:** "Death by Drift"; drift often moves just enough to tag stops before the real session reverses it.
    - **Tags:** `[ASIA_CREEP]`, `[DRIFT_TRAP]`

- **Condition:** Scalping inside a narrow accumulation range (5-10 pips).
    - **Context:** [COST_BASIS_FAILURE] Range is too tight relative to spread + commission.
    - **Outcome:** Net loss even with a 50% win rate due to transaction costs exceeding captured edge.
    - **Tags:** `[COST_TRAP]`, `[OVER_TRADING]`

## 4. JSON-Ready Filters & Classifiers
*Standardized labels for algorithmic filtering.*

| Filter ID | Context Label | Volatility State | Actionable State |
| :--- | :--- | :--- | :--- |
| `DZ_01` | `LUNCH_LULL` | `VOL_DROP_50PCT` | `PAUSE_EXEC` |
| `DZ_02` | `ROLLOVER` | `MAX_SPREAD` | `FLAT_ALL` |
| `DZ_03` | `PRE_EVENT` | `COMPRESSION_BOX` | `WAIT_IMPACT` |
| `DZ_04` | `VACUUM_MOVE` | `LOW_VOL_SLIDE` | `NO_LIMITS` |

## 5. Global Failure Tags
`[LUNCH_TRAP]`
`[SPREAD_WIDENING]`
`[EVENT_LOCKDOWN]`
`[VACUUM_MOVE]`
`[DRIFT_DEATH]`
