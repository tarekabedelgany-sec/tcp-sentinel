"use client";

import { useEffect, useState, useCallback } from "react";
import { toast } from "sonner";
import {
  type AnalysisResult,
  checkBackendHealth,
  fetchMockData,
  uploadPcap,
  exportAsJson,
  exportAsCsv,
} from "@/lib/tcp-sentinel-api";
import { DemoBanner } from "./demo-banner";
import { StatsCards } from "./stats-cards";
import { ProtocolSummary } from "./protocol-summary";
import { TopIPs } from "./top-ips";
import { TopPorts } from "./top-ports";
import { AlertsTable } from "./alerts-table";
import { UploadZone } from "./upload-zone";
import { Shield, Download, FileJson, FileSpreadsheet, Bug, Terminal } from "lucide-react";

export function Dashboard() {
  const [data, setData] = useState<AnalysisResult | null>(null);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [backendOnline, setBackendOnline] = useState(false);
  const [isDemo, setIsDemo] = useState(true);

  useEffect(() => {
    async function init() {
      setLoading(true);
      const online = await checkBackendHealth();
      setBackendOnline(online);

      if (online) {
        try {
          const mock = await fetchMockData();
          setData(mock);
          setIsDemo(true);
          toast.info("Backend connected — upload a PCAP file for live analysis, or browsing demo data.");
        } catch {
          // fallback to embedded mock
          setData(null);
          setIsDemo(true);
        }
      }
      setLoading(false);
    }
    init();
  }, []);

  const handleUpload = useCallback(async (file: File) => {
    if (!file.name.endsWith(".pcap") && !file.name.endsWith(".pcapng") && !file.name.endsWith(".cap")) {
      toast.error("Please upload a valid .pcap, .pcapng, or .cap file.");
      return;
    }

    setUploading(true);
    try {
      const result = await uploadPcap(file);
      setData(result);
      setIsDemo(result.demo);
      toast.success(`Analyzed ${result.summary.total_packets} packets with ${result.alerts.length} alert(s).`);
    } catch (err: any) {
      toast.error(err.message || "Analysis failed. Ensure the backend is running.");
    } finally {
      setUploading(false);
    }
  }, []);

  return (
    <div className="min-h-screen bg-[#060a12] text-white">
      {/* Header */}
      <header className="border-b border-slate-800/60 bg-[#0a0f1a]/80 backdrop-blur-md">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-4 sm:px-6">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br from-cyan-500 to-blue-600 shadow-lg shadow-cyan-500/20">
              <Shield className="h-5 w-5 text-white" />
            </div>
            <div>
              <h1 className="text-lg font-bold tracking-tight text-white">
                TCP <span className="text-cyan-400">Sentinel</span>
              </h1>
              <p className="text-[11px] font-medium uppercase tracking-widest text-slate-500">
                Packet Analysis Engine
              </p>
            </div>
          </div>

          <div className="flex items-center gap-3">
            <span className="hidden items-center gap-1.5 text-xs text-slate-500 sm:flex">
              <span className={`h-2 w-2 rounded-full ${backendOnline ? "bg-emerald-400" : "bg-amber-500"}`} />
              {backendOnline ? "Backend Online" : "Demo Mode"}
            </span>

            {data && (
              <div className="flex items-center gap-2">
                <button
                  onClick={() => exportAsJson(data)}
                  className="flex items-center gap-1.5 rounded-lg border border-slate-600/50 bg-slate-700/30 px-3 py-1.5 text-xs font-medium text-slate-300 transition-colors hover:border-cyan-500/50 hover:bg-cyan-500/10 hover:text-cyan-300"
                >
                  <FileJson className="h-3.5 w-3.5" />
                  <span className="hidden sm:inline">JSON</span>
                </button>
                <button
                  onClick={() => exportAsCsv(data)}
                  className="flex items-center gap-1.5 rounded-lg border border-slate-600/50 bg-slate-700/30 px-3 py-1.5 text-xs font-medium text-slate-300 transition-colors hover:border-cyan-500/50 hover:bg-cyan-500/10 hover:text-cyan-300"
                >
                  <FileSpreadsheet className="h-3.5 w-3.5" />
                  <span className="hidden sm:inline">CSV</span>
                </button>
              </div>
            )}
          </div>
        </div>
      </header>

      {/* Main */}
      <main className="mx-auto max-w-7xl px-4 py-6 sm:px-6 sm:py-10">
        {/* Upload */}
        <section className="mb-8">
          <UploadZone onUpload={handleUpload} loading={uploading} />
        </section>

        {/* Demo banner */}
        {isDemo && data && (
          <div className="mb-8">
            <DemoBanner />
          </div>
        )}

        {/* Loading state */}
        {loading && (
          <div className="flex items-center justify-center py-20">
            <div className="flex flex-col items-center gap-3">
              <div className="h-8 w-8 animate-spin rounded-full border-2 border-cyan-400 border-t-transparent" />
              <p className="text-sm text-slate-400">Connecting to backend...</p>
            </div>
          </div>
        )}

        {/* No data state */}
        {!loading && !data && (
          <div className="flex flex-col items-center justify-center py-20 text-center">
            <div className="mb-4 rounded-2xl bg-slate-800/40 p-6">
              <Terminal className="h-12 w-12 text-slate-600" />
            </div>
            <h2 className="text-xl font-semibold text-slate-300">Start Analysis</h2>
            <p className="mt-2 max-w-md text-sm text-slate-500">
              Upload a PCAP file to begin traffic analysis. If the Python backend is not running,
              demo data will be loaded automatically.
            </p>
          </div>
        )}

        {/* Dashboard content */}
        {data && (
          <div className="space-y-6">
            {/* Stats */}
            <StatsCards summary={data.summary} />

            {/* Protocol + IPs + Ports grid */}
            <div className="grid gap-6 lg:grid-cols-3">
              <ProtocolSummary protocols={data.summary.protocols} />
              <TopIPs ips={data.summary.top_source_ips} />
              <TopPorts ports={data.summary.top_destination_ports} />
            </div>

            {/* Alerts */}
            <AlertsTable alerts={data.alerts} />

            {/* Summary message */}
            <p className="text-center text-xs text-slate-600">
              {data.message}
            </p>
          </div>
        )}
      </main>
    </div>
  );
}