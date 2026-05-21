<<<<<<< HEAD
import { useApi } from '@/hooks/useApi';
=======
import { useEffect, useState } from 'react';
import api from '@/lib/api';
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
import ErrorBoundaryFallback from '@/components/shared/ErrorBoundaryFallback';
import EmptyState from '@/components/shared/EmptyState';
import { Skeleton } from '@/components/ui/skeleton';
import { Code2 } from 'lucide-react';
<<<<<<< HEAD
import { cn } from '@/lib/utils';

interface InspectorData {
  developer_intent: string;
  source_code: string;
  manifest: string;
  manifest_diff?: Array<{ line: string; type: 'added' | 'removed' | 'neutral' }>;
  file_name: string;
}

export default function SplitPaneInspector() {
  const { data, loading, error, refetch } = useApi<InspectorData>('/api/scan/file/latest');

  if (error) return <ErrorBoundaryFallback message={error} onRetry={refetch} />;

  if (loading) {
    return (
      <div className="space-y-6">
        <div>
          <h1 className="page-header">Code Inspector</h1>
          <p className="page-subtitle">Split-pane analysis of script source and manifest</p>
        </div>
        <Skeleton className="h-14 w-full rounded-md" />
        <div className="grid grid-cols-2 gap-4">
          <Skeleton className="h-96 rounded-md" />
          <Skeleton className="h-96 rounded-md" />
        </div>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="space-y-6">
        <div>
          <h1 className="page-header">Code Inspector</h1>
          <p className="page-subtitle">Split-pane analysis of script source and manifest</p>
        </div>
        <div className="enterprise-card">
          <EmptyState icon={Code2} title="No file selected" description="Select a file from the Workspace Tree to inspect its code and permissions." />
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <div>
        <h1 className="page-header">Code Inspector</h1>
        <p className="page-subtitle">{data.file_name}</p>
      </div>

      {/* NLP Intent Card */}
      <div className="enterprise-card p-4 border-l-4 border-l-primary">
        <span className="text-[10px] font-medium text-primary uppercase tracking-wider">AI-Extracted Developer Intent</span>
        <p className="text-sm text-foreground mt-1">{data.developer_intent}</p>
=======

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
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
      </div>

      <div className="grid grid-cols-2 gap-4">
        {/* Source Code */}
<<<<<<< HEAD
        <div className="enterprise-card overflow-hidden">
          <div className="px-4 py-2 border-b border-border">
            <span className="text-xs font-medium text-muted-foreground">Source Code — AST Execution Path</span>
          </div>
          <pre className="p-4 text-xs leading-relaxed text-foreground overflow-auto max-h-[500px] font-mono bg-secondary/20">
=======
        <div className="enterprise-card">
          <h2 className="text-xs font-medium p-3 border-b">Source Code</h2>
          <pre className="p-4 text-xs overflow-auto max-h-[500px] whitespace-pre-wrap">
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
            {data.source_code}
          </pre>
        </div>

<<<<<<< HEAD
        {/* Manifest with Diff Overlay */}
        <div className="enterprise-card overflow-hidden">
          <div className="px-4 py-2 border-b border-border flex items-center justify-between">
            <span className="text-xs font-medium text-muted-foreground">appsscript.json — Manifest Diff</span>
            <div className="flex gap-3">
              <span className="flex items-center gap-1 text-[10px] text-muted-foreground">
                <span className="w-2 h-2 rounded-sm bg-danger/20" /> Sprawl
              </span>
              <span className="flex items-center gap-1 text-[10px] text-muted-foreground">
                <span className="w-2 h-2 rounded-sm bg-success/20" /> Retained
              </span>
            </div>
          </div>
          <div className="overflow-auto max-h-[500px]">
            {data.manifest_diff?.length ? (
              <div className="font-mono text-xs">
                {data.manifest_diff.map((line, i) => (
                  <div
                    key={i}
                    className={cn(
                      'px-4 py-0.5 leading-relaxed',
                      line.type === 'removed' && 'bg-danger/8 text-danger',
                      line.type === 'added' && 'bg-success/8 text-success',
                      line.type === 'neutral' && 'text-foreground'
                    )}
                  >
                    <span className="inline-block w-4 text-muted-foreground mr-2 select-none">
                      {line.type === 'removed' ? '-' : line.type === 'added' ? '+' : ' '}
                    </span>
                    {line.line}
                  </div>
                ))}
              </div>
            ) : (
              <pre className="p-4 text-xs leading-relaxed text-foreground font-mono bg-secondary/20">
                {data.manifest}
              </pre>
            )}
=======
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
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
          </div>
        </div>
      </div>
    </div>
  );
}
