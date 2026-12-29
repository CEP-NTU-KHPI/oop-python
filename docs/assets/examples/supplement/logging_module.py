from datetime import datetime
from pathlib import Path


class LoggingModule:
    def __init__(self, log_folder):
        self.log_folder = Path(log_folder)

    def print_to_log(self, message: str) -> None:
        """Додає один запис до журналу тестів."""
        stamp = datetime.now().isoformat(timespec="microseconds")
        try:
            with (self.log_folder / "internal.log").open("a", encoding="utf-8") as stream:
                print(f"[{stamp}] {message}", file=stream)
        except OSError as error:
            print(error)
            print(message)


if __name__ == "__main__":
    logger = LoggingModule(".")
    logger.print_to_log("Початок тесту")
