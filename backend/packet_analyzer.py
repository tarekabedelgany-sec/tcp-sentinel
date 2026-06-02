from typing import Any


def extract_packet_info(scapy_packet: Any) -> dict[str, Any]:
    """Extract structured information from a Scapy packet."""
    info: dict[str, Any] = {
        "src_ip": "",
        "dst_ip": "",
        "protocol": "",
        "src_port": 0,
        "dst_port": 0,
        "tcp_flags": [],
        "dns_query": "",
        "arp_info": {},
        "timestamp": "",
    }

    try:
        info["timestamp"] = str(scapy_packet.time) if hasattr(scapy_packet, "time") else ""
    except Exception:
        pass

    if scapy_packet.haslayer("IP"):
        ip_layer = scapy_packet.getlayer("IP")
        info["src_ip"] = str(ip_layer.src)
        info["dst_ip"] = str(ip_layer.dst)
        proto = ip_layer.proto

        if proto == 6:
            info["protocol"] = "TCP"
            if scapy_packet.haslayer("TCP"):
                tcp = scapy_packet.getlayer("TCP")
                info["src_port"] = tcp.sport
                info["dst_port"] = tcp.dport
                flags = []
                if tcp.flags & 0x01:
                    flags.append("FIN")
                if tcp.flags & 0x02:
                    flags.append("SYN")
                if tcp.flags & 0x04:
                    flags.append("RST")
                if tcp.flags & 0x08:
                    flags.append("PSH")
                if tcp.flags & 0x10:
                    flags.append("ACK")
                if tcp.flags & 0x20:
                    flags.append("URG")
                info["tcp_flags"] = flags
        elif proto == 17:
            info["protocol"] = "UDP"
            if scapy_packet.haslayer("UDP"):
                udp = scapy_packet.getlayer("UDP")
                info["src_port"] = udp.sport
                info["dst_port"] = udp.dport
            if scapy_packet.haslayer("DNS"):
                info["protocol"] = "DNS"
                dns = scapy_packet.getlayer("DNS")
                if dns.qd and hasattr(dns.qd, "qname"):
                    info["dns_query"] = str(dns.qd.qname.decode("utf-8", errors="ignore"))

    elif scapy_packet.haslayer("ARP"):
        info["protocol"] = "ARP"
        arp = scapy_packet.getlayer("ARP")
        info["arp_info"] = {
            "op": arp.op,
            "sender_ip": str(arp.psrc),
            "sender_mac": str(arp.hwsrc),
            "target_ip": str(arp.pdst),
            "target_mac": str(arp.hwdst),
        }
        info["src_ip"] = str(arp.psrc)
        info["dst_ip"] = str(arp.pdst)

    return info


def analyze_pcap(pcap_path: str) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Read a PCAP file and return parsed packets with summary statistics."""
    try:
        from scapy.utils import rdpcap
        from scapy.all import PacketList
    except ImportError:
        raise ImportError("Scapy is required for PCAP analysis. Install with: pip install scapy")

    packets_raw = rdpcap(pcap_path)
    packets: list[dict[str, Any]] = []
    for pkt in packets_raw:
        info = extract_packet_info(pkt)
        if info["protocol"] or info["arp_info"]:
            packets.append(info)

    protocol_counts: dict[str, int] = {}
    for p in packets:
        proto = p.get("protocol", "Unknown") or "Unknown"
        protocol_counts[proto] = protocol_counts.get(proto, 0) + 1

    src_ip_counts: dict[str, int] = {}
    for p in packets:
        ip = p.get("src_ip", "unknown")
        if ip:
            src_ip_counts[ip] = src_ip_counts.get(ip, 0) + 1
    top_source_ips = sorted(src_ip_counts.items(), key=lambda x: -x[1])[:10]

    dst_port_counts: dict[int, int] = {}
    for p in packets:
        port = p.get("dst_port", 0)
        if port:
            dst_port_counts[port] = dst_port_counts.get(port, 0) + 1
    top_dst_ports = sorted(dst_port_counts.items(), key=lambda x: -x[1])[:10]

    summary = {
        "total_packets": len(packets),
        "protocols": protocol_counts,
        "top_source_ips": [{"ip": ip, "count": c} for ip, c in top_source_ips],
        "top_destination_ports": [{"port": p, "count": c} for p, c in top_dst_ports],
    }

    return packets, summary