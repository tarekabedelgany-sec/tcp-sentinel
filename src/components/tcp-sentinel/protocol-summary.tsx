import type { PacketSummary } from "@/lib/tcp-sentinel-api";

interface ProtocolSummaryProps {
  protocols: PacketSummary["protocols"];
}

const PROTOCOL_COLORS: Record<string, string> = {
  TCP: "bg-cyan-500",
  UDP: "bg-violet-500",
  DNS: "bg-emerald-500",
  ARP: "bg-amber-500",
};

export function ProtocolSummary({ protocols }: ProtocolSummaryProps) {
  const total = Object.values(protocols).reduce((a, b) => a + b, 0);

  return (
    <div className="rounded-xl border border-slate-700/50 bg-slate-800/40 p-5 backdrop-blur-sm">
      <h3 className="mb-4 text-sm font-semibold uppercase tracking-wider text-slate-400">
        Protocol Distribution
      </h3>
      <div className="mb-3 flex h-3 overflow-hidden rounded-full bg-slate-700/50">
        {Object.entries(protocols).map(([proto, count]) => (
          <div
            key={proto}
            className={`${PROTOCOL_COLORS[proto] || "bg-slate-500"} transition-all`}
            style={{ width: `${(count / total) * 100}%` }}
          />
        ))}
      </div>
      <div className="space-y-2">
        {Object.entries(protocols).map(([proto, count]) => {
          const pct = ((count / total) * 100).toFixed(1);
          return (
            <div key={proto} className="flex items-center justify-between text-sm">
              <div className="flex items-center gap-2">
                <span className={`h-2.5 w-2.5 rounded-full ${PROTOCOL_COLORS[proto] || "bg-slate-500"}`} />
                <span className="font-mono text-slate-300">{proto}</span>
              </div>
              <span className="font-mono text-slate-400">
                {count.toLocaleString()} ({pct}%)
              </span>
            </div>
          );
        })}
      </div>
    </div>
  );
}