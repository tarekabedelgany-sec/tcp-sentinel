from collections import Counter
from typing import Any

from .base import BaseDetector


class SYNFloodDetector(BaseDetector):
    name = "SYN Flood Detection"
    description = "Detects SYN flood DoS attacks based on high SYN packet volume"

    def analyze(self, packets: list[dict[str, Any]]) -> list[dict[str, Any]]:
        alerts: list[dict[str, Any]] = []
        syn_packets = [
            p
            for p in packets
            if p.get("protocol") == "TCP" and "SYN" in p.get("tcp_flags", []) and "ACK" not in p.get("tcp_flags", [])
        ]

        if len(syn_packets) >= 100:
            source_counts = Counter(p.get("src_ip", "unknown") for p in syn_packets)
            top_source = source_counts.most_common(1)[0] if source_counts else ("unknown", 0)

            alerts.append(
                self._make_alert(
                    severity="Critical",
                    attack_type="SYN Flood",
                    source_ip=top_source[0],
                    destination_ip=None,
                    explanation=f"Detected {len(syn_packets)} SYN packets in the capture ({top_source[1]} from {top_source[0]}). This volume is characteristic of a SYN flood DoS attack attempting to exhaust server connection resources.",
                    recommendation="Immediately block offending source IPs. Enable SYN cookies on the target server. Deploy a rate-limiting firewall or DDoS mitigation service.",
                )
            )
        elif len(syn_packets) >= 30:
            source_counts = Counter(p.get("src_ip", "unknown") for p in syn_packets)
            top_source = source_counts.most_common(1)[0] if source_counts else ("unknown", 0)

            alerts.append(
                self._make_alert(
                    severity="Medium",
                    attack_type="SYN Flood (Elevated)",
                    source_ip=top_source[0],
                    destination_ip=None,
                    explanation=f"Detected {len(syn_packets)} SYN packets ({top_source[1]} from {top_source[0]}). Elevated SYN traffic may indicate the beginning of a DoS attack.",
                    recommendation="Monitor traffic closely. Consider rate-limiting SYN packets and enabling SYN cookies.",
                )
            )

        return alerts