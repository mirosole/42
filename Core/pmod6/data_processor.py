from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        self._data: list[str] = []
        self._rank: int = 0

    def get_remaining(self) -> int:
        return len(self._data)

    def get_processed(self) -> int:
        return self._rank + len(self._data)

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self._data:
            raise IndexError("No data available")

        value: str = self._data.pop(0)
        rank: int = self._rank
        self._rank += 1

        return rank, value


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True

        if isinstance(data, list) and all(
            isinstance(n, (int, float)) for n in data
        ):
            return True

        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        if isinstance(data, list):
            for n in data:
                self._data.append(str(n))
        else:
            self._data.append(str(data))


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True

        if isinstance(data, list) and all(
            isinstance(n, str) for n in data
        ):
            return True

        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if isinstance(data, list):
            self._data.extend(data)
        else:
            self._data.append(data)


class LogProcessor(DataProcessor):

    def _validate_log(self, data: Any) -> bool:
        if not isinstance(data, dict):
            return False

        if "log_level" not in data or "log_message" not in data:
            return False

        return all(
            isinstance(key, str) and isinstance(value, str)
            for key, value in data.items()
        )

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return self._validate_log(data)

        if isinstance(data, list):
            return all(self._validate_log(log) for log in data)

        return False

    def ingest(
        self, data: dict[str, str] | list[dict[str, str]]
    ) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")

        if isinstance(data, list):
            for log in data:
                self._data.append(
                    f"{log['log_level']}: {log['log_message']}"
                )
        else:
            self._data.append(
                f"{data['log_level']}: {data['log_message']}"
            )


def main() -> None:
    print("=== Code Nexus - Data Processor ===")

    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    print("\nTesting Numeric Processor...")
    print(f" Trying to validate input '42': {numeric.validate(42)}")
    print(f" Trying to validate input 'Hello': "
          f"{numeric.validate('Hello')}")

    print(" Test invalid ingestion of string 'foo' "
          "without prior validation:")

    try:
        numeric.ingest("foo")
    except ValueError as e:
        print(f" Got exception: {e}")

    numbers: list[int | float] = [1, 2, 3, 4, 5]

    print(f" Processing data: {numbers}")
    numeric.ingest(numbers)

    print(" Extracting 3 values...")

    for _ in range(3):
        rank, value = numeric.output()
        print(f" Numeric value {rank}: {value}")

    print("\nTesting Text Processor...")
    print(f" Trying to validate input '42': {text.validate(42)}")
    print(f" Trying to validate input 'Hello': "
          f"{text.validate('Hello')}")

    words: list[str] = ["Hello", "Nexus", "World"]

    print(f" Processing data: {words}")
    text.ingest(words)

    print(" Extracting 1 value...")
    rank, value = text.output()
    print(f" Text value {rank}: {value}")

    print("\nTesting Log Processor...")
    print(f" Trying to validate input 'Hello': "
          f"{log.validate('Hello')}")

    logs: list[dict[str, str]] = [
        {
            "log_level": "NOTICE",
            "log_message": "Connection to server"
        },
        {
            "log_level": "ERROR",
            "log_message": "Unauthorized access!!"
        }
    ]

    print(f" Trying to validate logs: {log.validate(logs)}")
    print(f" Processing data: {logs}")
    log.ingest(logs)

    print(" Extracting 2 values...")

    for _ in range(2):
        rank, value = log.output()
        print(f" Log entry {rank}: {value}")


if __name__ == "__main__":
    main()
