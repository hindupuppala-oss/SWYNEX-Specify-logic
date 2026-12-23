# SWYNEX Task 1: Specify logic (simulated digital controller)

**Synthetic data:** the truth table is self-generated, not taken from practice-data.csv.

## Assumptions
- One clock; output y updates on the rising edge.
- reset is synchronous, active-high, and has priority (y = 0).
- enable = 0 forces y = 0.
- Otherwise y = input_a AND input_b (chosen assumption).
- So: y(next) = NOT reset AND enable AND input_a AND input_b

## Workflow
Inputs (all 16 combinations) -> model.py -> truth_table.csv and validation_results.csv

## Run
    python3 model.py

## Limitations
Python reference model only; no HDL simulation, timing or hardware test.
Missing or non-binary inputs are rejected, never replaced.
