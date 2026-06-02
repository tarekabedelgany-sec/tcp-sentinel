import type { PacketSummary } from "@/lib/tcp-sentinel-api";

interface TopPortsProps {
  ports: PacketSummary["top_destination_ports"];
}

function portService(port: number): string {
  const services: Record<number, string> = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    445: "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    8080: "HTTP-Alt",
    8443: "HTTPS-Alt",
  };
  return services[port] || "";
}

export function TopPorts({ ports }: TopPortsProps) {
  const max = ports[0]?.count || 1;

  return (
    <div className="rounded-xl border border-slate-700/50 bg-slate-800/40 p-5 backdrop-blur-sm">
      <h3 className="mb-4 text-sm font-semibold uppercase tracking-wider text-slate-400">
        Top Destination Ports
      </h3>
      <div className="space-y-2.5">
        {ports.map(({ port, count }) => {
          const svc = portService(port);
          return (
            <div key={port} className="flex items-center gap-3">
              <div className="w-24 shrink-0">
                <span className="font-mono text-xs text-slate-300">{port}</span>
                {svc && (
                  <span className="ml-2 rounded bg-slate-700/60 px-1.5 py-0.5 text-[10px] text-slate-400">
                    {svc}
                  </span>
                )}
              </div>
              <div className="flex-1">
                <div className="h-2 rounded-full bg-slate-700/50">
                  <div
                    className="h-2 rounded-full bg-gradient-to-r from-violet-500 to-purple-500 transition-all"
                    style={{ width: `${(count / max) * 100}%` }}
                  />
                </div>
              </div>
              <span className="w-12 text-right font-mono text-xs text-slate-400">
                {count}
              </span>
            </div>
          );
        })}
      </div>
    </div>
  );
}