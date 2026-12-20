# Why I kept a trading model out of deployment

**Project:** Lenny, a simulated prediction-market research system. No live trades or funds were involved.

## Decision

Keep market odds as the benchmark. Do not promote the challenger or make it trade more often just to increase activity.

## Test

I froze one signal before checking unseen outcomes: distance from the contract's strike price, scaled by recent volatility and time remaining. I compared it against market odds seen at the same time for the same windows. I excluded windows without a usable reference or complete pre-decision inputs. I used Brier score to check probability calibration and grouped uncertainty by day so nearby windows did not count as independent evidence.

## What changed my mind

The BTC challenger scored slightly worse than the market, and the uncertainty interval did not establish an advantage. In a separate paper experiment, entering every eligible BTC window also lost money after simulated costs despite winning more often than it lost. Those were two different tests: probability quality and simulated execution.

## What I would require next

A frozen model must beat the market on new data and show positive net results under realistic fill assumptions. Report missing data rather than filling it in. Show how results change without the largest wins. A higher win rate by itself is not a release criterion.

This is a decision record, not a reproducible public backtest. Private code, raw quotes, account records, and fills are not included.

## Run the measurement on invented data

This [small Python example](lenny-evaluation/evaluate_predictions.py) shows the paired scoring rule without publishing the original strategy, records, or forecasts. It rejects late or duplicate observations rather than silently counting them. It does not reproduce the historical backtest.

```sh
cd case-studies/lenny-evaluation
python -B evaluate_predictions.py
python -B -m unittest -v
```
