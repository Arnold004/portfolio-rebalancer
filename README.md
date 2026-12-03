# Portfolio Rebalancer

A constraint-based portfolio rebalancer for a multi-asset KES portfolio (NSE equities, fixed income and money market funds).

You set the limits (equity cap, sector cap, offshore cap, beta ceiling, band around target weights). The tool finds the allocation with the highest Sharpe ratio that respects all of them, then outputs whole-share trades, trading costs and a limit-by-limit compliance check.

## Sample result (illustrative KES 15M portfolio)
| | Before | After |
|---|---|---|
| Sharpe ratio | 0.48 | 0.53 |
| Volatility | 10.0% | 7.4% |
| Banking exposure | 35.4% | 23.9% |
| Trading cost | n/a | about 0.12% of NAV |

## Files
- `portfolio_rebalancer.html`: the interactive app (open in a browser).
- `rebalance_proposal.py`: Python version of the optimizer.
- `build_price_table.py`: builds a clean NSE price table from public datasets.

## Method
Maximise Sharpe = (return - risk-free) / volatility, using a covariance matrix built from volatilities and 90-day correlations. Constraints are enforced with a safety margin, then trades are sized in whole shares net of costs.

## Limitations
Illustrative inputs, estimated returns, no backtest, heuristic search. Not investment advice.
