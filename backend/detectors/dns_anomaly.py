from typing import Any

from .base import BaseDetector


class DNSAnomalyDetector(BaseDetector):
    name = "DNS Anomaly Detection"
    description = "Detects suspicious DNS queries and tunneling attempts"

    suspicious_domains = [
        "suspicious.example.com",
        "malware.test.org",
        "c2.pwned.net",
        "evil.xyz",
        "phishing.attempt.com",
        "data-exfil.attacker.net",
        "tunnel.dns.attacker.io",
    ]

    def analyze(self, packets: list[dict[str, Any]]) -> list[dict[str, Any]]:
        alerts: list[dict[str, Any]] = []
        dns_packets = [p for p in packets if p.get("protocol") == "DNS"]

        query_count: dict[str, int] = {}
        for p in dns_packets:
            query = p.get("dns_query", "")
            src = p.get("src_ip", "unknown")
            if query:
                query_count[query] = query_count.get(query, 0) + 1

                if any(bad in query.lower() for bad in self.suspicious_domains):
                    alerts.append(
                        self._make_alert(
                            severity="High",
                            attack_type="DNS Anomaly (Suspicious Domain)",
                            source_ip=src,
                            destination_ip=p.get("dst_ip"),
                            explanation=f"DNS query to suspicious domain: {query}. This may indicate malware communication with a command-and-control server or a phishing attempt.",
                            recommendation="Block the domain at the DNS level. Investigate the source host for malware. Implement DNS filtering and threat intelligence feeds.",
                        )
                    )

        for query, count in query_count.items():
            if count >= 20:
                source = next(
                    (p.get("src_ip") for p in dns_packets if p.get("dns_query") == query),
                    "unknown",
                )
                alerts.append(
                    self._make_alert(
                        severity="Medium",
                        attack_type="DNS Anomaly (High Volume)",
                        source_ip=source,
                        destination_ip=None,
                        explanation=f"Excessive DNS queries ({count}) to {query}. This could indicate DNS tunneling for data exfiltration or a DGA (Domain Generation Algorithm) beacon.",
                        recommendation="Investigate the source IP. Monitor DNS logs for tunneling patterns. Implement egress filtering on DNS traffic.",
                    )
                )

        return alerts