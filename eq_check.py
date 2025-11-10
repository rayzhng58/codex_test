#!/usr/bin/env python3
"""用于比较两个值是否相等的命令行工具。"""

import argparse
import math
from typing import Any


def coerce(value: str) -> Any:
    """Try to interpret numbers and booleans before falling back to strings."""
    lowered = value.lower()
    if lowered == "true":
        return True
    if lowered == "false":
        return False
    try:
        # Try integers first to keep 1 and 1.0 distinct when intended.
        return int(value)
    except ValueError:
        try:
            return float(value)
        except ValueError:
            return value


def values_equal(a: Any, b: Any) -> bool:
    """Compare arbitrary values with tolerant float handling."""
    if isinstance(a, float) and isinstance(b, float):
        return math.isclose(a, b, rel_tol=1e-9, abs_tol=0.0)
    return a == b


def main() -> None:
    parser = argparse.ArgumentParser(description="比较两个值是否相等。")
    parser.add_argument("left", help="第一个要比较的值")
    parser.add_argument("right", help="第二个要比较的值")
    args = parser.parse_args()

    left_value = coerce(args.left)
    right_value = coerce(args.right)
    equal = values_equal(left_value, right_value)

    status = "相等" if equal else "不相等"
    print(f"{left_value!r} 与 {right_value!r} {status}。")


if __name__ == "__main__":
    main()
