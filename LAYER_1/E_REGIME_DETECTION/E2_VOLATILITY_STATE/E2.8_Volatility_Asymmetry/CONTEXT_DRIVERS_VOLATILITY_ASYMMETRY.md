# Context-Drivers: Volatility Asymmetry

## Distortion Principles
Volatility Asymmetry occurs when the market reacts differently to bullish vs. bearish inputs due to contextual bias. This "Skew" means that price does not move linearly; it takes the stairs up and the elevator down (or vice versa), driven by Fear, Policy, or Positioning.

- **Skew**: The directional bias of volatility.
- **The "Pain" Trade**: Volatility always expands fastest in the direction that causes the most pain to the widest number of participants.

## Risk-On / Risk-Off
*   **Risk-Off (Fear)**: High Volatility Downside. Selling is urgent, indiscriminate, and liquidity-draining.
*   **Risk-On (Greed)**: Low Volatility Upside. Buying is grinding, selective, and liquidity-providing.
*   **Asymmetry**: A 1% drop happens in 10 minutes. A 1% rally takes 4 hours.

## Policy Sensitivity
The "Fed Put" vs. "Fed Hawk".
*   **Supportive Policy**: Markets drift up on bad news (expecting stimulus). Downside volatility is suppressed.
*   **Restrictive Policy**: Markets crash on good news (fearing rate hikes). Upside volatility is capped.

## Asymmetric Liquidity
*   **Bids vs. Offers**: During panic, bids evaporate (nobody wants to catch a falling knife). Offers remain sticky.
*   **Result**: Price must travel further down to find liquidity than it must travel up.

## Regime Disable Conditions
**output = DISABLE_SYMMETRIC_TARGETS** when:
1.  **Directional Skew**: Bearish Hourly candles have 2x the range of Bullish Hourly candles (or vice versa).
2.  **VIX Divergence**: Price is drifting up, but VIX is also rising (Put protection is being bought = Crash risk).
3.  **News Reaction Bias**: Good news = +10 pips. Bad news = -50 pips. (The market wants to go down).
