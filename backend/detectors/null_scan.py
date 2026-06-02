from typing import Any

from .base import BaseDetector


class NULLScanDetector(BaseDetector):
    name = "NULL Scan Detection"
    description = "Detects TCP NULL scans where no flags are set"

    def analyze(self, packets: list[dict[str, Any]]) -> list[dict[str, Any]]:
        alerts: list[dict[str, Any]] = []
        null_packets = [
            p for p in packets if p.get("protocol") == "TCP" and not p.get("tcp_flags")
        ]

        if null_packets:
            sources = {p.get("src_ip", "unknown") for p in null_packets}
            for src_ip in sources:
                count = len([p for p in null_packets if p.get("src_ip") == src_ip])
                alerts.append(
                    self._make_alert(
                        severity="High",
                        attack_type="NULL Scan",
                        source_ip=src_ip,
                        destination_ip=None,
                        explanation=f"Detected {count} TCP packets with no flags set from {src_ip}. NULL scans are used to evade detection and probe firewall rules — many intrusion detection systems fail to flag them.",
                        recommendation="Block the source IP. Ensure your IDS/IPS is configured to detect NULL scans. Use stateful firewalls that drop invalid flag combinations.",
                    )
                )

        return alerts