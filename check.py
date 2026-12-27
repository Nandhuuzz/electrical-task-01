"""Check the practice data against requirements R1-R6 and run tests T01-T03.
Run from any folder:  python check.py   (Python 3, no extra packages)"""
import csv, re, sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
FIELDS = ["case_id", "voltage_v", "resistance_ohm", "tolerance_pct", "load_ohm"]
LIMITS = {  # field: (requirement, minimum, maximum, minimum allowed itself)
    "voltage_v": ("R3", 0, 12, False),
    "resistance_ohm": ("R4", 100, 1000, True),
    "load_ohm": ("R5", 100, 1000, True),
    "tolerance_pct": ("R6", 1, 5, True),
}

def check(row, seen):
    """Return a list of failed requirements (empty list = accepted)."""
    errors = [f"R1 {f} missing" for f in FIELDS if not (row.get(f) or "").strip()]
    if errors:
        return errors
    cid = row["case_id"]
    if not re.fullmatch(r"CASE-\d{4}", cid) or cid in seen:
        errors.append("R2 case_id badly formed or repeated")
    for field, (req, low, high, incl) in LIMITS.items():
        try:
            value = float(row[field])
        except ValueError:
            errors.append(f"{req} {field} is not a number")
            continue
        above = value >= low if incl else value > low
        if not (above and value <= high):
            errors.append(f"{req} {field}={row[field]} out of range")
    return errors

def current_ma(row):
    """Nominal series-circuit current in mA: V / (R + R_load)."""
    return 1000 * float(row["voltage_v"]) / (float(row["resistance_ohm"]) + float(row["load_ohm"]))

def describe(row, errors):
    if errors:
        return "Rejected: " + "; ".join(errors)
    return f"Accepted; I = {current_ma(row):.2f} mA"

def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

def main():
    with open(HERE / "practice-data.csv", newline="", encoding="utf-8-sig") as f:
        data = list(csv.DictReader(f))
    seen, out, passed = set(), [], 0
    for row in data:
        errors = check(row, seen)
        seen.add(row["case_id"])
        passed += not errors
        out.append([row[f] for f in FIELDS] +
                   ["" if errors else f"{current_ma(row):.3f}",
                    "FAIL" if errors else "PASS", "; ".join(errors)])
    write_csv(HERE / "output.csv", FIELDS + ["current_ma", "result", "reasons"], out)

    base = data[0]
    tests = [
        ("T01", "Normal input", dict(base), "Accepted; I = 3.18 mA"),
        ("T02", "Missing or empty input", dict(base, voltage_v=""), "Rejected: R1 voltage_v missing"),
        ("T03", "Constraint violation", dict(base, voltage_v="15"), "Rejected: R3 voltage_v=15 out of range"),
    ]
    log = [f"Run: {datetime.now().astimezone().isoformat(timespec='seconds')}",
           f"Python {sys.version.split()[0]}",
           f"Practice records: {len(data)}, passed: {passed}, failed: {len(data) - passed}", ""]
    results = []
    for tid, name, row, expected in tests:
        observed = describe(row, check(row, set()))
        status = "PASS" if observed == expected else "FAIL"
        results.append([tid, name, expected, observed, status, f"evidence/test-log.txt ({tid})"])
        source = "practice data, CASE-0001" if tid == "T01" else "synthetic, modified from CASE-0001"
        log += [f"{tid} {name}", f"  source:   {source}", f"  input:    {row}",
                f"  expected: {expected}", f"  observed: {observed}", f"  result:   {status}", ""]
    write_csv(HERE / "validation.csv",
              ["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"], results)
    (HERE / "evidence").mkdir(exist_ok=True)
    text = "\n".join(log)
    (HERE / "evidence" / "test-log.txt").write_text(text, encoding="utf-8")
    print(text)

if __name__ == "__main__":
    main()
