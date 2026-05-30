# News Regime Classification

## Regime: High Impact Event (Pre/During)
**Label:** `NEWS_EVENT_VOLATILITY`

### Supporting Conditions
- **Time:** Immediately proceeding or during a scheduled high-impact release (CPI, NFP, FOMC).
- **Spreads:** Bid-Ask spreads widen significantly.
- **Liquidity:** Book depth thins out; price moves rapidly on low volume (vacuum) or stalls completely.
- **Price Action:** Two-way whipsaw (clearing both sides) or massive one-way displacement initiated by the data release.

### Confidence Level
- **High:** Confirmed by economic calendar and observable spread widening.
- **Medium:** Unexpected breaking news causing sudden volatility.
- **Low:** Normal volatility mistaken for news.

---

## Regime: Post-News Stabilization
**Label:** `NEWS_POST_EVENT_DECAY`

### Supporting Conditions
- **Volatility:** ATR remains elevated but begins to contract from the event peak.
- **Structure:** Price attempts to establish a new range or trend after the initial knee-jerk reaction.
- **Fades:** Initial news spikes are often faded or retraced as liquidity returns to the book.

### Confidence Level
- **High:** 15-30 minutes post-event, spreads normalize.
- **Medium:** Volatility lingers longer than usual.
- **Low:** Market remains broken/illiquid.

---

## Misclassification Risk
- **News Drift:** Mistaking the pre-news "quiet period" for a technical compression trade setup.
- **Aftershock:** Assuming volatility is over too early.
