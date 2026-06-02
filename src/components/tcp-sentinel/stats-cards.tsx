import { Activity, Radio, Server, Shield } from "lucide-react";
import type { PacketSummary } from "@/lib/tcp-sentinel-api";

interface StatsCardsProps {
  summary: PacketSummary;
}

export function StatsCards({ summary }: StatsCardsProps) {
  const stats = [
    {
      label: "Total Packets",
      value: summary.total_packets.toLocaleString(),
      icon: Activity,
      color: "text-cyan-400",
      bg: "bg-cyan-500/10",
    },
    {
      label: "Protocols Detected",
      value: Object.keys(summary.protocols).length,
      icon: Radio,
      color: "text-violet-400",
      bg: "bg-violet-500/10",
    },
    {
      label: "Unique Source IPs",
      value: summary.top_source_ips.length,
      icon: Server,
      color: "text-emerald-400",
      bg: "bg-emerald-500/10",
    },
    {
      label: "Active Ports",
      value: summary.top_destination_ports.length,
      icon: Shield,
      color: "text-amber-400",
      bg: "bg-amber-500/10",
    },
  ];

  return (
    <div className="grid grid-cols-2 gap-4 lg:grid-cols-4">
      {stats.map((stat) => (
        <div
          key={stat.label}
          className="rounded-xl border border-slate-700/50 bg-slate-800/40 p-4 backdrop-blur-sm"
        >
          <div className="flex items-center justify-between">
            <span className="text-xs font-medium uppercase tracking-wider text-slate-400">
              {stat.label}
            </span>
            <div className={`rounded-lg p-1.5 ${stat.bg}`}>
              <stat.icon className={`h-4 w-4 ${stat.color}`} />
            </div>
          </div>
          <p className="mt-2 text-2xl font-bold text-white">{stat.value}</p>
        </div>
      ))}
    </div>
  );
}