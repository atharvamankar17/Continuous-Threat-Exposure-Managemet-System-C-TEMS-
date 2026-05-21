import { useEffect, useState } from 'react';
import api from '@/lib/api';
import ErrorBoundaryFallback from '@/components/shared/ErrorBoundaryFallback';
import EmptyState from '@/components/shared/EmptyState';
import { Skeleton } from '@/components/ui/skeleton';
import { Code2 } from 'lucide-react';

interface InspectorData {
  file_name: string;
  developer_intent: string;
  intent_flag: string;
  requested_scopes: string[];
  used_scopes: string[];
  unused_scopes: string[];
  missing_scopes: string[];
  manifest_diff: Array<{ scope: string; type: string }>;
  source_code: string;
}

export default function SplitPaneInspector({ fileId }: { fileId: string | null }) {
  const [data, setData] = useState<InspectorData | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!fileId) return;
    setLoading(true);
    setError(null);
    api.get(`/api/scan/file/${fileId}`)
      .then((res) => setData(res.data))
      .catch(() => setError('Failed to load file inspection'))
      .finally(() => setLoading(false));
  }, [fileId]);

  if (!fileId) return (
    <div className="enterprise-card">
      <EmptyState icon={Code2} title="No file selected" description="Select a file from the directory tree above." />
    </div>
  );

  if (error) return <ErrorBoundaryFallback message={error} onRetry={() => setError(null)} />;

  if (loading || !data) return (
    <div className="space-y-4">
      <Skeleton className="h-10 w-full" />
      <div className="grid grid-cols-2 gap-4">
        <Skeleton className="h-96" />
        <Skeleton className="h-96" />
      </div>
    </div>
  );

  return (
    <div className="space-y-4">
      <h1 className="page-header">Code Inspector — {data.file_name}</h1>

      <div className="enterprise-card p-4 border-l-4 border-l-primary">
        <span className="text-xs text-primary uppercase">Developer Intent</span>
        <p className="text-sm mt-1 font-medium">{data.developer_intent}</p>
        <p className="text-xs text-muted-foreground mt-1">Risk classification: {data.intent_flag}</p>
      </div>

      <div className="grid grid-cols-2 gap-4">
        {/* Source Code */}
        <div className="enterprise-card">
          <h2 className="text-xs font-medium p-3 border-b">Source Code</h2>
          <pre className="p-4 text-xs overflow-auto max-h-[500px] whitespace-pre-wrap">
            {data.source_code}
          </pre>
        </div>

        {/* Scope Analysis */}
        <div className="enterprise-card">
          <h2 className="text-xs font-medium p-3 border-b">Scope Analysis</h2>
          <div className="p-4 text-xs space-y-4">
            <div>
              <p className="font-medium text-muted-foreground uppercase tracking-wider">Requested Scopes</p>
              {data.requested_scopes.length > 0 ? (
                data.requested_scopes.map((scope, i) => (
                  <div key={i} className="py-0.5">• {scope}</div>
                ))
              ) : (
                <p className="text-muted-foreground">None</p>
              )}
            </div>

            <div>
              <p className="font-medium text-muted-foreground uppercase tracking-wider">Used Scopes</p>
              {data.used_scopes.length > 0 ? (
                data.used_scopes.map((scope, i) => (
                  <div key={i} className="py-0.5">• {scope}</div>
                ))
              ) : (
                <p className="text-muted-foreground">None detected</p>
              )}
            </div>

            <div>
              <p className="font-medium text-muted-foreground uppercase tracking-wider">Overprivileged / Unused Scopes</p>
              {data.unused_scopes.length > 0 ? (
                data.unused_scopes.map((scope, i) => (
                  <div key={i} className="text-red-500 py-0.5">• {scope}</div>
                ))
              ) : (
                <p className="text-green-600">No unused scopes detected.</p>
              )}
            </div>

            <div>
              <p className="font-medium text-muted-foreground uppercase tracking-wider">Underprivileged / Missing Scopes</p>
              {data.missing_scopes.length > 0 ? (
                data.missing_scopes.map((scope, i) => (
                  <div key={i} className="text-orange-500 py-0.5">• {scope}</div>
                ))
              ) : (
                <p className="text-green-600">No missing scopes detected.</p>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
