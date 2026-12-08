# NSE Swing ML

A research project investigating machine learning methods
for identifying long-only swing trading opportunities in
National Stock Exchange of India (NSE) equities.

## Project Objective

Develop and evaluate a supervised machine learning system
that identifies potentially favorable long-entry opportunities
using historical daily market data.

The system is intended to generate research signals for
manual review. It will not execute trades automatically.

## Initial Research Scope

- Market: NSE India
- Frequency: Daily OHLCV
- Direction: Long-only
- Initial universe: RELIANCE, TCS, INFY, HDFCBANK, ICICIBANK
- Initial holding horizon: 5-10 trading sessions

## Research Principles

- Reproducible experiments
- Chronological validation and testing
- Prevention of lookahead bias
- Explicit documentation of assumptions
- Out-of-sample performance evaluation
- Comparison against simple baselines

## Project Status

Phase 1: Historical data acquisition.

## Repository Structure

- data/: Local market datasets
- notebooks/: Exploratory analysis and experiments
- src/: Reusable research code
- docs/: Methodology and research documentation

## Disclaimer

This project is for research and educational purposes.
It does not provide guaranteed trading returns or
personalized investment advice.
