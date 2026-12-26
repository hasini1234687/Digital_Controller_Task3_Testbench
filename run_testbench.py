"""
SWYNEX VLSI Internship - Task 03: Simulate Testbench
Python reference runner for reproducible checking of the supplied synthetic CSV.
The RTL and SystemVerilog testbench are provided separately.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "data" / "practice-data.csv"
OUT = ROOT / "results" / "simulation-results.csv"

def controller(reset, enable, input_a, input_b):
    # Binary inputs are required. Unknown/missing values are represented as X.
    vals = (reset, enable, input_a, input_b)
    if any(v is None for v in vals):
        return "X"
    if any(v not in (0, 1) for v in vals):
        return "INVALID"
    return int((reset == 0) and (enable == 1) and
               (input_a == 1) and (input_b == 1))

def main():
    rows = []
    with INPUT.open(newline="") as f:
        for r in csv.DictReader(f):
            observed = controller(*(int(r[k]) for k in
                                    ("reset", "enable", "input_a", "input_b")))
            expected = int(r["expected_output"])
            rows.append({
                "case_id": r["case_id"],
                "reset": r["reset"], "enable": r["enable"],
                "input_a": r["input_a"], "input_b": r["input_b"],
                "expected_output": expected,
                "observed_output": observed,
                "status": "PASS" if observed == expected else "FAIL"
            })

    # Required validation scenarios beyond the supplied 16 normal binary records.
    special = [
        ("V01", "Missing input (input_b unknown)", 0, 1, 1, None, "X", "X"),
        ("V02", "Constraint violation (reset unknown)", None, 1, 1, 1, "X", "X"),
        ("V03", "Reset asserted; reset dominates", 1, 1, 1, 1, 0, 0),
    ]
    for cid, desc, rst, en, a, b, expected, observed_expected in special:
        observed = controller(rst, en, a, b)
        rows.append({
            "case_id": cid, "description": desc,
            "reset": "X" if rst is None else rst,
            "enable": en, "input_a": a, "input_b": "X" if b is None else b,
            "expected_output": expected,
            "observed_output": observed,
            "status": "PASS" if observed == observed_expected else "FAIL"
        })

    OUT.parent.mkdir(exist_ok=True)
    fields = list(dict.fromkeys(k for row in rows for k in row.keys()))
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    total = len(rows)
    passed = sum(r["status"] == "PASS" for r in rows)
    failed = total - passed
    print("SWYNEX TASK 03 - PYTHON REFERENCE TESTBENCH")
    print(f"Supplied data cases: 16")
    print(f"Additional validation cases: 3")
    print(f"Total: {total} | PASS: {passed} | FAIL: {failed}")
    print(f"Results saved to: {OUT.relative_to(ROOT)}")
    for r in rows:
        print(f'{r["case_id"]}: expected={r["expected_output"]}, '
              f'observed={r["observed_output"]}, {r["status"]}')
    if failed:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
