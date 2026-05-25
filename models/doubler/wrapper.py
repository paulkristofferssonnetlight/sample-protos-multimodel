"""Doubler wrapper — multiplies input.value by 2."""

import json
import os
import sys


def main() -> None:
    inputs = json.loads(os.environ["MODEL_INPUT"])
    result = {"result": float(inputs["value"]) * 2.0}
    print(json.dumps(result))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(json.dumps({"error": f"{type(exc).__name__}: {exc}"}))
        sys.exit(1)
