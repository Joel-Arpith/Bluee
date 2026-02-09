# Liquidity Disable Conditions: Wrong Session / Timing

- Condition: Sweep occurs during Asia Session "Dead Zone" (03:00 - 06:00 GMT).
  Context: Low institutional participation / Price exploration.
  Outcome: DISABLE; high failure rate for daily reversals; easily re-taken by London.

- Condition: Sweep occurs during Late New York / Post-London Close (Post-16:30 GMT).
  Context: Algo drift / Settlement flows.
  Outcome: DISABLE; lacks large-scale capital sponsorship; prone to re-sweeps at next Asian Open.

- Condition: Sweep occurring 15-30 minutes before high-impact news (e.g., CPI, FOMC).
  Context: "Wick Trap" / Clearing the deck.
  Outcome: DISABLE; 100% fakeout; signal invalidated by subsequent news volatility.

- Condition: Sweep occurs during New York Lunch Hour (12:00 - 13:00 NY Time).
  Context: Low-participation algorithmic rebalancing.
  Outcome: DISABLE; results in time-decay and chop until afternoon participants return.

- Condition: Sweep occurs in the 15-minute window immediately preceding a Major Session Open.
  Context: "Pre-Market" Front-Run.
  Outcome: DISABLE; illegitimate "probe" often cleared by the session's actual volume candle.

- Condition: New reversal trade initiated during the final 30 minutes of London or New York sessions.
  Context: "End of Session" Abandonment / Profit-taking.
  Outcome: DISABLE; marks end of session activity, not start of new trend; results in overnight chop / swap fees.
