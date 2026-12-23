"""Python reference model (not an HDL simulation). Writes truth_table.csv and validation_results.csv."""
import csv

def logic(reset, enable, a, b):
    """Value of y after a rising clock edge."""
    v = (reset, enable, a, b)
    if any(x is None for x in v):
        return "ERROR: missing input"
    if any(x not in (0, 1) for x in v):
        return "ERROR: inputs must be 0 or 1"
    return 0 if reset or not enable else a & b

with open("truth_table.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["case_id", "reset", "enable", "input_a", "input_b", "expected_output"])
    for i in range(16):
        bits = [(i >> s) & 1 for s in (3, 2, 1, 0)]
        w.writerow([f"SYN-{i+1:02d}", *bits, logic(*bits)])

tests = [("V1 normal", (0, 1, 1, 1), 1),
         ("V2 missing input_b", (0, 1, 1, None), "ERROR: missing input"),
         ("V3 reset=2 (invalid)", (2, 1, 1, 1), "ERROR: inputs must be 0 or 1")]
with open("validation_results.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["case", "reset", "enable", "input_a", "input_b", "expected", "observed", "status"])
    for name, inp, exp in tests:
        obs = logic(*inp)
        w.writerow([name, *["" if x is None else x for x in inp], exp, obs, "PASS" if obs == exp else "FAIL"])
