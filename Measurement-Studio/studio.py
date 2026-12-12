"""Run with Python 3.9+ and no third-party packages."""
import argparse
import json
import sys
from pathlib import Path
from validator import check, parse

SAMPLES = Path(__file__).resolve().parent / "samples"


def read(path):
    if path == "-":
        text = sys.stdin.read(1_000_001)
    else:
        with Path(path).open(encoding="utf-8-sig") as source:
            text = source.read(1_000_001)
    if len(text) > 1_000_000:
        raise ValueError("Use one small event per file (up to 1 million characters).")
    return parse(text)


def main():
    parser = argparse.ArgumentParser(description="Check one synthetic Amplitude-style event.")
    parser.add_argument("--spec", default=str(SAMPLES / "spec.json"), help="Expected event specification")
    parser.add_argument("--event", default=str(SAMPLES / "capture.json"), help="Observed event, or - for stdin")
    parser.add_argument("--json", action="store_true", help="Print the structured result")
    args = parser.parse_args()
    try:
        spec = read(args.spec)
        result = check(spec, read(args.event))
    except (OSError, ValueError, RecursionError) as exc:
        print(f"INPUT ERROR | {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Measurement Studio   /   {spec['event_type']}   /   {result['status']}")
        for row in result["findings"]:
            print("  {field} | {issue} | expected {expected} | observed {observed}".format(**row))
        print("Only the supplied event name, fields and types were checked.")
    return {"PASS": 0, "FAIL": 1, "REVIEW": 3}[result["status"]]


if __name__ == "__main__":
    sys.exit(main())
