"""
data_processor.py
-----------------
Reads user records from a CSV file, validates and normalises the data,
generates a summary report, and serialises the result to JSON.
"""

import json
import datetime
from dataclasses import dataclass, field
from typing import List


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

@dataclass
class UserRecord:
    """Represents a single user entry parsed from the CSV source."""

    name: str
    age: int
    email: str


# ---------------------------------------------------------------------------
# Parsing / validation
# ---------------------------------------------------------------------------

class CsvUserParser:
    """Responsible for reading and parsing a CSV file into UserRecord objects.

    Each CSV row must follow the format: name,age,email
    """

    def parse(self, file_path: str) -> List[UserRecord]:
        """Parse a CSV file and return a list of validated UserRecord instances.

        Args:
            file_path: Absolute or relative path to the CSV file.

        Returns:
            A list of UserRecord objects with sanitised field values.
        """
        records: List[UserRecord] = []
        with open(file_path, "r", encoding="utf-8") as fh:
            for raw_line in fh:
                line = raw_line.strip()
                if not line:
                    continue
                record = self._parse_line(line)
                if record is not None:
                    records.append(record)
        return records

    def _parse_line(self, line: str) -> UserRecord | None:
        """Parse a single CSV line into a UserRecord.

        Args:
            line: A non-empty, stripped CSV line.

        Returns:
            A UserRecord on success, or None if the line is malformed.
        """
        parts = line.split(",")
        if len(parts) < 3:
            return None

        name = parts[0].strip()
        age = self._sanitise_age(parts[1].strip())
        email = self._sanitise_email(parts[2].strip())
        return UserRecord(name=name, age=age, email=email)

    @staticmethod
    def _sanitise_age(raw: str) -> int:
        """Convert a raw age string to a non-negative integer.

        Args:
            raw: The raw string representation of the age.

        Returns:
            A non-negative integer age value (defaults to 0 on parse failure).
        """
        try:
            return max(0, int(raw))
        except ValueError:
            return 0

    @staticmethod
    def _sanitise_email(raw: str) -> str:
        """Return the email if it contains an '@' sign, otherwise an empty string.

        Args:
            raw: The raw email string.

        Returns:
            A valid-looking email string, or an empty string if invalid.
        """
        return raw if "@" in raw else ""


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------

class UserReportGenerator:
    """Generates a summary report for a collection of UserRecord objects."""

    def generate(self, records: List[UserRecord]) -> None:
        """Print a summary report to stdout.

        The report includes the generation timestamp, total record count,
        average age, and the number of records with invalid e-mail addresses.

        Args:
            records: The list of UserRecord objects to summarise.
        """
        total_records = len(records)
        average_age = (
            sum(r.age for r in records) / total_records if total_records > 0 else 0
        )
        invalid_email_count = sum(1 for r in records if not r.email)
        timestamp = datetime.datetime.now().isoformat(timespec="seconds")

        print(f"Report generated at : {timestamp}")
        print(f"Total records       : {total_records}")
        print(f"Average age         : {average_age:.1f}")
        print(f"Invalid emails      : {invalid_email_count}")


# ---------------------------------------------------------------------------
# Persistence
# ---------------------------------------------------------------------------

class JsonUserExporter:
    """Serialises UserRecord objects to a JSON file."""

    def export(self, records: List[UserRecord], output_path: str) -> None:
        """Write the records to a JSON file.

        Args:
            records: The list of UserRecord objects to serialise.
            output_path: Destination path for the JSON file.
        """
        payload = [vars(record) for record in records]
        with open(output_path, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, indent=2)
        print(f"Saved {len(records)} record(s) to '{output_path}'.")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    """Orchestrate parsing, reporting, and exporting of user data."""
    input_path = "users.csv"
    output_path = "users.json"

    parser = CsvUserParser()
    records = parser.parse(input_path)

    reporter = UserReportGenerator()
    reporter.generate(records)

    exporter = JsonUserExporter()
    exporter.export(records, output_path)


if __name__ == "__main__":
    main()
