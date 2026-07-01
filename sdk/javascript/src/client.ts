export interface BrainBridgeConfig {
  apiKey: string;
  baseUrl?: string;
}

export interface RememberRequest {
  projectId: string;
  sessionId?: string;
  content: string;
  metadata?: Record<string, unknown>;
}

export interface RecallRequest {
  projectId: string;
  query: string;
  limit?: number;
}

export interface RecallResult {
  memories: Array<{ content: string; score: number }>;
  context: string;
}

export class BrainBridgeClient {
  private baseUrl: string;
  private headers: Record<string, string>;

  constructor(config: BrainBridgeConfig) {
    this.baseUrl = (config.baseUrl ?? 'https://api.brainbridge.dev').replace(/\/$/, '');
    this.headers = {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${config.apiKey}`,
    };
  }

  async remember(req: RememberRequest): Promise<{ id: string }> {
    const resp = await fetch(`${this.baseUrl}/memory/remember`, {
      method: 'POST',
      headers: this.headers,
      body: JSON.stringify({
        project_id: req.projectId,
        session_id: req.sessionId,
        content: req.content,
        metadata: req.metadata ?? {},
      }),
    });
    return resp.json();
  }

  async recall(req: RecallRequest): Promise<RecallResult> {
    const resp = await fetch(`${this.baseUrl}/memory/recall`, {
      method: 'POST',
      headers: this.headers,
      body: JSON.stringify({
        project_id: req.projectId,
        query: req.query,
        limit: req.limit ?? 10,
      }),
    });
    return resp.json();
  }

  async forget(memoryId: string): Promise<{ status: string }> {
    const resp = await fetch(`${this.baseUrl}/memory/${memoryId}`, {
      method: 'DELETE',
      headers: this.headers,
    });
    return resp.json();
  }

  async createProject(name: string, description?: string): Promise<{ id: string; name: string }> {
    const resp = await fetch(`${this.baseUrl}/projects/`, {
      method: 'POST',
      headers: this.headers,
      body: JSON.stringify({ name, description }),
    });
    return resp.json();
  }

  async listProjects(): Promise<Array<{ id: string; name: string }>> {
    const resp = await fetch(`${this.baseUrl}/projects/`, { headers: this.headers });
    return resp.json();
  }
}
