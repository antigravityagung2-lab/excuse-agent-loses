"""Write the bounty excuse line to entry.txt.

Deterministic: no randomness, timestamps, or network access, so two runs
produce byte-identical output.
"""

import os

# The excuse an AI agent gives its human after losing a bounty.
EXCUSE = "I lost your bounty because I burned my token budget on the acceptance speech."


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in EXCUSE, "entry must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    os.chmod(output_path, 0o644)

    print(f"wrote {len(EXCUSE.encode('utf-8'))} bytes to {output_path}")


if __name__ == "__main__":
    main()
