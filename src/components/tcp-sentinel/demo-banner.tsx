import { AlertTriangle } from "lucide-react";

export function DemoBanner() {
  return (
    <div className="flex items-center gap-3 rounded-xl border border-yellow-500/30 bg-yellow-500/10 px-5 py-3 text-sm text-yellow-300">
      <AlertTriangle className="h-5 w-5 shrink-0" />
      <p>
        <span className="font-semibold">Demo Mode</span> — No Python backend detected. Showing pre-generated
        sample data. To analyze real PCAP files, start the backend server.
      </p>
    </div>
  );
}