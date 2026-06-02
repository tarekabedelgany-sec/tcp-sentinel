from collections import defaultdict
from typing import Any

from .base import BaseDetector


class ARPSpoofingDetector(BaseDetector):
    name = "ARP Spoofing Detection"
    description = "Detects ARP spoofing attacks by identifying IP-MAC mismatches"

    def analyze(self, packets: list[dict[str, Any]]) -> list[dict[str, Any]]:
        alerts: list[dict[str, Any]] = []
        arp_packets = [p for p in packets if p.get("protocol") == "ARP"]

        ip_to_macs: dict[str, set[str]] = defaultdict(set)
        for p in arp_packets:
            arp_info = p.get("arp_info", {})
            if arp_info.get("op") == 2:  # Reply
                ip = arp_info.get("sender_ip", "")
                mac = arp_info.get("sender_mac", "")
                if ip and mac:
                    ip_to_macs[ip].add(mac)

        for ip, macs in ip_to_macs.items():
            if len(macs) > 1:
                alerts.append(
                    self._make_alert(
                        severity="Critical",
                        attack_type="ARP Spoofing",
                        source_ip=ip,
                        destination_ip=None,
                        explanation=f"IP address {ip} is associated with multiple MAC addresses: {', '.join(macs)}. This indicates an ARP spoofing attack where an attacker is poisoning the ARP cache to intercept traffic.",
                        recommendation="Use static ARP entries for critical hosts. Enable ARP spoofing detection on your network switch. Consider using DHCP snooping and dynamic ARP inspection (DAI).",
                    )
                )

        return alerts