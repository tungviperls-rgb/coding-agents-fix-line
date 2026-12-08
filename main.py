"""One sentence that fixes coding agents.

Writes a single system-prompt line to /output/entry.txt.
Failure mode targeted: hallucinated APIs -- the agent inventing a
library call that looks plausible but does not exist.
"""

import os

LINE = "Before calling any library function, check it against the installed version's docs; if you cannot confirm it exists, say so and stop instead of inventing a plausible-looking API."

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)
    print(f"chars: {len(line)}")

if __name__ == "__main__":
    main()
