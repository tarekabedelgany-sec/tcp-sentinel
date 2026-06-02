import os
import tempfile
from typing import Any

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from detectors import (
    ARPSpoofingDetector,
    DNSAnomalyDetector,
    FINScanDetector,
    NULLScanDetector,
    SYNFloodDetector,
    SYNScanDetector,
    XMASScanDetector,
)
from mock_data import mock_full_response
from packet_analyzer import analyze_pcap

app = FastAPI(
    title="TCP Sentinel",
    description="Local TCP/IP cybersecurity packet analysis tool",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DETECTORS = [
    SYNScanDetector(),
    SYNFloodDetector(),
    NULLScanDetector(),
    FINScanDetector(),
    XMASScanDetector(),
    ARPSpoofingDetector(),
    DNSAnomalyDetector(),
]


def combine_alerts(alerts_list: list[list[dict[str, Any]]]) -> list[dict[str, Any]]:
    seen = set()
    combined: list[dict[str, Any]] = []
    for alerts in alerts_list:
        for alert in alerts:
            key = (alert["attack_type"], alert["source_ip"])
            if key not in seen:
                seen.add(key)
                combined.append(alert)
    return combined


@app.get("/health")
async def health_check():
    return {"status": "ok", "service": "TCP Sentinel"}


@app.get("/api/mock")
async def get_mock():
    return mock_full_response()


@app.post("/api/analyze")
async def analyze_pcap_file(file: UploadFile = File(...)):
    if not file.filename or not file.filename.endswith((".pcap", ".pcapng", ".cap")):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": "Invalid file format. Please upload a .pcap, .pcapng, or .cap file.",
            },
        )

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pcap") as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name

        packets, summary = analyze_pcap(tmp_path)
        os.unlink(tmp_path)

        if not packets:
            return JSONResponse(
                status_code=400,
                content={
                    "success": False,
                    "error": "No recognizable packets found in the file.",
                },
            )

        all_alerts = [detector.analyze(packets) for detector in DETECTORS]
        alerts = combine_alerts(all_alerts)

        return {
            "success": True,
            "demo": False,
            "summary": summary,
            "alerts": alerts,
            "message": f"Successfully analyzed {summary['total_packets']} packets.",
        }

    except ImportError as e:
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": str(e),
            },
        )
    except Exception as e:
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": f"Analysis error: {str(e)}",
            },
        )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)