"""Compare requested IDs with IDs independently checked in a resulting artefact."""

import argparse
from collections import Counter
import json
from pathlib import Path
import sys


def read_ids(path):
    with path.open(encoding="utf-8-sig") as handle:
        return [value for line in handle if (value := line.strip())]


def duplicates(values):
    return [key for key, count in Counter(values).items() if count > 1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("expected", type=Path, help="one requested ID per line, fixed before checking")
    parser.add_argument("observed", type=Path, help="one ID per verified output, including repetitions")
    args = parser.parse_args()
    try:
        expected = read_ids(args.expected)
        observed = read_ids(args.observed)
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    repeated_requests = duplicates(expected)
    if not expected:
        parser.error("The expected inventory is empty. Supply the intended IDs.")
    if repeated_requests:
        parser.error("Ambiguous expected inventory. Repeated IDs: " + ", ".join(repeated_requests))
    requested = set(expected)
    found = set(observed)
    missing = [key for key in expected if key not in found]
    unexpected = list(dict.fromkeys(key for key in observed if key not in requested))
    repeated_results = duplicates(observed)
    result = {"requested_count": len(expected), "matched_unique": len(requested & found),
              "missing": missing, "unexpected": unexpected, "repeated_in_output": repeated_results}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if missing or unexpected or repeated_results else 0


if __name__ == "__main__":
    sys.exit(main())
