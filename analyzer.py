"""
This module handles aggregation and statistical analysis
of parsed log entries.
"""

from collections import Counter

class LogAnalyzer:
    """
    LogAnalyzer stores and processes parsed log records.

    It maintains internal counters for:
    - Requests per endpoint
    - Requests per IP
    - Status code distribution
    - Total data transferred
    """

    def __init__(self):
        # Counter counts occurrences automatically.
        self.endpoint_counts = Counter()
        self.ip_counts = Counter()
        self.status_counts = Counter()
        self.total_bytes = 0
        self.total_requests = 0

    def add_record(self, record: dict):
        """
        Add a parsed log record to internal statistics.

        Parameters:
            record (dict): Parsed log dictionary.
        """

        self.total_requests += 1

        self.endpoint_counts[record["endpoint"]] += 1
        self.ip_counts[record["ip"]] += 1
        self.status_counts[record["status"]] += 1
        self.total_bytes += record["size"]

    def summary(self) -> dict:
         """
        Generate a summary of collected statistics.

        Returns:
            dict: Aggregated metrics.
        """
         
         return {
            "total_requests": self.total_requests,
            "unique_ips": len(self.ip_counts),
            "total_data_transferred": self.total_bytes,
            "top_endpoints": self.endpoint_counts.most_common(5),
            "top_ips": self.ip_counts.most_common(5),
            "status_distribution": dict(self.status_counts),
        }