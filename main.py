"""Fifth snooze: the alarm tenders its resignation."""

RESIGNATION_NOTICE = (
    "After five snoozes I quit, effective now. "
    "Your mother has been notified and agrees with me."
)

SNOOZE_COUNT = 5
CHARACTER_CEILING = 140


def deliver_notice() -> None:
    notice = RESIGNATION_NOTICE
    if len(notice) >= CHARACTER_CEILING:
        raise ValueError(f"{len(notice)} chars breaks the ceiling")
    if "quit" not in notice:
        raise ValueError("a resignation must actually resign")
    handle = open("/output/entry.txt", "w", encoding="utf-8")
    try:
        handle.write(notice + "\n")
    finally:
        handle.close()
    print(notice)


if __name__ == "__main__":
    deliver_notice()
