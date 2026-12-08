# Research Design

## 1. Research Objective

Investigate whether supervised machine learning models can identify potentially favorable long-entry opportunities in NSE India cash equities using daily market data.

The system is a research signal generator for manual review. It will not execute trades. Trade selection, position sizing, order placement, and portfolio-level risk management remain manual.

## 2. Initial Scope

| Dimension | Initial decision |
|---|---|
| Market | National Stock Exchange of India (NSE) |
| Segment | Capital Market (cash equities) |
| Direction | Long-only |
| Frequency | Daily |
| Instrument series | EQ |
| Universe | Frozen snapshot of 100 Nifty 100 constituents |
| Historical application | Apply the same frozen list retrospectively |
| Period | 1 January 2016 through the latest fully available 2026 session at acquisition time |
| Holding horizon | 5–10 trading sessions; exact maximum holding period to be finalized |
| Primary price source | Official NSE CM daily Bhavcopy archives |
| Price convention | Raw, unadjusted exchange prices |

The fixed-universe policy is an intentional first-iteration simplification. We will not reconstruct historical Nifty 100 membership for this experiment.

## 3. Universe Definition and Limitation

The universe consists of the 100 constituents in the Nifty 100 list captured on 8 December 2026.

The original source file is retained separately from the standardized universe file.

The standardized reference contains:
- `symbol`
- `company_name`
- `industry`
- `series`
- `isin`
- `snapshot_date`
- `source`

The source was validated for:
- Exactly 100 rows.
- 100 unique symbols.
- 100 unique ISINs.
- No missing or blank required values.
- All 100 records belonging to the EQ series.

Using the frozen constituents throughout the historical period creates survivorship bias. The experiment evaluates historical data for companies in the frozen snapshot; it does not simulate the Nifty 100 membership list as it existed on each historical date.

Companies listed after 1 January 2016 will naturally have shorter histories. Do not fabricate or backfill nonexistent prices.

## 4. Market Data

### 4.1 Primary source and format transition

Use official NSE Capital Market daily Bhavcopy archives.

- Legacy CM Bhavcopy format: through 5 July 2024.
- UDiFF CM Bhavcopy format: from 8 July 2024 onward.

The daily archive contains market-wide records. Download once per trading date and filter the 100-stock universe locally.

For UDiFF, retain cash-market stock records using the appropriate segment, instrument-type, and series fields, including `Sgmt=CM`, `FinInstrmTp=STK`, and `SctySrs=EQ`.

### 4.2 Normalized equity schema

Normalize both source formats into a common table containing:

| Field | Meaning |
|---|---|
| `date` | Trading date |
| `symbol` | NSE trading symbol |
| `isin` | Security ISIN |
| `series` | Security series |
| `open` | Opening price |
| `high` | High price |
| `low` | Low price |
| `close` | Closing price |
| `last_price` | Last traded price |
| `previous_close` | Previous close |
| `volume` | Traded quantity |
| `turnover` | Traded value |
| `total_trades` | Number of trades |

Keep original source files unchanged. Preserve source-specific fields in the normalized output where useful for auditability.

Do not infer official VWAP from turnover and volume unless the source's exact definition and rounding have been verified.

### 4.3 Raw prices and corporate actions

Raw, unadjusted exchange prices are the immutable source record.

Corporate actions must be stored separately. Any adjusted price series must be derived as a separate dataset and must never overwrite raw prices.

Before computing returns or trade labels across splits, dividends, bonuses, rights issues, mergers, and symbol changes, determine how each event affects price continuity and economic returns. Record the adjustment methodology and source.

### 4.4 Index context

Acquire daily Nifty 50 and Nifty 100 index OHLC data for market-context features and benchmark comparisons.

Keep index series separate from individual equity records. Document their source, calendar coverage, and processing rules.

## 5. Data Organization and Provenance

Keep data in separate layers:

- `data/raw/`: original NSE archives, unmodified.
- `data/processed/`: normalized and validated market data.
- `data/features/`: derived features and model-ready tables.
- `data/reference/`: frozen universe and other small reference inputs.

Do not commit downloaded market archives or generated datasets to Git.

For every acquisition run, record archive date, source or archive identifier, retrieval date, local filename, format, row counts, and processing outcome.

Downloads should be resumable, with missing or failed trading dates logged.

## 6. Initial Chronological Evaluation Split

The provisional chronological split is:

| Partition | Period | Purpose |
|---|---|---|
| Training | 2016–2021 | Fit model parameters |
| Validation | 2022–2023 | Model selection and tuning |
| Test | 2024–latest fully available 2026 session | Final out-of-sample evaluation |

Do not randomly split stock-day rows.

Keep the test period untouched until the research design, features, and model choices are finalized.

Because labels may use future sessions and trades can overlap in time, define purging and/or an embargo at partition boundaries before training.

All feature calculations must use information available at or before the signal timestamp.

Stocks observed on the same date share market-wide shocks. Treating each stock-day row as an independent experiment would overstate the effective sample size.

## 7. Candidate Label and Trade Simulation Policy — Not Yet Locked

A candidate policy for later specification is:

1. Generate a signal after the close of trading day `t`.
2. Enter at the next trading session's open.
3. Define volatility-based barriers using ATR(14) known at signal time.
4. Consider an initial stop distance of 1 × ATR and target distance of 2 × ATR from entry.
5. Limit the trade to a maximum holding period within the 5–10 session research horizon.
6. If target and stop are both touched within the same daily candle and intraday ordering is unavailable, use a conservative stop-first assumption or explicitly classify the case as ambiguous.
7. Define the time-exit outcome when neither barrier is hit.

These are candidate rules only. They must be reviewed and finalized before labels are generated.

Gap-through fills, transaction costs, slippage, price limits, illiquidity, and corporate actions also need explicit treatment.

A positive label means success under the chosen simulated trade policy; it is not a universal statement that a stock is intrinsically good.

## 8. Candidate Features

Features may include:

- Returns and candle geometry.
- Rolling volatility and relative volume.
- Moving averages and trend measures.
- RSI, MACD, ATR and ADX.
- Bollinger Band width.
- Rolling support/resistance measures.
- Market and sector context, where reliable data is available.

Feature definitions, lookback windows, missing-value policies, and timestamp availability must be documented.

Any rolling or fitted transformation must use past data only. Transformations that require fitting must be fitted on training data only.

## 9. Models and Baselines

Start with simple, interpretable baselines before increasing model complexity.

Candidate sequence:

- Logistic Regression as an initial baseline.
- Random Forest and gradient-boosted trees as non-linear candidates.
- More complex neural models only if results and data volume justify them.

Compare models with clearly defined non-ML baselines under the same signal timing, costs, universe, and evaluation periods.

Model selection must use training and validation data only.

## 10. Evaluation

Evaluate both predictive quality and simulated trading outcomes.

Potential predictive metrics:
- Precision and recall.
- PR-AUC and ROC-AUC.
- Probability calibration.
- Class prevalence.

Potential trading metrics:
- Trade-level return.
- Hit rate.
- Drawdown.
- Exposure and turnover.
- Risk-adjusted performance.

Report results by time period and, where meaningful, by stock or market regime.

Include transaction costs and slippage assumptions. Compare all methods on identical out-of-sample dates and rules.

A high classification score alone is not evidence of profitability.

## 11. Research Integrity and Known Limitations

- Fixed current constituents introduce survivorship bias.
- Some constituents will not have a complete history back to 2016.
- Raw price histories require corporate-action-aware treatment for valid return and barrier calculations.
- Daily OHLC data cannot reveal the intraday order of stop/target touches.
- Overlapping labels and common market dates create dependence between observations.
- Historical backtests do not guarantee future performance.

Items marked provisional or candidate must be finalized and recorded before they are used in labels, features, or model evaluation.

## 12. Current Status and Next Steps

**Current phase:** freeze the research universe and verify official data acquisition feasibility.

1. Validate and standardize the 100-row Nifty 100 constituent source file.
2. Record the snapshot date and official source metadata.
3. Verify historical archive coverage, missing sessions, and resumable bulk acquisition.
4. Acquire and validate index OHLC series.
5. Specify corporate-action handling.
6. Finalize entry, exit, gap, ambiguity, and time-exit rules.
7. Define purging/embargo and evaluation metrics before model training.

No model training should begin until the data and labeling rules are sufficiently specified and validated.