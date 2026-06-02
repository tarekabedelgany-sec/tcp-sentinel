export interface PacketSummary {
  total_packets: number;
  protocols: Record<string, number>;
  top_source_ips: { ip: string; count: number }[];
  top_destination_ports: { port: number; count: number }[];
}

export interface Alert {
  severity: "Low" | "Medium" | "High" | "Critical";
  attack_type: string;
  source_ip: string;
  destination_ip: string;
  explanation: string;
  recommendation: string;
  timestamp: string;
}

export interface AnalysisResult {
  success: boolean;
  demo: boolean;
  message: string;
  summary: PacketSummary;
  alerts: Alert[];
}

const API_BASE = process.env.NEXT_PUBLIC_SENTINEL_API_URL || "http://127.0.0.1:8000";

export async function checkBackendHealth(): Promise<boolean> {
  try {
    const res = await fetch(`${API_BASE}/health`, { signal: AbortSignal.timeout(3000) });
    return res.ok;
  } catch {
    return false;
  }
}

export async function fetchMockData(): Promise<AnalysisResult> {
  const res = await fetch(`${API_BASE}/api/mock`);
  if (!res.ok) throw new Error("Failed to fetch mock data");
  return res.json();
}

export async function uploadPcap(file: File): Promise<AnalysisResult> {
  const formData = new FormData();
  formData.append("file", file);

  const res = await fetch(`${API_BASE}/api/analyze`, {
    method: "POST",
    body: formData,
  });

  if (!res.ok) {
    const err = await res.json();
    throw new Error(err.error || "Analysis failed");
  }

  return res.json();
}

export function severityColor(severity: string): string {
  switch (severity) {
    case "Critical":
      return "bg-red-600 text-white";
    case "High":
      return "bg-orange-500 text-white";
    case "Medium":
      return "bg-yellow-500 text-black";
    case "Low":
      return "bg-blue-500 text-white";
    default:
      return "bg-gray-500 text-white";
  }
}

export function exportAsJson(data: AnalysisResult): void {
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `tcp-sentinel-report-${Date.now()}.json`;
  a.click();
  URL.revokeObjectURL(url);
}

export function exportAsCsv(data: AnalysisResult): void {
  const headers = ["Severity", "Attack Type", "Source IP", "Destination IP", "Explanation", "Recommendation", "Timestamp"];
  const rows = data.alerts.map((a) =>
    [
      a.severity,
      a.attack_type,
      a.source_ip,
      a.destination_ip,
      `"${a.explanation.replace(/"/g, '""')}"`,
      `"${a.recommendation.replace(/"/g, '""')}"`,
      a.timestamp,
    ].join(",")
  );
  const csv = [headers.join(","), ...rows].join("\n");
  const blob = new Blob([csv], { type: "text/csv" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `tcp-sentinel-alerts-${Date.now()}.csv`;
  a.click();
  URL.revokeObjectURL(url);
}