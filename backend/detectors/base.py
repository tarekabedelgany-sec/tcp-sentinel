from typing import Any


class BaseDetector:
    """Base class for all attack detectors."""

    name: str = "Base Detector"
    description: str = ""

    def analyze(self, packets: list[dict[str, Any]]) -> list[dict[str, Any]]:
        """Run detection logic on parsed packets and return alerts."""
        raise NotImplementedError

    @staticmethod
    def _make_alert(
        severity: str,
        attack_type: str,
        source_ip: str,
        destination_ip: str | None,
        explanation: str,
        recommendation: str,
        timestamp: str | None = None,
    ) -> dict[str, Any]:
        return {
            "severity": severity,
            "attack_type": attack_type,
            "source_ip": source_ip,
            "destination_ip": destination_ip or "N/A",
            "explanation": explanation,
            "recommendation": recommendation,
            "timestamp": timestamp or "",
        }