import type { PacketSummary } from "@/lib/tcp-sentinel-api";

interface TopIPsProps {
  ips: PacketSummary["top_source_ips"];
}

export function TopIPs({ ips }: TopIPsProps) {
  const max = ips[0]?.count || 1;

  return (
    <div className="rounded-xl border border-slate-700/50 bg-slate-800/40 p-5 backdrop-blur-sm">
      <h3 className="mb-4 text-sm font-semibold uppercase tracking-wider text-slate-400">
        Top Source IPs
      </h3>
      <div className="space-y-2.5">
        {ips.map(({ ip, count }) => (
          <div key={ip} className="flex items-center gap-3">
            <span className="w-28 truncate font-mono text-xs text-slate-300" title={ip}>
              {ip}
            </span>
            <div className="flex-1">
              <div className="h-2 rounded-full bg-slate-700/50">
                <div
                  className="h-2 rounded-full bg-gradient-to-r from-cyan-500 to-blue-500 transition-all"
                  style={{ width: `${(count / max) * 100}%` }}
                />
              </div>
            </div>
            <span className="w-12 text-right font-mono text-xs text-slate-400">
              {count}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}