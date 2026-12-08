# NSE Swing ML

A research project investigating machine learning methods for identifying long-only swing-trading opportunities in National Stock Exchange of India (NSE) equities.

## Project Objective

Develop and evaluate a supervised machine learning system that identifies potentially favorable long-entry opportunities using historical daily market data.

The system is intended to generate research signals for manual review. It will not execute trades automatically. Trade decisions, position sizing, and risk management remain manual.

## Initial Research Scope

- Market: NSE India cash equities.
- Frequency: Daily OHLCV.
- Direction: Long-only.
- Universe: The 100 constituents in the Nifty 100 snapshot used when the dataset is frozen.
- Universe policy: Apply this same fixed list of 100 current constituents retrospectively across the full historical period. Do not reconstruct historical index membership in this first experiment.
- Historical period: 1 January 2016 through the latest fully available trading session in 2026 at the time of data acquisition.
- Primary price source: Official NSE Capital Market (CM) daily Bhavcopy archives.
- Price convention: Preserve raw, unadjusted exchange prices. Store corporate actions separately; any adjusted series must be derived without overwriting raw data.
- Initial holding horizon: 5–10 trading sessions. The exact entry, exit, and labeling rules will be documented before model training.

## Universe Limitation

Using today's Nifty 100 constituents throughout the historical period introduces survivorship bias. The experiment therefore evaluates historical opportunities among today's constituents; it does not reproduce the performance of a strategy that used the Nifty 100 membership list available on each historical date.

This is an intentional simplification for the first research iteration. The fixed constituent list and the date on which it was captured must be preserved with the dataset so the experiment can be reproduced.

## Model Evaluation

The initial chronological split is:

- Training: 2016–2021.
- Validation: 2022–2023.
- Test: 2024 through the latest fully available session in 2026.

The test period is reserved for final out-of-sample evaluation. Model selection and hyperparameter tuning must use training and validation data only. Because trade labels can overlap in time, boundary handling (purging/embargo) must be defined before fitting. Random row-level splitting is not permitted.

Observations from different stocks on the same date are exposed to common market conditions and must not be treated as fully independent experiments.

## Research Principles

- Reproducible experiments and recorded data provenance.
- Chronological validation and testing.
- Prevention of lookahead bias and leakage.
- Explicit documentation of assumptions and limitations.
- Out-of-sample performance evaluation.
- Comparison against simple, clearly defined baselines.
- Preserve raw source data and keep derived datasets separate.

## Project Status

Phase 1: Finalize data specification and acquire official historical market data.

## Repository Structure

- `data/`: Local market datasets (excluded from Git).
- `notebooks/`: Exploratory analysis and experiments.
- `src/`: Reusable research code.
- `docs/`: Methodology and research documentation.

See [docs/research_design.md](docs/research_design.md) for the locked initial experiment design and [data/README.md](data/README.md) for the data organization policy.

## Disclaimer

This project is for research and educational purposes. It does not provide guaranteed trading returns or personalized investment advice.
