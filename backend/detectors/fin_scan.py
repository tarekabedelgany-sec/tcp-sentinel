from typing import Any

from .base import BaseDetector


class FINScanDetector(BaseDetector):
    name = "FIN Scan Detection"
    description = "Detects TCP FIN scans used for stealth reconnaissance"

    def analyze(self, packets: list[dict[str, Any]]) -> list[dict[str, Any]]:
        alerts: list[dict[str, Any]] = []
        fin_packets = [
            p
            for p in packets
            if p.get("protocol") == "TCP"
            and p.get("tcp_flags")
            and len(p.get("tcp_flags", [])) == 1
            and "FIN" in p.get("tcp_flags", [])
        ]

        if fin_packets:
            sources = {p.get("src_ip", "unknown") for p in fin_packets}
            for src_ip in sources:
                count = len([p for p in fin_packets if p.get("src_ip") == src_ip])
                alerts.append(
                    self._make_alert(
                        severity="High",
                        attack_type="FIN Scan",
                        source_ip=src_ip,
                        destination_ip=None,
                        explanation=f"Detected {count} TCP packets with only the FIN flag set from {src_ip}. FIN scans are stealth reconnaissance techniques that can bypass some firewall rules.",
                        recommendation="Block the source IP. Configure firewalls to track and drop invalid flag combinations. Use an IDS with FIN scan detection rules.",
                    )
                )

        return alerts