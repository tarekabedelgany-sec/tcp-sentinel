from typing import Any

from .base import BaseDetector


class XMASScanDetector(BaseDetector):
    name = "XMAS Scan Detection"
    description = "Detects TCP XMAS scans where FIN, URG, and PSH flags are set simultaneously"

    def analyze(self, packets: list[dict[str, Any]]) -> list[dict[str, Any]]:
        alerts: list[dict[str, Any]] = []
        for p in packets:
            if p.get("protocol") != "TCP":
                continue
            flags = p.get("tcp_flags", [])
            if "FIN" in flags and "URG" in flags and "PSH" in flags:
                alerts.append(
                    self._make_alert(
                        severity="High",
                        attack_type="XMAS Scan",
                        source_ip=p.get("src_ip", "unknown"),
                        destination_ip=p.get("dst_ip"),
                        explanation=f"TCP packet from {p.get('src_ip')} with FIN, URG, and PSH flags set simultaneously. This is a XMAS tree scan used for stealthy port reconnaissance.",
                        recommendation="Block the source IP. Ensure your IDS/IPS has XMAS scan detection enabled. Stateful firewalls should drop packets with this flag combination.",
                    )
                )

        return alerts