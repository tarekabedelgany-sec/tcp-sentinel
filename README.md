
# TCP Sentinel 🔍🛡️

A professional **TCP/IP packet analysis and attack detection dashboard** built for cybersecurity portfolios. Upload a `.pcap` file and instantly see protocol distributions, top IPs and ports, and actionable security alerts powered by real detection logic.
<img width="1117" height="762" alt="Software" src="https://github.com/user-attachments/assets/4989c90a-2e11-44de-8371-3b8170ab47b9" />
> **Live Demo** — The frontend works standalone with pre-generated mock data. For live PCAP analysis, start the Python backend.

---

## ✨ Features

### Packet Analysis
- **Protocol Distribution** — Visual breakdown of TCP, UDP, DNS, and ARP traffic
- **Top Source IPs** — Ranked bar chart of the most active source addresses
- **Top Destination Ports** — Most targeted ports with service names (HTTP, SSH, DNS, etc.)
- **Total packet count** with per-protocol percentages

### Attack Detection Engine
All 7 detection modules run on parsed packet data and return structured alerts:

| Detector | Attack Type | Severity |
|---|---|---|
| SYN Scan Detection | Reconnaissance via incomplete TCP handshakes | High |
| SYN Flood Detection | Denial-of-service via excessive SYN packets | Critical |
| NULL Scan Detection | Stealth scan with no TCP flags set | High |
| FIN Scan Detection | Stealth scan with only FIN flag | High |
| XMAS Scan Detection | Scan with FIN+URG+PSH flags | High |
| ARP Spoofing Detection | IP-to-MAC address mismatches | Critical |
| DNS Anomaly Detection | Suspicious domains & high-volume queries | Medium–High |

Each alert includes:
- **Severity badge** — Low / Medium / High / Critical
- **Attack type** with source and destination IPs
- **Explanation** — What the attack is and why it was flagged
- **Recommendation** — Actionable steps to investigate or mitigate

### Export & Reporting
- **Export as JSON** — Full structured report
- **Export as CSV** — Alerts table for spreadsheet analysis

### Dark Cybersecurity UI
- Dark, professional interface with cyan accent palette
- Real-time severity-coded badges
- Responsive mobile-first layout
- Expandable alert details panel

---

## 🖥️ Screenshots

Dashboard preview after having uploaded a valid .pcap file. 
<img width="1393" height="610" alt="Dashboard" src="https://github.com/user-attachments/assets/2e157058-af83-47ce-a548-761aa9210089" />
Alerts section will be found below showing the necessary Low-to-High priority warnings to the user.
<img width="1379" height="830" alt="Alerts" src="https://github.com/user-attachments/assets/cae54a1c-e9bb-44c4-a486-dab8712830cb" />
Attack Detections - Clicking on an Alert will open a drop-down description analysis of the attacks / warning recieved.
<img width="1226" height="560" alt="Attack Detection" src="https://github.com/user-attachments/assets/a96df4f3-ed09-43ba-ae78-3bd75531487f" />
Exporting - You can export the analysis that was done with using the program and have downloaded as a .JSON / .CSV file.
<img width="265" height="138" alt="Export" src="https://github.com/user-attachments/assets/072b68ce-bd83-4d36-a65d-4e6f2793c339" />




| Dashboard Overview | Alerts Detail |
|---|---|
| 📊[Dashboard](https://github.com/user-attachments/assets/2e157058-af83-47ce-a548-761aa9210089) | ⚠︎ [Alerts](https://github.com/user-attachments/assets/a96df4f3-ed09-43ba-ae78-3bd75531487f) |

---

## 🏗️ Architecture

```
tcp-sentinel/
├── backend/                    # Python FastAPI server
│   ├── main.py                 # API endpoints & CORS
│   ├── packet_analyzer.py      # PCAP parsing with Scapy
│   ├── mock_data.py            # Demo data generator
│   ├── requirements.txt        # Python dependencies
│   └── detectors/              # Attack detection modules
│       ├── syn_scan.py         # SYN scan detection
│       ├── syn_flood.py        # SYN flood detection
│       ├── null_scan.py        # NULL scan detection
│       ├── fin_scan.py         # FIN scan detection
│       ├── xmas_scan.py        # XMAS scan detection
│       ├── arp_spoofing.py     # ARP spoofing detection
│       └── dns_anomaly.py      # DNS anomaly detection
├── src/                        # Next.js frontend
│   ├── app/
│   │   ├── page.tsx            # Main dashboard page
│   │   └── layout.tsx          # Root layout with Toaster
│   ├── components/tcp-sentinel/
│   │   ├── dashboard.tsx       # Main dashboard container
│   │   ├── upload-zone.tsx     # Drag-and-drop file upload
│   │   ├── stats-cards.tsx     # Total packets, IPs, ports
│   │   ├── protocol-summary.tsx # Protocol bar chart
│   │   ├── top-ips.tsx         # Top source IPs
│   │   ├── top-ports.tsx       # Top destination ports
│   │   ├── alerts-table.tsx    # Expandable alerts list
│   │   ├── demo-banner.tsx     # Demo mode indicator
│   │   └── export-buttons.tsx  # JSON / CSV export
│   └── lib/
│       └── tcp-sentinel-api.ts # API client & utilities
└── README.md
```

---

## 🚀 How to Run

### Frontend (Next.js)

Run the ```Start.bat``` (Easy method)

or

```bash
# Install dependencies
npm install

# Start development server
npm run dev
```




Open [http://localhost:3000](http://localhost:3000) in your browser. The dashboard will load with demo data if the backend is not running.

### Backend (Python FastAPI)

You need **Python 3.9+** and **Scapy** for PCAP analysis.

```bash
cd backend

# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start the API server
python main.py
```

The API server runs on [http://127.0.0.1:8000](http://127.0.0.1:8000). The frontend will automatically detect it and switch from demo mode to live mode.

> **Tip:** To get demo PCAP files for testing, use `tcpdump` on Linux/macOS or download sample captures from [Wireshark's sample captures](https://wiki.wireshark.org/SampleCaptures).

---

## 🧠 Cybersecurity Concepts Used

| Concept | Application |
|---|---|
| TCP Three-Way Handshake | Detecting incomplete handshakes for SYN scan detection |
| TCP Flag Analysis | Identifying NULL, FIN, and XMAS scan patterns |
| DoS / DDoS Detection | SYN flood detection via packet volume thresholds |
| ARP Protocol Abuse | Detecting IP-to-MAC mismatches (ARP spoofing) |
| DNS Tunneling | Flagging excessive queries to suspicious domains |
| Port Scanning Techniques | Understanding how attackers probe for open ports |
| Packet Analysis | Parsing PCAP data with Scapy's protocol layers |
| Risk Severity Classification | Low → Critical alert grading for prioritization |

---

## ⚖️ Legal & Educational Use Disclaimer

This tool is intended **solely for educational and defensive cybersecurity purposes**. You should only analyze network traffic that you own or have explicit permission to inspect.

- **Do not** use this tool on networks you do not own or manage.
- **Do not** use this tool to attack or probe systems without written authorization.
- The developers assume no liability for misuse of this software.

By using TCP Sentinel, you agree to use it responsibly and ethically.

---

## 📄 License

MIT — Use freely for learning, portfolios, and defensive security projects.

---

Built with ❤️ for the cybersecurity community.
