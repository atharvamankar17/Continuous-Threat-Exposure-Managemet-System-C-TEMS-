<<<<<<< HEAD
import { useApi } from '@/hooks/useApi';
=======
import { useState, useEffect } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Skeleton } from '@/components/ui/skeleton';
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
import TableSkeleton from '@/components/shared/TableSkeleton';
import ChartSkeleton from '@/components/shared/ChartSkeleton';
import ErrorBoundaryFallback from '@/components/shared/ErrorBoundaryFallback';
import EmptyState from '@/components/shared/EmptyState';
import StatusDot from '@/components/shared/StatusDot';
<<<<<<< HEAD
import { FolderTree, FileCode, AlertTriangle, Shield, LockOpen, ChevronRight, Folder } from 'lucide-react';
import { useState } from 'react';
import { Treemap, ResponsiveContainer, Tooltip } from 'recharts';

interface FileNode {
  id: string;
  name: string;
  type: 'file' | 'directory';
  severity?: 'danger' | 'warning' | 'safe';
  privilege_status?: 'underprivileged' | 'perfect' | 'overprivileged';
  permission_weight?: number;
  children?: FileNode[];
}

interface TreeData {
  tree: FileNode[];
  treemap: Array<{ name: string; size: number; fill: string }>;
}

const privilegeIcons = {
  underprivileged: AlertTriangle,
  perfect: Shield,
  overprivileged: LockOpen,
};

function TreeNode({ node, depth = 0 }: { node: FileNode; depth?: number }) {
  const [open, setOpen] = useState(node.type === 'directory');
  const Icon = node.type === 'directory' ? Folder : FileCode;
  const PrivIcon = node.privilege_status ? privilegeIcons[node.privilege_status] : null;

  return (
    <div>
      <button
        onClick={() => node.type === 'directory' && setOpen(!open)}
        className="flex items-center gap-2 w-full px-3 py-1.5 text-sm hover:bg-secondary/50 transition-colors"
        style={{ paddingLeft: `${depth * 16 + 12}px` }}
      >
        {node.type === 'directory' && (
          <ChevronRight className={`h-3 w-3 text-muted-foreground transition-transform ${open ? 'rotate-90' : ''}`} />
        )}
        {node.type === 'file' && <span className="w-3" />}
        <Icon className="h-3.5 w-3.5 text-muted-foreground" />
        <span className="text-foreground">{node.name}</span>
        {node.severity && <StatusDot level={node.severity} />}
        {PrivIcon && <PrivIcon className="h-3.5 w-3.5 text-muted-foreground ml-auto" />}
      </button>
      {open && node.children?.map((child) => (
        <TreeNode key={child.id} node={child} depth={depth + 1} />
      ))}
=======
import StatusBadge from '@/components/shared/StatusBadge';
import {
  Upload, Link, Loader2, FileArchive, Code2, Brain, Calculator,
  FolderTree, FileCode, AlertTriangle, Shield, LockOpen
} from 'lucide-react';
import { Treemap, ResponsiveContainer, Tooltip } from 'recharts';
import api from '@/lib/api';
import { useToast } from '@/hooks/use-toast';

const STEPS = [
  { label: 'Extracting Files', icon: FileArchive },
  { label: 'AST Parsing', icon: Code2 },
  { label: 'NLP Embedding', icon: Brain },
  { label: 'Reconciling Math', icon: Calculator },
];

const privilegeIcons: any = {
  UNDERPRIVILEGED: AlertTriangle,
  PERFECT: Shield,
  OVERPRIVILEGED: LockOpen,
};

function ProcessingStepper({ currentStep }: { currentStep: number }) {
  return (
    <div className="enterprise-card p-4">
      <div className="flex justify-between">
        {STEPS.map((step, index) => (
          <div key={index} className="text-xs text-center flex-1">
            <div className={`h-6 w-6 mx-auto rounded-full ${index <= currentStep ? 'bg-primary' : 'bg-muted'}`} />
            <p className="mt-1 text-muted-foreground">{step.label}</p>
          </div>
        ))}
      </div>
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
    </div>
  );
}

<<<<<<< HEAD
const TREEMAP_COLORS = ['#D32F2F', '#FBC02D', '#388E3C', '#1A73E8', '#F57C00', '#7B1FA2'];

const CustomTreemapContent = (props: any) => {
  const { x, y, width, height, name, index } = props;
  if (width < 30 || height < 20) return null;
  return (
    <g>
      <rect x={x} y={y} width={width} height={height} fill={TREEMAP_COLORS[index % TREEMAP_COLORS.length]} fillOpacity={0.85} stroke="#fff" strokeWidth={2} rx={2} />
      {width > 50 && height > 30 && (
        <text x={x + 6} y={y + 16} fill="#fff" fontSize={10} fontWeight={500}>{name}</text>
      )}
    </g>
  );
};

export default function WorkspaceTree() {
  const { data, loading, error, refetch } = useApi<TreeData>('/api/scan/latest/tree');

  if (error) return <ErrorBoundaryFallback message={error} onRetry={refetch} />;
=======
export default function CodeReconciliation() {
  const [url, setUrl] = useState('');
  const [uploading, setUploading] = useState(false);
  const [scanning, setScanning] = useState(false);
  const [processingStep, setProcessingStep] = useState<number | null>(null);

  const [treeData, setTreeData] = useState<any>(null);
  const [treeLoading, setTreeLoading] = useState(false);
  const [treeError, setTreeError] = useState<string | null>(null);

  const [selectedFileId, setSelectedFileId] = useState<string | null>(null);
  const [inspectorData, setInspectorData] = useState<any>(null);
  const [inspectorLoading, setInspectorLoading] = useState(false);

  const { toast } = useToast();

  const simulateProcessing = async () => {
    for (let i = 0; i < STEPS.length; i++) {
      setProcessingStep(i);
      await new Promise((r) => setTimeout(r, 800));
    }
    setProcessingStep(null);
  };

  const fetchTree = async (scanId: string) => {
    try {
      setTreeLoading(true);
      setTreeError(null);
      const res = await api.get(`/api/scan/${scanId}/tree`);
      setTreeData(res.data);
    } catch {
      setTreeError('Failed to fetch tree.');
    } finally {
      setTreeLoading(false);
    }
  };

  const fetchInspector = async (fileId: string) => {
    try {
      setInspectorLoading(true);
      setInspectorData(null);
      const res = await api.get(`/api/scan/file/${fileId}`);
      setInspectorData(res.data);
    } catch {
      toast({ title: 'Failed to load file', variant: 'destructive' });
    } finally {
      setInspectorLoading(false);
    }
  };

  // Auto-load from localStorage on mount
  useEffect(() => {
    const savedScanId = localStorage.getItem('last_scan_id');
    if (savedScanId) fetchTree(savedScanId);
  }, []);

  const handleUpload = async (file: File) => {
    if (!file.name.endsWith('.zip')) {
      toast({ title: 'Invalid file', description: 'Please upload a .zip file.', variant: 'destructive' });
      return;
    }
    setUploading(true);
    setTreeData(null);
    setSelectedFileId(null);
    setInspectorData(null);
    try {
      const formData = new FormData();
      formData.append('file', file);
      const res = await api.post('/api/scan/upload', formData);
      const scanId = res.data.scan_id;
      localStorage.setItem('last_scan_id', scanId);
      toast({ title: 'Upload complete', description: `${res.data.files_scanned} file(s) scanned.` });
      await simulateProcessing();
      await fetchTree(scanId);
    } catch (err: any) {
      const msg = err?.response?.data?.error || err?.message || 'Backend connection failed.';
      toast({ title: 'Upload failed', description: msg, variant: 'destructive' });
    } finally {
      setUploading(false);
    }
  };

  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) handleUpload(file);
  };

  const handleFileDrop = (e: React.DragEvent) => {
    e.preventDefault();
    const file = e.dataTransfer.files[0];
    if (file) handleUpload(file);
  };

  const handleUrlScan = async () => {
    if (!url.trim()) return;
    setScanning(true);
    try {
      const res = await api.post('/api/scan/upload', { github_url: url });
      const scanId = res.data.scan_id;
      localStorage.setItem('last_scan_id', scanId);
      toast({ title: 'Scan initiated', description: 'Repository is being analyzed.' });
      await simulateProcessing();
      await fetchTree(scanId);
    } catch (err: any) {
      const msg = err?.response?.data?.error || err?.message || 'Backend not reachable.';
      toast({ title: 'Scan failed', description: msg, variant: 'destructive' });
    } finally {
      setScanning(false);
    }
  };

  const handleFileClick = (fileId: string) => {
    setSelectedFileId(fileId);
    fetchInspector(fileId);
  };

  const fileList = treeData?.tree?.[0]?.children ?? [];
  const treemapData = treeData?.treemap ?? [];
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2

  return (
    <div className="space-y-6">
      <div>
<<<<<<< HEAD
        <h1 className="page-header">Workspace File Tree</h1>
        <p className="page-subtitle">Scanned directory structure with per-file severity and permission weight treemap</p>
      </div>

      <div className="grid grid-cols-2 gap-4">
        {/* File Tree */}
        <div className="enterprise-card">
          <div className="px-4 py-3 border-b border-border">
            <h2 className="text-sm font-medium text-foreground">Directory</h2>
          </div>
          {loading ? (
            <TableSkeleton rows={8} columns={2} />
          ) : !data?.tree?.length ? (
            <EmptyState icon={FolderTree} title="No workspace data" description="Upload a repository to view the file tree." />
          ) : (
            <div className="py-2 max-h-[500px] overflow-y-auto">
              {data.tree.map((node) => <TreeNode key={node.id} node={node} />)}
            </div>
          )}
        </div>

        {/* Treemap */}
        <div className="enterprise-card p-6">
          <h2 className="text-sm font-medium text-foreground mb-1">Permission Weight Treemap</h2>
          <p className="text-xs text-muted-foreground mb-4">Box size represents relative scope consumption</p>
          {loading ? (
            <ChartSkeleton height={400} />
          ) : !data?.treemap?.length ? (
            <EmptyState title="No treemap data" description="Scan a repository to visualize permission weight." />
          ) : (
            <ResponsiveContainer width="100%" height={400}>
              <Treemap
                data={data.treemap}
                dataKey="size"
                aspectRatio={4 / 3}
                content={<CustomTreemapContent />}
              >
                <Tooltip contentStyle={{ fontSize: 11, border: '1px solid #E0E0E0', borderRadius: 4, boxShadow: 'none' }} />
              </Treemap>
            </ResponsiveContainer>
          )}
        </div>
      </div>
=======
        <h1 className="page-header">Code Reconciliation</h1>
        <p className="page-subtitle">Upload a repository, inspect files, and analyze OAuth scope usage</p>
      </div>

      {/* ── SECTION 1: UPLOAD ── */}
      {processingStep !== null && <ProcessingStepper currentStep={processingStep} />}

      <div className="grid grid-cols-2 gap-4">
        <div
          onDragOver={(e) => e.preventDefault()}
          onDrop={handleFileDrop}
          className="enterprise-card border-2 border-dashed border-border flex flex-col items-center justify-center py-10 px-6 hover:border-primary/40 transition-colors"
        >
          {uploading ? (
            <Loader2 className="h-8 w-8 text-primary animate-spin mb-3" />
          ) : (
            <Upload className="h-8 w-8 text-muted-foreground mb-3" />
          )}
          <p className="text-sm font-medium text-foreground mb-1">
            {uploading ? 'Uploading…' : 'Drag & drop a .zip file here'}
          </p>
          <p className="text-xs text-muted-foreground mb-3">Apps Script project archive</p>
          <input type="file" accept=".zip" className="hidden" id="zip-upload" onChange={handleFileSelect} />
          <label htmlFor="zip-upload" className="px-4 py-2 text-xs bg-primary text-white rounded cursor-pointer hover:bg-primary/90">
            Browse File
          </label>
        </div>

        <div className="enterprise-card p-5 flex flex-col justify-center">
          <div className="flex items-center gap-2 mb-3">
            <Link className="h-4 w-4 text-muted-foreground" />
            <span className="text-sm font-medium text-foreground">Scan from GitHub</span>
          </div>
          <div className="flex gap-3">
            <Input
              placeholder="https://github.com/org/repo"
              value={url}
              onChange={(e) => setUrl(e.target.value)}
              className="flex-1 h-9 text-sm"
            />
            <Button onClick={handleUrlScan} disabled={scanning || !url.trim()} size="sm">
              {scanning && <Loader2 className="mr-2 h-3 w-3 animate-spin" />}
              Scan
            </Button>
          </div>
        </div>
      </div>

      {/* ── SECTION 2: FILE TREE + TREEMAP ── */}
      {treeError ? (
        <ErrorBoundaryFallback message={treeError} onRetry={() => setTreeError(null)} />
      ) : (
        <div className="grid grid-cols-2 gap-4">
          <div className="enterprise-card">
            <div className="px-4 py-3 border-b border-border">
              <h2 className="text-sm font-medium text-foreground">Directory</h2>
            </div>
            {treeLoading ? (
              <TableSkeleton rows={6} columns={2} />
            ) : !fileList.length ? (
              <EmptyState icon={FolderTree} title="No workspace data" description="Upload a repository above to see files." />
            ) : (
              <div className="py-2 max-h-[400px] overflow-y-auto">
                {/* Root folder row */}
                <div className="flex items-center gap-2 px-3 py-2 text-sm">
                  <FolderTree className="h-4 w-4 text-primary shrink-0" />
                  <span className="font-medium text-foreground">Scanned Repository</span>
                  <span className="text-xs text-muted-foreground ml-auto">{fileList.length} file(s)</span>
                </div>
                {/* Files nested under root */}
                {fileList.map((file: any, idx: number) => {
                  const PrivIcon = privilegeIcons[file.privilege_status] ?? null;
                  const isLast = idx === fileList.length - 1;
                  return (
                    <button
                      key={file.id}
                      onClick={() => handleFileClick(file.id)}
                      className={`flex items-center gap-2 w-full pl-6 pr-3 py-2 text-sm hover:bg-secondary/50 transition-colors ${selectedFileId === file.id ? 'bg-secondary' : ''}`}
                    >
                      <span className="text-muted-foreground text-xs font-mono">{isLast ? '└─' : '├─'}</span>
                      <FileCode className="h-4 w-4 text-muted-foreground shrink-0" />
                      <span className="flex-1 text-left truncate">{file.name}</span>
                      <StatusDot level={file.severity as any} />
                      {PrivIcon && <PrivIcon className="h-4 w-4 text-muted-foreground" />}
                    </button>
                  );
                })}
              </div>
            )}
          </div>

          <div className="enterprise-card p-6">
            <h2 className="text-sm font-medium text-foreground mb-1">Permission Weight Treemap</h2>
            <p className="text-xs text-muted-foreground mb-4">Size = Scope Usage</p>
            {treeLoading ? (
              <ChartSkeleton height={350} />
            ) : !treemapData.length ? (
              <EmptyState title="No treemap data" description="Scan a repository to see scope weights." />
            ) : (
              <ResponsiveContainer width="100%" height={350}>
                <Treemap
                  data={treemapData}
                  dataKey="size"
                  aspectRatio={4 / 3}
                  content={({ x, y, width, height, name, status }: any) => {
                    const color = status === 'OVERPRIVILEGED' ? '#D32F2F' : status === 'PERFECT' ? '#388E3C' : status === 'UNDERPRIVILEGED' ? '#FBC02D' : '#1A73E8';
                    return (
                      <g>
                        <rect x={x} y={y} width={width} height={height} fill={color} stroke="#fff" strokeWidth={2} rx={4} />
                        {width > 60 && height > 30 && (
                          <text x={x + width / 2} y={y + height / 2} textAnchor="middle" dominantBaseline="middle" fill="#fff" fontSize={11} fontWeight={500}>
                            {name}
                          </text>
                        )}
                      </g>
                    );
                  }}
                >
                  <Tooltip formatter={(value: any, name: any, props: any) => [`${value} scopes`, props?.payload?.name]} />
                </Treemap>
              </ResponsiveContainer>
            )}
          </div>
        </div>
      )}

      {/* ── SECTION 3: CODE INSPECTOR ── */}
      <div className="enterprise-card">
        <div className="px-4 py-3 border-b border-border">
          <h2 className="text-sm font-medium text-foreground">Code Inspector</h2>
        </div>

        {!selectedFileId ? (
          <EmptyState icon={Code2} title="No file selected" description="Click a file from the directory tree above." />
        ) : inspectorLoading ? (
          <div className="p-6 space-y-4">
            <Skeleton className="h-10 w-full" />
            <div className="grid grid-cols-2 gap-4">
              <Skeleton className="h-80" />
              <Skeleton className="h-80" />
            </div>
          </div>
        ) : inspectorData ? (
          <div className="p-4 space-y-4">
            <div className="flex items-center gap-3">
              <span className="text-sm font-medium text-foreground">{inspectorData.file_name}</span>
              <StatusBadge
                level={inspectorData.intent_flag === 'SAFE' ? 'safe' : inspectorData.intent_flag === 'SUSPICIOUS' ? 'warning' : 'danger'}
                label={`Intent: ${inspectorData.intent_flag}`}
              />
            </div>

            <div className="grid grid-cols-2 gap-4">
              <div className="enterprise-card">
                <h3 className="text-xs font-medium p-3 border-b">Source Code</h3>
                <pre className="p-4 text-xs overflow-auto max-h-[400px] whitespace-pre-wrap text-foreground">
                  {inspectorData.source_code}
                </pre>
              </div>

              <div className="enterprise-card">
                <h3 className="text-xs font-medium p-3 border-b">Scope Analysis</h3>
                <div className="p-4 text-xs space-y-3">
                  <div>
                    <p className="font-medium text-muted-foreground uppercase tracking-wider">Requested Scopes</p>
                    {inspectorData.requested_scopes.length > 0 ? (
                      inspectorData.requested_scopes.map((scope: string, i: number) => (
                        <div key={i} className="py-0.5">• {scope}</div>
                      ))
                    ) : (
                      <p className="text-muted-foreground">None</p>
                    )}
                  </div>

                  <div>
                    <p className="font-medium text-muted-foreground uppercase tracking-wider">Used Scopes</p>
                    {inspectorData.used_scopes.length > 0 ? (
                      inspectorData.used_scopes.map((scope: string, i: number) => (
                        <div key={i} className="py-0.5">• {scope}</div>
                      ))
                    ) : (
                      <p className="text-muted-foreground">None detected</p>
                    )}
                  </div>

                  <div>
                    <p className="font-medium text-muted-foreground uppercase tracking-wider">Overprivileged / Unused Scopes</p>
                    {inspectorData.unused_scopes.length > 0 ? (
                      inspectorData.unused_scopes.map((scope: string, i: number) => (
                        <div key={i} className="text-danger py-0.5">• {scope}</div>
                      ))
                    ) : (
                      <p className="text-success">No unused scopes detected.</p>
                    )}
                  </div>

                  <div>
                    <p className="font-medium text-muted-foreground uppercase tracking-wider">Underprivileged / Missing Scopes</p>
                    {inspectorData.missing_scopes.length > 0 ? (
                      inspectorData.missing_scopes.map((scope: string, i: number) => (
                        <div key={i} className="text-warning py-0.5">• {scope}</div>
                      ))
                    ) : (
                      <p className="text-success">No missing scopes detected.</p>
                    )}
                  </div>
                </div>
              </div>
            </div>
          </div>
        ) : null}
      </div>
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
    </div>
  );
}
