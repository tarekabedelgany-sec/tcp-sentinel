import random
import time
from typing import Any


def generate_mock_packets(count: int = 500) -> list[dict[str, Any]]:
    """Generate realistic mock packet data for demo purposes."""
    packets: list[dict[str, Any]] = []
    protocols = ["TCP", "UDP", "DNS", "ARP"]
    weights = [0.5, 0.2, 0.15, 0.15]

    internal_ips = ["192.168.1.1", "192.168.1.10", "192.168.1.100", "192.168.1.105", "10.0.0.1", "10.0.0.5"]
    external_ips = [
        "45.33.32.156",
        "104.16.132.229",
        "142.250.80.46",
        "203.0.113.5",
        "198.51.100.7",
        "185.220.101.42",
        "91.121.87.34",
        "23.21.126.66",
        "172.217.14.14",
        "8.8.8.8",
    ]
    attacker_ips = ["198.51.100.99", "45.33.32.200", "91.121.87.34"]
    ports = [22, 80, 443, 8080, 8443, 3306, 5432, 53, 123, 3389]

    base_time = time.time() - 3600

    # Generate normal traffic
    for i in range(count - 50):
        proto = random.choices(protocols, weights=weights, k=1)[0]
        src = random.choice(internal_ips + external_ips)
        dst = random.choice(external_ips + internal_ips)

        packet: dict[str, Any] = {
            "src_ip": src,
            "dst_ip": dst,
            "protocol": proto,
            "src_port": random.choice(ports) if proto in ["TCP", "UDP"] else 0,
            "dst_port": random.choice(ports) if proto in ["TCP", "UDP"] else 0,
            "tcp_flags": [],
            "dns_query": "",
            "arp_info": {},
            "timestamp": base_time + i * 2,
        }

        if proto == "TCP":
            packet["tcp_flags"] = random.choice(
                [["SYN", "ACK"], ["PSH", "ACK"], ["ACK"], ["SYN"], ["FIN", "ACK"]]
            )
        elif proto == "DNS":
            domains = ["google.com", "github.com", "stackoverflow.com", "example.org", "youtube.com"]
            packet["dns_query"] = random.choice(domains)
            packet["dst_port"] = 53
        elif proto == "ARP":
            packet["arp_info"] = {
                "op": random.choice([1, 2]),
                "sender_ip": src,
                "sender_mac": f"00:1a:2b:{random.randint(0x10, 0xff):02x}:{random.randint(0x10, 0xff):02x}:{random.randint(0x10, 0xff):02x}",
                "target_ip": dst,
                "target_mac": f"00:1a:2b:{random.randint(0x10, 0xff):02x}:{random.randint(0x10, 0xff):02x}:{random.randint(0x10, 0xff):02x}",
            }

        packets.append(packet)

    # Inject attack patterns

    # SYN scan from attacker
    for i in range(25):
        packets.append({
            "src_ip": "198.51.100.99",
            "dst_ip": "192.168.1.100",
            "protocol": "TCP",
            "src_port": random.randint(40000, 60000),
            "dst_port": random.choice([21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3389, 8080, 8443]),
            "tcp_flags": ["SYN"],
            "dns_query": "",
            "arp_info": {},
            "timestamp": base_time + 2000 + i * 0.1,
        })

    # SYN flood from attacker
    for i in range(60):
        packets.append({
            "src_ip": random.choice(attacker_ips),
            "dst_ip": "192.168.1.100",
            "protocol": "TCP",
            "src_port": random.randint(10000, 65000),
            "dst_port": 80,
            "tcp_flags": ["SYN"],
            "dns_query": "",
            "arp_info": {},
            "timestamp": base_time + 2200 + i * 0.05,
        })

    # NULL scan packets
    for _ in range(8):
        packets.append({
            "src_ip": "45.33.32.200",
            "dst_ip": "192.168.1.105",
            "protocol": "TCP",
            "src_port": random.randint(30000, 50000),
            "dst_port": random.choice([22, 443, 8443, 8080]),
            "tcp_flags": [],
            "dns_query": "",
            "arp_info": {},
            "timestamp": base_time + 2400 + random.random() * 10,
        })

    # FIN scan packets
    for _ in range(6):
        packets.append({
            "src_ip": "91.121.87.34",
            "dst_ip": "192.168.1.10",
            "protocol": "TCP",
            "src_port": random.randint(20000, 40000),
            "dst_port": random.choice([22, 443, 3306]),
            "tcp_flags": ["FIN"],
            "dns_query": "",
            "arp_info": {},
            "timestamp": base_time + 2500 + random.random() * 5,
        })

    # XMAS scan packets
    for _ in range(4):
        packets.append({
            "src_ip": "198.51.100.99",
            "dst_ip": "10.0.0.5",
            "protocol": "TCP",
            "src_port": random.randint(30000, 60000),
            "dst_port": random.choice([22, 80, 443]),
            "tcp_flags": ["FIN", "URG", "PSH"],
            "dns_query": "",
            "arp_info": {},
            "timestamp": base_time + 2600 + random.random() * 8,
        })

    # ARP spoofing
    for mac_suffix in ["aa:bb:cc", "dd:ee:ff"]:
        packets.append({
            "src_ip": "192.168.1.1",
            "dst_ip": "192.168.1.255",
            "protocol": "ARP",
            "src_port": 0,
            "dst_port": 0,
            "tcp_flags": [],
            "dns_query": "",
            "arp_info": {
                "op": 2,
                "sender_ip": "192.168.1.1",
                "sender_mac": f"00:11:22:{mac_suffix}",
                "target_ip": "192.168.1.100",
                "target_mac": "ff:ff:ff:ff:ff:ff",
            },
            "timestamp": base_time + 2700 + random.random() * 5,
        })

    # DNS anomalies (suspicious domains + high volume)
    suspicious = ["c2.pwned.net", "data-exfil.attacker.net", "evil.xyz"]
    for domain in suspicious:
        for _ in range(12):
            packets.append({
                "src_ip": "10.0.0.5",
                "dst_ip": "8.8.8.8",
                "protocol": "DNS",
                "src_port": random.randint(30000, 60000),
                "dst_port": 53,
                "tcp_flags": [],
                "dns_query": domain,
                "arp_info": {},
                "timestamp": base_time + 2800 + random.random() * 30,
            })

    return packets


def generate_mock_alerts() -> list[dict[str, Any]]:
    """Generate alerts corresponding to the mock attacks."""
    return [
        {
            "severity": "High",
            "attack_type": "SYN Scan",
            "source_ip": "198.51.100.99",
            "destination_ip": "192.168.1.100",
            "explanation": "Source 198.51.100.99 sent SYN packets to 13 different ports without completing the TCP handshake. This is characteristic of a port scan (reconnaissance).",
            "recommendation": "Block the source IP at the firewall. Investigate further for potential intrusion attempts.",
            "timestamp": "2024-01-15T10:33:20",
        },
        {
            "severity": "Critical",
            "attack_type": "SYN Flood",
            "source_ip": "91.121.87.34",
            "destination_ip": "192.168.1.100",
            "explanation": "Detected 60 SYN packets from attacker IPs directed at port 80. This volume is characteristic of a SYN flood DoS attack.",
            "recommendation": "Immediately block offending source IPs. Enable SYN cookies on the target server.",
            "timestamp": "2024-01-15T10:36:40",
        },
        {
            "severity": "High",
            "attack_type": "NULL Scan",
            "source_ip": "45.33.32.200",
            "destination_ip": "192.168.1.105",
            "explanation": "Detected 8 TCP packets with no flags set. NULL scans evade some IDS systems and probe firewall rules.",
            "recommendation": "Block the source IP. Ensure your IDS/IPS is configured to detect NULL scans.",
            "timestamp": "2024-01-15T10:40:00",
        },
        {
            "severity": "High",
            "attack_type": "FIN Scan",
            "source_ip": "91.121.87.34",
            "destination_ip": "192.168.1.10",
            "explanation": "Detected 6 TCP packets with only the FIN flag set. FIN scans are stealth reconnaissance techniques.",
            "recommendation": "Block the source IP. Configure firewalls to track and drop invalid flag combinations.",
            "timestamp": "2024-01-15T10:41:40",
        },
        {
            "severity": "High",
            "attack_type": "XMAS Scan",
            "source_ip": "198.51.100.99",
            "destination_ip": "10.0.0.5",
            "explanation": "TCP packets with FIN, URG, and PSH flags set simultaneously. This is a XMAS tree scan for stealthy port reconnaissance.",
            "recommendation": "Block the source IP. Ensure IDS/IPS has XMAS scan detection enabled.",
            "timestamp": "2024-01-15T10:43:20",
        },
        {
            "severity": "Critical",
            "attack_type": "ARP Spoofing",
            "source_ip": "192.168.1.1",
            "destination_ip": "N/A",
            "explanation": "IP 192.168.1.1 associated with multiple MAC addresses (00:11:22:aa:bb:cc, 00:11:22:dd:ee:ff). Indicates ARP cache poisoning.",
            "recommendation": "Use static ARP entries for critical hosts. Enable dynamic ARP inspection.",
            "timestamp": "2024-01-15T10:45:00",
        },
        {
            "severity": "High",
            "attack_type": "DNS Anomaly (Suspicious Domain)",
            "source_ip": "10.0.0.5",
            "destination_ip": "8.8.8.8",
            "explanation": "DNS queries to known malicious domains: c2.pwned.net, data-exfil.attacker.net, evil.xyz. May indicate C2 communication or data exfiltration.",
            "recommendation": "Block domains at DNS level. Investigate source host for malware.",
            "timestamp": "2024-01-15T10:46:40",
        },
        {
            "severity": "Medium",
            "attack_type": "DNS Anomaly (High Volume)",
            "source_ip": "10.0.0.5",
            "destination_ip": "8.8.8.8",
            "explanation": "Excessive DNS queries (12+) to c2.pwned.net. Could indicate DNS tunneling or DGA beaconing.",
            "recommendation": "Investigate source IP. Monitor DNS logs for tunneling patterns.",
            "timestamp": "2024-01-15T10:47:00",
        },
    ]


def generate_mock_summary() -> dict[str, Any]:
    """Generate a summary matching the mock packets."""
    return {
        "total_packets": 631,
        "protocols": {
            "TCP": 420,
            "UDP": 95,
            "DNS": 72,
            "ARP": 44,
        },
        "top_source_ips": [
            {"ip": "198.51.100.99", "count": 156},
            {"ip": "192.168.1.100", "count": 89},
            {"ip": "10.0.0.5", "count": 72},
            {"ip": "91.121.87.34", "count": 48},
            {"ip": "192.168.1.1", "count": 44},
            {"ip": "45.33.32.200", "count": 35},
            {"ip": "142.250.80.46", "count": 28},
            {"ip": "104.16.132.229", "count": 22},
            {"ip": "8.8.8.8", "count": 18},
            {"ip": "192.168.1.10", "count": 15},
        ],
        "top_destination_ports": [
            {"port": 80, "count": 185},
            {"port": 443, "count": 95},
            {"port": 53, "count": 72},
            {"port": 22, "count": 44},
            {"port": 8080, "count": 28},
            {"port": 8443, "count": 18},
            {"port": 3306, "count": 12},
            {"port": 3389, "count": 8},
            {"port": 21, "count": 6},
            {"port": 25, "count": 4},
        ],
    }


def mock_full_response() -> dict[str, Any]:
    return {
        "success": True,
        "demo": True,
        "message": "Showing demo data — upload a real .pcap file for live analysis.",
        "summary": generate_mock_summary(),
        "alerts": generate_mock_alerts(),
    }