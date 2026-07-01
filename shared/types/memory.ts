export interface Memory {
  id: string;
  projectId: string;
  sessionId?: string;
  content: string;
  metadata: Record<string, unknown>;
  createdAt: string;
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
