![hontie: algo r&d pipeline](assets/stack.png)

Small Python libraries for intraday futures research: cleaning contract rolls and exchange clocks, reconstructing order flow, sampling activity-driven bars, checking backtests for lookahead and selection bias, and simulating prop-firm drawdown rules.

Every package runs offline on Polars and NumPy, passes strict `mypy`, hits 100% test coverage on Linux and Windows (Python 3.11–3.14), and avoids forward-looking calculations.

## Stack

| Stage | Repository | PyPI | What it handles |
| :--- | :--- | :--- | :--- |
| 01 | [rollstitch](https://github.com/hontie/rollstitch) | [![PyPI](https://img.shields.io/pypi/v/rollstitch.svg?label=pypi)](https://pypi.org/project/rollstitch/) | DST-safe CME Globex/RTH session calendars, causal continuous contract stitching (unadjusted, back-adjusted, ratio-adjusted), and roll-distortion audits. |
| 02 | [tradesigns](https://github.com/hontie/tradesigns) | [![PyPI](https://img.shields.io/pypi/v/tradesigns.svg)](https://pypi.org/project/tradesigns/) | Trade-sign classification (tick, quote, Lee-Ready, EMO, CLNV, causal BVC) benchmarked against exchange aggressor flags with zero lookahead. |
| 03 | [clockbars](https://github.com/hontie/clockbars) | [![PyPI](https://img.shields.io/pypi/v/clockbars.svg)](https://pypi.org/project/clockbars/) | Streaming and batch tick, volume, dollar, imbalance, runs, and CUSUM bars with CME session isolation and optional signed order-flow columns. |
| 04 | [auditbacktest](https://github.com/hontie/auditbacktest) | [![PyPI](https://img.shields.io/pypi/v/auditbacktest.svg)](https://pypi.org/project/auditbacktest/) | Ten-check backtest audit covering future-bar mutation, execution-delay decay, static leakage scan, Deflated Sharpe, CSCV/PBO, CUSUM/e-process decay, ICSS breaks, cost stress, parity, and mutant self-check. |
| 05 | [prop-mc](https://github.com/hontie/prop-mc) | [![PyPI](https://img.shields.io/pypi/v/prop-mc.svg)](https://pypi.org/project/prop-mc/) | Vectorized two-stage Monte Carlo simulator for futures prop evaluations and funded payouts under EOD/static trailing drawdown, daily loss limits, and consistency caps. |

## Install

```bash
pip install rollstitch tradesigns clockbars auditbacktest prop-mc
```

Each package exposes both a typed Python API and a CLI (`rollstitch`, `tradesigns`, `auditbacktest`, `prop-mc`). Every repository includes a reproducible script under `examples/` and a short technical note under `docs/` explaining what broke on real data and how the math was checked.
