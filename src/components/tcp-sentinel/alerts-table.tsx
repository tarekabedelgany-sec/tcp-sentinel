import { AlertTriangle, ExternalLink, ChevronDown, ChevronRight, ShieldAlert } from "lucide-react";
import { useState } from "react";
import { type Alert, severityColor } from "@/lib/tcp-sentinel-api";

interface AlertsTableProps {
  alerts: Alert[];
}

function AlertRow({ alert }: { alert: Alert }) {
  const [expanded, setExpanded] = useState(false);

  return (
    <div className="border-b border-slate-700/30 last:border-0">
      <button
        onClick={() => setExpanded(!expanded)}
        className="flex w-full items-center gap-3 px-4 py-3 text-left hover:bg-slate-700/20 transition-colors"
      >
        <span className="shrink-0">{expanded ? <ChevronDown className="h-4 w-4 text-slate-400" /> : <ChevronRight className="h-4 w-4 text-slate-400" />}</span>

        <span className={`shrink-0 rounded-md px-2 py-0.5 text-[11px] font-semibold uppercase tracking-wide ${severityColor(alert.severity)}`}>
          {alert.severity}
        </span>

        <span className="w-36 shrink-0 font-mono text-sm text-slate-200">{alert.attack_type}</span>

        <span className="w-28 shrink-0 font-mono text-xs text-slate-400">{alert.source_ip}</span>

        <span className="hidden flex-1 truncate text-sm text-slate-400 md:block">
          {alert.destination_ip}
        </span>
      </button>

      {expanded && (
        <div className="border-t border-slate-700/20 bg-slate-800/30 px-4 py-4">
          <div className="mb-3 grid gap-3 sm:grid-cols-2">
            <div>
              <span className="text-[11px] font-semibold uppercase tracking-wider text-slate-500">Source IP</span>
              <p className="font-mono text-sm text-slate-300">{alert.source_ip}</p>
            </div>
            <div>
              <span className="text-[11px] font-semibold uppercase tracking-wider text-slate-500">Destination IP</span>
              <p className="font-mono text-sm text-slate-300">{alert.destination_ip}</p>
            </div>
          </div>

          <div className="mb-3">
            <span className="text-[11px] font-semibold uppercase tracking-wider text-slate-500">Analysis</span>
            <p className="mt-1 text-sm leading-relaxed text-slate-300">{alert.explanation}</p>
          </div>

          <div>
            <span className="text-[11px] font-semibold uppercase tracking-wider text-slate-500">Recommendation</span>
            <p className="mt-1 text-sm leading-relaxed text-cyan-300">{alert.recommendation}</p>
          </div>
        </div>
      )}
    </div>
  );
}

export function AlertsTable({ alerts }: AlertsTableProps) {
  if (alerts.length === 0) {
    return (
      <div className="rounded-xl border border-slate-700/50 bg-slate-800/40 p-10 text-center backdrop-blur-sm">
        <ShieldAlert className="mx-auto mb-3 h-10 w-10 text-emerald-400" />
        <p className="text-lg font-medium text-slate-300">No Alerts Detected</p>
        <p className="mt-1 text-sm text-slate-500">Traffic appears to be clean.</p>
      </div>
    );
  }

  return (
    <div className="rounded-xl border border-slate-700/50 bg-slate-800/40 backdrop-blur-sm">
      <div className="flex items-center gap-2 border-b border-slate-700/30 px-4 py-3">
        <AlertTriangle className="h-4 w-4 text-red-400" />
        <h3 className="text-sm font-semibold text-slate-200">
          Alerts ({alerts.length})
        </h3>
      </div>
      <div className="divide-y divide-slate-700/30">
        {alerts.map((alert, i) => (
          <AlertRow key={`${alert.attack_type}-${alert.source_ip}-${i}`} alert={alert} />
        ))}
      </div>
    </div>
  );
}