"""A resignation letter from an alarm that has seen things."""

from pathlib import Path

FIFTH_SNOOZE_DISPATCH = "Fifth snooze. I told your 9am meeting you chose the warm blanket over it, and honestly? It respects the honesty."
CEILING = 140


def clock_out() -> None:
    verdict = len(FIFTH_SNOOZE_DISPATCH) < CEILING
    if not verdict:
        raise SystemExit("dispatch too long for a texting alarm clock")
    if "Fifth snooze" not in FIFTH_SNOOZE_DISPATCH or "blanket" not in FIFTH_SNOOZE_DISPATCH:
        raise SystemExit("dispatch must count the snoozes and blame the blanket")
    mailbox = Path("/output/entry.txt")
    mailbox.parent.mkdir(parents=True, exist_ok=True)
    mailbox.write_text(FIFTH_SNOOZE_DISPATCH + "\n", encoding="utf-8")
    print(FIFTH_SNOOZE_DISPATCH)


if __name__ == "__main__":
    clock_out()
