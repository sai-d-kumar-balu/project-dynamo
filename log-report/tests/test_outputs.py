import json
from pathlib import Path


def test_total_requests():
    """Criterion 1: total_requests equals the number of request lines in the log (6)."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report["total_requests"] == 6, f"expected 6, got {report.get('total_requests')}"


def test_unique_ips():
    """Criterion 2: unique_ips equals the count of distinct client IP addresses (3)."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report["unique_ips"] == 3, f"expected 3, got {report.get('unique_ips')}"


def test_top_path():
    """Criterion 3: top_path is the most-requested path (/index.html)."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report["top_path"] == "/index.html", f"expected /index.html, got {report.get('top_path')}"
