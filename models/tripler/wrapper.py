"""Tripler wrapper — multiplies input.value by 3."""

import json
import os
import sys


def main() -> None:
    inputs = json.loads(os.environ["MODEL_INPUT"])
    result = {"result": float(inputs["value"]) * 3.0}
    print(json.dumps(result))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(json.dumps({"error": f"{type(exc).__name__}: {exc}"}))
        sys.exit(1)
