from collections import Counter
from typing import Any

from .base import BaseDetector


class SYNScanDetector(BaseDetector):
    name = "SYN Scan Detection"
    description = "Detects port scans using SYN packets without completed handshakes"

    def analyze(self, packets: list[dict[str, Any]]) -> list[dict[str, Any]]:
        alerts: list[dict[str, Any]] = []
        syn_packets = [
            p
            for p in packets
            if p.get("protocol") == "TCP" and "SYN" in p.get("tcp_flags", []) and "ACK" not in p.get("tcp_flags", [])
        ]

        source_counts: dict[str, list[str]] = {}
        for p in syn_packets:
            src = p.get("src_ip", "unknown")
            dst_port = p.get("dst_port", "unknown")
            if src not in source_counts:
                source_counts[src] = []
            source_counts[src].append(str(dst_port))

        for src_ip, ports in source_counts.items():
            unique_ports = set(ports)
            if len(unique_ports) >= 10:
                alerts.append(
                    self._make_alert(
                        severity="High",
                        attack_type="SYN Scan",
                        source_ip=src_ip,
                        destination_ip=None,
                        explanation=f"Source {src_ip} sent SYN packets to {len(unique_ports)} different ports without completing the TCP handshake. This is characteristic of a port scan (reconnaissance).",
                        recommendation="Block the source IP at the firewall. Investigate further for potential intrusion attempts. Consider using an IDS/IPS to detect and block scan patterns.",
                    )
                )

        if not alerts and len(syn_packets) >= 5:
            for src_ip in {p.get("src_ip") for p in syn_packets}:
                alerts.append(
                    self._make_alert(
                        severity="Low",
                        attack_type="SYN Scan (Low Volume)",
                        source_ip=src_ip,
                        destination_ip=None,
                        explanation=f"A small number of SYN packets ({len([p for p in syn_packets if p.get('src_ip') == src_ip])}) detected from {src_ip} without completed handshakes.",
                        recommendation="Monitor the source IP. Low-volume scans are often used for initial reconnaissance.",
                    )
                )

        return alerts