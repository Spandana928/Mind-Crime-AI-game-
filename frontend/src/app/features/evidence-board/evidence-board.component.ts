import { AfterViewInit, Component, ElementRef, OnDestroy, OnInit, ViewChild, effect, inject, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute } from '@angular/router';
import cytoscape, { Core } from 'cytoscape';
import { ApiService } from '../../core/services/api.service';
import { ToastService } from '../../core/services/toast.service';
import { I18nService } from '../../core/services/i18n.service';
import { BoardEdge, BoardNode } from '../../core/models/game.models';

@Component({
  selector: 'mc-evidence-board',
  standalone: true,
  imports: [CommonModule, FormsModule],
  template: `
    <div class="space-y-4">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-3">
        <div>
          <h2 class="font-display text-2xl font-bold">{{ i18n.t('boardTitle') }}</h2>
          <p class="text-xs text-[#94A3B8]">{{ i18n.t('boardDesc') }}</p>
        </div>
        <div class="flex flex-wrap gap-2">
          <button type="button" class="btn-ghost text-xs" (click)="resetLayout()">{{ i18n.t('resetLayout') }}</button>
          <button type="button" class="btn-ghost text-xs" (click)="exportBoard()">{{ i18n.t('exportJson') }}</button>
          <button type="button" class="btn-gold text-xs" (click)="saveBoard()">💾 {{ i18n.t('saveBoard') }}</button>
        </div>
      </div>

      <!-- Create Connection Toolbar -->
      <div class="noir-card rounded-xl p-3 flex flex-wrap items-center gap-2 text-xs">
        <span class="font-meta text-[10px] uppercase text-[#D4AF37] mr-1">{{ i18n.t('linkThread') }}</span>
        <select [(ngModel)]="edgeSource" class="noir-input !w-auto !py-1.5 text-xs">
          <option value="">{{ i18n.t('fromPlaceholder') }}</option>
          @for (n of nodes(); track n.entity_id) {
            <option [value]="n.id || n.entity_id">{{ n.label }}</option>
          }
        </select>
        <select [(ngModel)]="edgeType" class="noir-input !w-auto !py-1.5 text-xs">
          <option value="contradicts">{{ i18n.t('edge_contradicts') }}</option>
          <option value="supports">{{ i18n.t('edge_supports') }}</option>
          <option value="possible_motive">{{ i18n.t('edge_possible_motive') }}</option>
          <option value="confirms_alibi">{{ i18n.t('edge_confirms_alibi') }}</option>
          <option value="disputes_alibi">{{ i18n.t('edge_disputes_alibi') }}</option>
          <option value="related_to">{{ i18n.t('edge_related_to') }}</option>
        </select>
        <select [(ngModel)]="edgeTarget" class="noir-input !w-auto !py-1.5 text-xs">
          <option value="">{{ i18n.t('toPlaceholder') }}</option>
          @for (n of nodes(); track n.entity_id) {
            <option [value]="n.id || n.entity_id">{{ n.label }}</option>
          }
        </select>
        <button type="button" class="btn-crimson !py-1.5 !px-3 text-xs" (click)="addConnection()">{{ i18n.t('connectBtn') }}</button>
      </div>

      <!-- Cytoscape Board Canvas -->
      <div class="noir-card rounded-xl overflow-hidden border border-[#293241]">
        <div #cyHost class="w-full h-[500px] bg-[radial-gradient(#1f2737_1px,transparent_1px)] [background-size:24px_24px] bg-[#0B0F17]"></div>
      </div>

      <div class="flex flex-wrap gap-4 text-[11px] font-meta text-[#94A3B8]">
        <span><span class="inline-block w-3 h-0.5 bg-[#DC2626] mr-1.5 align-middle"></span>{{ i18n.t('legendContradicts') }}</span>
        <span><span class="inline-block w-3 h-0.5 bg-[#22C55E] mr-1.5 align-middle"></span>{{ i18n.t('legendSupports') }}</span>
        <span><span class="inline-block w-3 h-0.5 bg-[#D4AF37] mr-1.5 align-middle"></span>{{ i18n.t('legendTheory') }}</span>
      </div>
    </div>
  `,
})
export class EvidenceBoardComponent implements OnInit, AfterViewInit, OnDestroy {
  @ViewChild('cyHost') hostRef?: ElementRef<HTMLDivElement>;
  private readonly route = inject(ActivatedRoute);
  private readonly api = inject(ApiService);
  private readonly toast = inject(ToastService);
  readonly i18n = inject(I18nService);

  readonly sessionId = signal('');
  readonly nodes = signal<BoardNode[]>([]);
  readonly edges = signal<BoardEdge[]>([]);
  edgeSource = '';
  edgeTarget = '';
  edgeType = 'contradicts';

  private cy?: Core;

  constructor() {
    effect(() => {
      const _lang = this.i18n.lang();
      if (this.sessionId() && _lang) {
        this.loadBoard();
      }
    });
  }

  async ngOnInit(): Promise<void> {
    const sid = this.route.parent?.snapshot.paramMap.get('sessionId') || '';
    this.sessionId.set(sid);
    if (!sid) return;
    await this.loadBoard();
  }

  private loadSeq = 0;

  private async loadBoard(): Promise<void> {
    const seq = ++this.loadSeq;
    const lang = this.i18n.lang();
    const data = await this.api.getBoard(this.sessionId());
    if (seq !== this.loadSeq || lang !== this.i18n.lang()) return;
    this.nodes.set(data.nodes);
    this.edges.set(data.edges);
    setTimeout(() => this.renderGraph(), 0);
  }

  ngAfterViewInit(): void {
    if (this.nodes().length) {
      this.renderGraph();
    }
  }

  ngOnDestroy(): void {
    this.cy?.destroy();
  }

  private renderGraph(): void {
    const container = this.hostRef?.nativeElement;
    if (!container) return;
    this.cy?.destroy();

    const elements = [
      ...this.nodes().map((n) => ({
        data: {
          id: n.id || n.entity_id,
          label: n.label,
          nodeType: n.node_type,
        },
        position: { x: n.position_x, y: n.position_y },
      })),
      ...this.edges().map((e, i) => ({
        data: {
          id: e.id || `edge_${i}`,
          source: e.source_node_id,
          target: e.target_node_id,
          label: e.label || e.connection_type.replace('_', ' '),
          connectionType: e.connection_type,
        },
      })),
    ];

    this.cy = cytoscape({
      container,
      elements,
      style: [
        {
          selector: 'node',
          style: {
            'background-color': (ele) =>
              ele.data('nodeType') === 'suspect'
                ? '#2d161b'
                : ele.data('nodeType') === 'witness'
                ? '#13212d'
                : '#1b202b',
            'border-color': (ele) =>
              ele.data('nodeType') === 'suspect'
                ? '#DC2626'
                : ele.data('nodeType') === 'witness'
                ? '#38BDF8'
                : '#D4AF37',
            'border-width': 2,
            label: 'data(label)',
            color: '#F8FAFC',
            'font-size': 11,
            'font-family': 'Inter, sans-serif',
            'text-valign': 'center',
            'text-wrap': 'wrap',
            'text-max-width': '125px',
            width: 140,
            height: 54,
            shape: 'round-rectangle',
          },
        },
        {
          selector: 'edge',
          style: {
            width: 2.5,
            'curve-style': 'bezier',
            'target-arrow-shape': 'triangle',
            'line-color': (ele) => {
              const t = ele.data('connectionType');
              if (t === 'contradicts' || t === 'disputes_alibi') return '#DC2626';
              if (t === 'supports' || t === 'confirms_alibi') return '#22C55E';
              return '#D4AF37';
            },
            'target-arrow-color': (ele) => {
              const t = ele.data('connectionType');
              if (t === 'contradicts' || t === 'disputes_alibi') return '#DC2626';
              if (t === 'supports' || t === 'confirms_alibi') return '#22C55E';
              return '#D4AF37';
            },
            label: 'data(label)',
            color: '#CBD5E1',
            'font-size': 9,
            'text-background-color': '#080B12',
            'text-background-opacity': 0.85,
            'text-background-padding': '3px',
          },
        },
      ],
      layout: { name: 'preset' },
    });
  }

  addConnection(): void {
    if (!this.edgeSource || !this.edgeTarget || this.edgeSource === this.edgeTarget) {
      this.toast.warning('Pick two distinct nodes to connect.');
      return;
    }
    const newEdge: BoardEdge = {
      source_node_id: this.edgeSource,
      target_node_id: this.edgeTarget,
      connection_type: this.edgeType,
      label: this.edgeType.replace('_', ' '),
      is_player_theory: true,
    };
    this.edges.update((list) => [...list, newEdge]);
    this.cy?.add({
      data: {
        id: `edge_tmp_${Date.now()}`,
        source: newEdge.source_node_id,
        target: newEdge.target_node_id,
        label: newEdge.label,
        connectionType: newEdge.connection_type,
      },
    });
    this.saveBoard();
  }

  resetLayout(): void {
    this.cy?.layout({ name: 'circle', padding: 48 }).run();
  }

  async saveBoard(): Promise<void> {
    if (!this.cy) return;
    const syncedNodes = this.nodes().map((n) => {
      const cyNode = this.cy?.getElementById(n.id || n.entity_id);
      const pos = cyNode?.position() || { x: n.position_x, y: n.position_y };
      return { ...n, position_x: Math.round(pos.x), position_y: Math.round(pos.y) };
    });
    const saved = await this.api.saveBoard(this.sessionId(), {
      nodes: syncedNodes,
      edges: this.edges(),
    });
    this.nodes.set(saved.nodes);
    this.edges.set(saved.edges);
    this.toast.success('Evidence board saved.');
  }

  exportBoard(): void {
    const blob = new Blob([JSON.stringify({ nodes: this.nodes(), edges: this.edges() }, null, 2)], {
      type: 'application/json',
    });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = `mindcrime-board-${this.sessionId()}.json`;
    a.click();
  }
}
