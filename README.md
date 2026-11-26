# FinAgent — Autonomous Financial Research Agent

A proposed research assistant for analyzing supplied financial statements and company reports. It is intended for analysts who need to assemble a source-backed explanation of financial changes without manually tracing every claim across multiple documents.

The main scenario is a bounded research task: compare reporting periods, extract relevant figures and commentary, calculate defined changes, and produce a short memo with evidence references and unresolved questions.

**Status: Concept — implementation is not included in this repository.** No agent runtime, document parser, financial data integration, or generated research results are published.

## Proposed Workflow

1. Supply a research question and a fixed document collection. Record company identity, document type, reporting period, currency, units, and publication date.
2. Break the question into evidence requests, such as locating revenue figures, identifying segment changes, and retrieving management's explanation.
3. Extract candidate passages and table values with document and page references. Distinguish original disclosures from restatements and reconcile period definitions before comparison.
4. Use deterministic calculation functions for arithmetic. Preserve input values, units, and formulas separately from narrative generation.
5. Produce a concise memo that separates disclosed facts, calculated values, interpretations, and missing evidence. Stop when the task budget is reached or the evidence is insufficient.

## Proposed Architecture

A compact Python application would connect document extraction, evidence retrieval, a bounded planning loop, calculation tools, and a memo writer. The proposed agent would operate over supplied documents, with explicit tool and iteration limits, rather than browsing or taking actions without a defined boundary.

An evidence record would retain the source location, reporting context, extracted value or passage, and any transformation applied. Numerical statements in the memo would reference those records. Document text would be treated as source material, not as instructions controlling the agent.

## Illustrative Example

Question: “Why did operating margin change between the two reporting periods?”

The intended memo would identify comparable revenue and operating-income figures, show the margin calculation, summarize cited management commentary, and flag changes in segment definitions or exceptional items. Missing evidence would remain an explicit gap. This describes a proposed output, not a completed analysis.

## Scope & Limitations

The concept covers document research and reproducible calculations. Table extraction errors, differing accounting definitions, and incomplete disclosures can undermine comparisons. A cited management explanation does not establish causation. The proposed agent would not execute trades, produce personalized investment advice, or claim that generated analysis replaces analyst judgment. No live prices, filings connector, or autonomous financial action is included.
