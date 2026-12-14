"""Write one alarm-clock excuse line to /output/entry.txt."""

import os

LINE = (
    "You slammed snooze so hard my battery filed a restraining order, "
    "so at 7 A.M. I was legally required to stay nine minutes away."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
