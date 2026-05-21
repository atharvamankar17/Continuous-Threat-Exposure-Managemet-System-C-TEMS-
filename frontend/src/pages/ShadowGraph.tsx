<<<<<<< HEAD
import { useRef, useCallback, useState, useEffect } from 'react';
=======
import { useRef, useCallback, useState, useEffect, useMemo } from 'react';
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
import { useApi } from '@/hooks/useApi';
import ErrorBoundaryFallback from '@/components/shared/ErrorBoundaryFallback';
import EmptyState from '@/components/shared/EmptyState';
import ChartSkeleton from '@/components/shared/ChartSkeleton';
<<<<<<< HEAD
import { Network } from 'lucide-react';

interface GraphNode {
  id: string;
  type: 'user' | 'script' | 'file';
  label: string;
}

interface GraphEdge {
  source: string;
  target: string;
}

interface GraphData {
  nodes: GraphNode[];
  edges: GraphEdge[];
}

const nodeColors: Record<string, string> = { user: '#1A73E8', script: '#D32F2F', file: '#388E3C' };

export default function ShadowGraph() {
  const { data, loading, error, refetch } = useApi<GraphData>('/api/graph/topology');
  const containerRef = useRef<HTMLDivElement>(null);
  const [ForceGraph, setForceGraph] = useState<any>(null);
  const [selectedNode, setSelectedNode] = useState<string | null>(null);

  useEffect(() => {
    import('react-force-graph-2d').then((mod) => setForceGraph(() => mod.default));
  }, []);

  const graphData = data ? {
    nodes: data.nodes.map((n) => ({ ...n, color: nodeColors[n.type] || '#5F6368' })),
    links: data.edges.map((e) => ({ source: e.source, target: e.target })),
  } : { nodes: [], links: [] };

  const handleNodeClick = useCallback((node: any) => {
    setSelectedNode(node.id === selectedNode ? null : node.id);
  }, [selectedNode]);

  const nodeCanvasObject = useCallback((node: any, ctx: CanvasRenderingContext2D, globalScale: number) => {
    const isSelected = selectedNode === node.id;
    const isNeighbor = selectedNode && graphData.links.some(
      (l: any) => (l.source?.id === selectedNode && l.target?.id === node.id) || (l.target?.id === selectedNode && l.source?.id === node.id)
    );
    const dimmed = selectedNode && !isSelected && !isNeighbor;

    const r = 6;
    ctx.beginPath();
    ctx.arc(node.x, node.y, r, 0, 2 * Math.PI);
    ctx.fillStyle = dimmed ? '#E0E0E0' : (node.color || '#5F6368');
    ctx.fill();

=======
import { Network, X, Fingerprint } from 'lucide-react';

let ForceGraph2D: any = null;

export default function ShadowGraph() {
  const { data, loading, error, refetch } = useApi<any>('/api/graph/topology');
  const containerRef = useRef<HTMLDivElement>(null);
  const [graphReady, setGraphReady] = useState(false);
  const [selectedNode, setSelectedNode] = useState<any>(null);
  const [highlightNodes, setHighlightNodes] = useState(new Set());
  const [highlightLinks, setHighlightLinks] = useState(new Set());

  useEffect(() => {
    if (!ForceGraph2D) {
      import('react-force-graph-2d').then((mod) => {
        ForceGraph2D = mod.default;
        setGraphReady(true);
      });
    } else { setGraphReady(true); }
  }, []);

  // Update highlights when a node is clicked
  const handleNodeClick = useCallback((node: any) => {
    if (selectedNode?.id === node.id) {
      setSelectedNode(null);
      setHighlightNodes(new Set());
      setHighlightLinks(new Set());
      return;
    }

    const neighbors = new Set();
    const links = new Set();
    
    // Find all connected nodes and links
    data.edges.forEach((edge: any) => {
      if (edge.source === node.id || edge.target === node.id) {
        neighbors.add(edge.source);
        neighbors.add(edge.target);
        links.add(edge);
      }
    });

    neighbors.add(node.id);
    setSelectedNode(node);
    setHighlightNodes(neighbors);
    setHighlightLinks(links);
  }, [data, selectedNode]);

  const nodeCanvasObject = useCallback((node: any, ctx: CanvasRenderingContext2D, globalScale: number) => {
    const isHighlighted = highlightNodes.has(node.id);
    const isSelected = selectedNode?.id === node.id;
    const r = isSelected ? 8 : 5;
    
    // Dim non-connected nodes
    const alpha = highlightNodes.size > 0 && !isHighlighted ? 0.1 : 1;
    
    ctx.beginPath();
    ctx.arc(node.x, node.y, r, 0, 2 * Math.PI, false);
    ctx.fillStyle = isSelected ? '#1A73E8' : (node.color || '#5F6368');
    ctx.globalAlpha = alpha;
    ctx.fill();

    // Selection ring
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
    if (isSelected) {
      ctx.strokeStyle = '#202124';
      ctx.lineWidth = 2;
      ctx.stroke();
    }

<<<<<<< HEAD
    const fontSize = 10 / globalScale;
    if (globalScale > 0.6) {
      ctx.font = `${fontSize}px Inter, sans-serif`;
      ctx.fillStyle = dimmed ? '#BDBDBD' : '#5F6368';
      ctx.textAlign = 'center';
      ctx.fillText(node.label || node.id, node.x, node.y + r + fontSize + 2);
    }
  }, [selectedNode, graphData.links]);

  const linkColor = useCallback((link: any) => {
    if (!selectedNode) return '#E0E0E0';
    const s = link.source?.id || link.source;
    const t = link.target?.id || link.target;
    return (s === selectedNode || t === selectedNode) ? '#202124' : '#F5F5F5';
  }, [selectedNode]);
=======
    if (globalScale > 1.2 || isHighlighted) {
      const fontSize = 12 / globalScale;
      ctx.font = `${isSelected ? 'bold' : 'normal'} ${fontSize}px Inter`;
      ctx.textAlign = 'center';
      ctx.fillStyle = alpha === 1 ? '#374151' : '#D1D5DB';
      ctx.fillText(node.label, node.x, node.y + r + fontSize + 2);
    }
    ctx.globalAlpha = 1;
  }, [highlightNodes, selectedNode]);
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2

  if (error) return <ErrorBoundaryFallback message={error} onRetry={refetch} />;

  return (
<<<<<<< HEAD
    <div className="space-y-6">
      <div>
        <h1 className="page-header">Shadow Automation Graph</h1>
        <p className="page-subtitle">Interactive network topology — click a node to highlight its connections</p>
      </div>

      <div className="enterprise-card">
        <div className="px-4 py-3 border-b border-border flex items-center justify-between">
          <div className="flex gap-4">
            {(['user', 'script', 'file'] as const).map((type) => (
              <div key={type} className="flex items-center gap-1.5">
                <span className="w-2.5 h-2.5 rounded-full" style={{ backgroundColor: nodeColors[type] }} />
                <span className="text-xs text-muted-foreground capitalize">{type}</span>
              </div>
            ))}
          </div>
          {selectedNode && (
            <button onClick={() => setSelectedNode(null)} className="text-xs text-primary hover:underline">
              Clear selection
            </button>
          )}
        </div>

        {loading || !ForceGraph ? (
          <ChartSkeleton height={500} />
        ) : !data?.nodes?.length ? (
          <EmptyState icon={Network} title="No graph data available" description="Run a scan to generate the shadow automation topology." />
        ) : (
          <div ref={containerRef} className="w-full" style={{ height: 500 }}>
            <ForceGraph
              graphData={graphData}
              width={containerRef.current?.clientWidth || 800}
              height={500}
              nodeCanvasObject={nodeCanvasObject}
              onNodeClick={handleNodeClick}
              linkColor={linkColor}
              linkWidth={1}
              backgroundColor="#FAFAFA"
              cooldownTicks={100}
              nodeRelSize={6}
            />
=======
    <div className="space-y-4">
      <div className="flex justify-between items-end">
        <div>
          <h1 className="page-header">Shadow Automation Graph</h1>
          <p className="page-subtitle">Visualizing permission pathways for Student Insight Engine</p>
        </div>
        <div className="flex gap-4 bg-white px-3 py-1.5 rounded-md border border-border text-[10px] font-bold uppercase tracking-wider">
          <div className="flex items-center gap-1.5"><span className="w-2 h-2 rounded-full bg-[#1A73E8]"/> User</div>
          <div className="flex items-center gap-1.5"><span className="w-2 h-2 rounded-full bg-[#D32F2F]"/> Script</div>
          <div className="flex items-center gap-1.5"><span className="w-2 h-2 rounded-full bg-[#388E3C]"/> Asset</div>
        </div>
      </div>

      <div ref={containerRef} className="relative border rounded-xl bg-[#FAFBFC] overflow-hidden" style={{ height: '550px' }}>
        {(loading || !graphReady) ? (
          <ChartSkeleton height={550} />
        ) : !data?.nodes?.length ? (
          <EmptyState icon={Network} title="No topology mapped" description="Scan the repository to generate the graph." />
        ) : (
          <ForceGraph2D
            graphData={{
              nodes: data.nodes.map((n: any) => ({ ...n, color: n.type === 'user' ? '#1A73E8' : n.type === 'script' ? '#D32F2F' : '#388E3C' })),
              links: data.edges.map((e: any) => ({ source: e.source, target: e.target, val: e }))
            }}
            width={containerRef.current?.clientWidth || 800}
            height={550}
            nodeCanvasObject={nodeCanvasObject}
            onNodeClick={handleNodeClick}
            linkColor={(link: any) => highlightNodes.has(link.source.id) && highlightNodes.has(link.target.id) ? '#1A73E8' : '#E5E7EB'}
            linkWidth={(link: any) => highlightNodes.has(link.source.id) && highlightNodes.has(link.target.id) ? 2 : 1}
          />
        )}

        {selectedNode && (
          <div className="absolute top-4 right-4 w-64 bg-white/90 backdrop-blur-md border border-border rounded-lg shadow-xl p-4 animate-in fade-in zoom-in duration-200">
            <div className="flex items-center justify-between mb-3">
              <div className="p-1.5 bg-primary/10 rounded-md"><Fingerprint className="h-4 w-4 text-primary" /></div>
              <X className="h-4 w-4 text-muted-foreground cursor-pointer" onClick={() => {setSelectedNode(null); setHighlightNodes(new Set());}} />
            </div>
            <p className="text-xs font-bold text-muted-foreground uppercase tracking-widest mb-1">{selectedNode.type}</p>
            <p className="text-sm font-semibold text-foreground mb-3">{selectedNode.label}</p>
            <div className="pt-3 border-t border-dashed border-border">
              <p className="text-[11px] text-muted-foreground leading-relaxed">
                Connected to <strong>{highlightNodes.size - 1}</strong> other entities in this workspace.
              </p>
            </div>
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
          </div>
        )}
      </div>
    </div>
  );
<<<<<<< HEAD
}
=======
}
>>>>>>> 6fa0bb152b412c5cbe31a01a2f931c9ca95a72f2
