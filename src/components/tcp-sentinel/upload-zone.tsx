import { Upload, FileText, Loader2, Terminal } from "lucide-react";
import { useCallback, useRef, useState } from "react";

interface UploadZoneProps {
  onUpload: (file: File) => void;
  loading: boolean;
  backendOnline: boolean;
}

export function UploadZone({ onUpload, loading, backendOnline }: UploadZoneProps) {
  const [dragging, setDragging] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);

  const handleDrop = useCallback(
    (e: React.DragEvent) => {
      e.preventDefault();
      setDragging(false);
      if (!backendOnline) return;
      const file = e.dataTransfer.files[0];
      if (file) onUpload(file);
    },
    [onUpload, backendOnline]
  );

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) onUpload(file);
  };

  if (!backendOnline) {
    return (
      <div className="rounded-xl border-2 border-dashed border-slate-600/50 bg-slate-800/20 p-8 text-center">
        <div className="flex flex-col items-center gap-2">
          <div className="rounded-lg bg-slate-700/40 p-3">
            <Terminal className="h-6 w-6 text-slate-500" />
          </div>
          <p className="text-sm font-medium text-slate-400">
            PCAP upload requires the Python backend to be running
          </p>
          <p className="max-w-md text-xs text-slate-600">
            Start the backend with <code className="rounded bg-slate-700/50 px-1.5 py-0.5 font-mono text-cyan-400">cd backend && python main.py</code>, then refresh the page. In the meantime, demo data is shown below.
          </p>
        </div>
      </div>
    );
  }

  return (
    <div
      onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
      onDragLeave={() => setDragging(false)}
      onDrop={handleDrop}
      onClick={() => !loading && inputRef.current?.click()}
      className={`relative cursor-pointer rounded-xl border-2 border-dashed p-8 text-center transition-all ${
        dragging
          ? "border-cyan-400 bg-cyan-500/5"
          : "border-slate-600/50 bg-slate-800/20 hover:border-slate-500/50"
      } ${loading ? "pointer-events-none opacity-60" : ""}`}
    >
      <input
        ref={inputRef}
        type="file"
        accept=".pcap,.pcapng,.cap"
        className="hidden"
        onChange={handleChange}
        disabled={loading}
      />

      {loading ? (
        <div className="flex flex-col items-center gap-2">
          <Loader2 className="h-8 w-8 animate-spin text-cyan-400" />
          <p className="text-sm font-medium text-slate-300">Analyzing packets...</p>
        </div>
      ) : (
        <div className="flex flex-col items-center gap-2">
          <div className="rounded-lg bg-slate-700/40 p-3">
            <Upload className="h-6 w-6 text-cyan-400" />
          </div>
          <p className="text-sm font-medium text-slate-300">
            Drop a <span className="font-mono text-cyan-300">.pcap</span> file here or click to browse
          </p>
          <p className="text-xs text-slate-500">
            Supports PCAP, PCAPNG, and CAP formats
          </p>
        </div>
      )}
    </div>
  );
}