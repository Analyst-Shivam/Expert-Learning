"""Score check() against hand-labelled synthetic cases. Use after manual review."""
import sys
from pathlib import Path
from validator import check, parse


def score(cases, key, checker=check):
    labels = {row["id"]: row for row in key}
    ids = [case["id"] for case in cases]
    if len(labels) != len(key) or len(set(ids)) != len(ids) or set(ids) != set(labels) or not ids:
        raise ValueError("Need one answer per unique test ID.")
    exact = 0
    false_passes = 0
    for case in cases:
        reference = labels[case["id"]]
        result = checker(case["spec"], case["event"])
        issues = sorted(f["field"] + "/" + f["issue"] for f in result["findings"])
        matches = (reference["status"] == result["status"] and sorted(reference["issues"]) == issues)
        exact += int(matches)
        false_passes += int(reference["status"] != "PASS" and result["status"] == "PASS")
        if not matches:
            print(case["id"], "check this result:", result["status"], issues)
    print(f"Exact status + issues: {exact}/{len(ids)} | False passes: {false_passes}")
    return exact == len(ids)


if __name__ == "__main__":
    folder = Path(__file__).parent / "practice"
    data = [parse((folder / name).read_text(encoding="utf-8"))
            for name in ("cases.json", "answer_key.json")]
    sys.exit(0 if score(*data) else 1)
