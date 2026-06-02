import { Download, FileJson, FileSpreadsheet } from "lucide-react";
import type { AnalysisResult } from "@/lib/tcp-sentinel-api";

interface ExportButtonsProps {
  data: AnalysisResult;
  disabled?: boolean;
}

export function ExportButtons({ data, disabled }: ExportButtonsProps) {
  if (disabled) return null;

  const { exportAsJson, exportAsCsv } = require("@/lib/tcp-sentinel-api");

  return (
    <div className="flex items-center gap-3">
      <span className="text-xs font-medium uppercase tracking-wider text-slate-400">
        Export
      </span>
      <button
        onClick={() => exportAsJson(data)}
        className="flex items-center gap-1.5 rounded-lg border border-slate-600/50 bg-slate-700/30 px-3 py-1.5 text-xs font-medium text-slate-300 transition-colors hover:border-cyan-500/50 hover:bg-cyan-500/10 hover:text-cyan-300"
      >
        <FileJson className="h-3.5 w-3.5" />
        JSON Report
      </button>
      <button
        onClick={() => exportAsCsv(data)}
        className="flex items-center gap-1.5 rounded-lg border border-slate-600/50 bg-slate-700/30 px-3 py-1.5 text-xs font-medium text-slate-300 transition-colors hover:border-cyan-500/50 hover:bg-cyan-500/10 hover:text-cyan-300"
      >
        <FileSpreadsheet className="h-3.5 w-3.5" />
        CSV Report
      </button>
    </div>
  );
}