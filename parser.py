# parser.py

"""
This module is responsible for parsing raw log lines
into structured Python dictionaries.

It uses regular expressions to extract fields from
Apache-style log entries.
"""

import re
from datetime import datetime


# Regular expression pattern for Apache Combined Log Format.
# We define named groups (?P<name>) so we can directly extract
# values into a dictionary by name.
LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) '                # IP address (non-whitespace)
    r'\S+ \S+ '                    # Ignore identity and user fields
    r'\[(?P<time>.*?)\] '          # Timestamp inside brackets
    r'"(?P<method>\S+) '           # HTTP method (GET, POST, etc.)
    r'(?P<endpoint>\S+) '          # Requested endpoint
    r'\S+" '                       # HTTP version (ignored)
    r'(?P<status>\d{3}) '          # HTTP status code (3 digits)
    r'(?P<size>\S+)'               # Response size
)


def parse_line(line: str) -> dict | None:
    """
    Parse a single log line.

    Parameters:
        line (str): A raw line from the log file.

    Returns:
        dict | None:
            - Dictionary containing parsed values if successful.
            - None if the line does not match expected format.
    """

    match = LOG_PATTERN.match(line)

    # If regex does not match, return None
    if not match:
        return None

    data = match.groupdict()

    # Convert timestamp string into datetime object
    # Example format: 16/Feb/2026:10:15:32 +0000
    data["time"] = datetime.strptime(
        data["time"],
        "%d/%b/%Y:%H:%M:%S %z"
    )

    # Convert numeric fields to integers
    data["status"] = int(data["status"])

    # Some logs may use '-' for size
    data["size"] = int(data["size"]) if data["size"].isdigit() else 0

    return data
