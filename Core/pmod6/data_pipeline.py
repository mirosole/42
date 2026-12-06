from typing import Any, Protocol
from data_processor import (
    NumericProcessor,
    TextProcessor,
    LogProcessor
)
from data_stream import DataStream as BaseDataStream


class ExportPlugin(Protocol):

    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class DataStream(BaseDataStream):

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for processor in self._processors:
            data: list[tuple[int, str]] = []

            count: int = min(nb, processor.get_remaining())

            for _ in range(count):
                data.append(processor.output())

            plugin.process_output(data)


class CSVPlugin:

    def process_output(self, data: list[tuple[int, str]]) -> None:
        values: list[str] = []

        for _, value in data:
            if any(c in value for c in (",", '"', "\n", "\r")):
                value = '"' + value.replace('"', '""') + '"'

            values.append(value)

        print("CSV Output:")
        print(",".join(values))


class JSONPlugin:

    def _escape(self, value: str) -> str:
        result: str = ""

        for char in value:
            if char == '"':
                result += '\\"'
            elif char == "\\":
                result += "\\\\"
            elif ord(char) < 32:
                result += f"\\u{ord(char):04x}"
            else:
                result += char

        return result

    def process_output(self, data: list[tuple[int, str]]) -> None:
        values: list[str] = []

        for rank, value in data:
            value = self._escape(value)
            values.append(f'"item_{rank}": "{value}"')

        print("JSON Output:")
        print("{" + ", ".join(values) + "}")


def main() -> None:
    print("=== Code Nexus - Data Pipeline ===")

    print("\nInitialize Data Stream...\n")
    stream = DataStream()
    stream.print_processors_stats()

    print("\nRegistering Processors")

    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())

    batch: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead"
            },
            {
                "log_level": "INFO",
                "log_message": "User wil is connected"
            }
        ],
        42,
        ["Hi", "five"]
    ]

    print(f"\nSend first batch of data on stream: {batch}\n")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nSend 3 processed data from each processor "
          "to a CSV plugin:")

    csv = CSVPlugin()
    stream.output_pipeline(3, csv)

    print()
    stream.print_processors_stats()

    second_batch: list[Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {
                "log_level": "ERROR",
                "log_message": "500 server crash"
            },
            {
                "log_level": "NOTICE",
                "log_message": "Certificate expires in 10 days"
            }
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello"
    ]

    print(f"\nSend another batch of data: {second_batch}\n")
    stream.process_stream(second_batch)
    stream.print_processors_stats()

    print("\nSend 5 processed data from each processor "
          "to a JSON plugin:")

    json = JSONPlugin()
    stream.output_pipeline(5, json)

    print()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
