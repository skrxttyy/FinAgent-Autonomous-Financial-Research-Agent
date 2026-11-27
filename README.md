# FinAgent

Bounded financial evidence retrieval and deterministic period-comparison calculations over supplied structured facts.

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install -r requirements.txt
python -m finagent
python -m unittest discover -s tests -v
```

`--data path.json` accepts the schema in `examples/input.json`.
`--output path.json` sets the report location (default: `results/report.json`).
Source: `finagent/core.py`; checks: `tests/`; inputs: `examples/`.

A fixed three-step research baseline; no PDF extraction, open-ended planning, LLM, filings connector, or investment recommendation. Supply compatible period lengths, units and accounting definitions. The current question support is limited to revenue and operating-margin comparison.

The checked-in report is an executed demonstration, not a real-world benchmark.
Seed: 42 where randomness is used. Python 3.12.
