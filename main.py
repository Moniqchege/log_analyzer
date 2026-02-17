
"""
Entry point for the log analyzer CLI.

This script:
1. Reads a log file line by line (memory efficient).
2. Parses each line.
3. Feeds valid records into the analyzer.
4. Prints summary results.
"""

import argparse
from parser import parse_line
from analyzer import LogAnalyzer


def main():
    """
    Main function executed when script runs.
    """

    # Configure CLI arguments
    parser = argparse.ArgumentParser(
        description="Analyze Apache-style log files."
    )

    parser.add_argument(
        "file",
        help="Path to the log file"
    )

    args = parser.parse_args()

    analyzer = LogAnalyzer()

    # Open file in read mode
    # Using streaming (iterating line by line) avoids loading entire file into memory
    with open(args.file, "r", encoding="utf-8") as f:
        for line in f:
            record = parse_line(line)
            if record:
                analyzer.add_record(record)

    summary = analyzer.summary()

    print("\n===== LOG ANALYSIS SUMMARY =====")
    print(f"Total Requests: {summary['total_requests']}")
    print(f"Unique IPs: {summary['unique_ips']}")
    print(f"Total Data Transferred: {summary['total_data_transferred']} bytes")

    print("\nTop Endpoints:")
    for endpoint, count in summary["top_endpoints"]:
        print(f"{endpoint} → {count}")

    print("\nTop IPs:")
    for ip, count in summary["top_ips"]:
        print(f"{ip} → {count}")

    print("\nStatus Code Distribution:")
    for status, count in summary["status_distribution"].items():
        print(f"{status}: {count}")


if __name__ == "__main__":
    main()
