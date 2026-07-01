export interface Project {
  id: string;
  name: string;
  description?: string;
  userId: string;
  orgId?: string;
  createdAt: string;
  updatedAt: string;
}

export interface Session {
  id: string;
  projectId: string;
  title?: string;
  connectorType?: ConnectorType;
  createdAt: string;
  updatedAt: string;
}

export interface ProjectCreate {
  name: string;
  description?: string;
}

export interface SessionCreate {
  projectId: string;
  title?: string;
  connectorType?: ConnectorType;
}

export type ConnectorType =
  | 'chatgpt'
  | 'claude'
  | 'gemini'
  | 'cursor'
  | 'vscode'
  | 'cli'
  | 'mcp'
  | 'rest';
