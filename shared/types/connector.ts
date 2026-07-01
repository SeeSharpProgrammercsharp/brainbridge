import { ConnectorType } from './project';

export interface ConnectorMetadata {
  type: ConnectorType;
  version: string;
  platform?: string;
}

export interface MemoryPayload {
  content: string;
  projectId: string;
  sessionId?: string;
  connector: ConnectorMetadata;
  metadata?: Record<string, unknown>;
}

export interface ConnectorInfo {
  type: ConnectorType;
  version: string;
  available: boolean;
}
