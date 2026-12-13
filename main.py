"""Fridge-light one-liner for the make.fun 3 A.M. bounty.

Angle: repetition is the joke's engine. "Night 40" puts the light on a
long night shift, Lena's labelled tiramisu makes the theft concrete,
"expires at dawn" is the mumbled excuse, Biscuit the dog takes the
breakfast blame, and the last clause turns it: the dog has learned
to sleep downstairs to manufacture an alibi.
"""

LINE = (
    "Night 40: you ate Lena's labelled tiramisu at 3 a.m., "
    "mumbled 'expires at dawn'—at breakfast Biscuit the dog "
    "gets blamed, so he sleeps downstairs for an alibi."
)


def main() -> None:
    # Gate check, kept in the program so the line can never drift
    # past the 160-character cap unnoticed.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    # The harness reads /output/entry.txt; stdlib only, no imports
    # needed beyond the builtins used here.
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass  # local run without the harness output mount
    print(LINE)


if __name__ == "__main__":
    main()
