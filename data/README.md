# Market Data

This directory stores locally downloaded market data. Downloaded datasets are excluded from Git.

## Structure

- raw/: Original downloaded NSE Bhavcopy archives and other source files.
- processed/: Normalized and validated market datasets.
- features/: Derived model features.
- reference/: Small reference inputs such as the frozen constituent list and source metadata.
- nse_format_test/: Small sample archives used to inspect the legacy and UDiFF Bhavcopy formats.

## Research universe and period

The initial experiment uses the 100 constituents in a frozen snapshot of today's Nifty 100 constituent list, applied retrospectively across 2016 through the latest fully available session in 2026. This fixed-universe choice introduces survivorship bias; see [../docs/research_design.md](../docs/research_design.md).

The historical membership reconstruction CSV is not part of the first experiment's universe construction.

## Primary price source

Official NSE Capital Market daily Bhavcopy archives:
- Legacy format through 5 July 2024.
- UDiFF format from 8 July 2024 onward.

Retain original downloaded archives unchanged. Normalize the two formats into a common schema in a separate processed dataset. Preserve raw, unadjusted prices; corporate actions and any adjusted series must remain separate.

## Version Control Policy

Downloaded market datasets are excluded from Git.

For reproducibility, record source URLs or archive identifiers, retrieval dates, filenames, symbols/universe snapshot, adjustment settings, and processing methodology in the relevant research documentation.
