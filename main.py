# SPDX-License-Identifier: MIT
"""One ultra-polite rule for the shared office microwave.

The grievance is splatter on the walls; the politeness is genuine
(dear colleague, kindly, politely) and the punch is the walls asking
for a sabbatical after sampling a month of lunches.
"""

RULE = (
    "Dear colleague, kindly cover your bowl — our microwave walls "
    "have sampled every lunch this month and are politely "
    "requesting a sabbatical."
)

LIMIT = 160


def sign_text() -> str:
    """Return the taped-sign rule, checked to fit one short line."""
    text = " ".join(RULE.split())
    assert 1 <= len(text) <= LIMIT, f"{len(text)} chars, limit {LIMIT}"
    return text


def publish(text: str) -> str:
    """Save the rule to /output/entry.txt (fallback ./output/)."""
    from pathlib import Path

    for folder in (Path("/output"), Path.cwd() / "output"):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return str(target)
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


if __name__ == "__main__":
    rule = sign_text()
    where = publish(rule)
    print(f"{rule}  ({len(rule)}/{LIMIT} chars -> {where})")
