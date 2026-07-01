import type { MemoryPayload } from '@brainbridge/types';

const GATEWAY_URL = 'http://localhost:8000';

chrome.runtime.onMessage.addListener((message, _sender, sendResponse) => {
  if (message.type === 'SAVE_MEMORY') {
    saveMemory(message.payload).then(sendResponse);
    return true;
  }
  if (message.type === 'RECALL_MEMORY') {
    recallMemory(message.payload).then(sendResponse);
    return true;
  }
});

async function getToken(): Promise<string> {
  return new Promise((resolve) =>
    chrome.storage.local.get('token', (r) => resolve(r['token'] ?? ''))
  );
}

async function saveMemory(payload: MemoryPayload): Promise<{ id: string }> {
  const token = await getToken();
  const resp = await fetch(`${GATEWAY_URL}/memory/remember`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` },
    body: JSON.stringify({
      project_id: payload.projectId,
      session_id: payload.sessionId,
      content: payload.content,
      metadata: { ...payload.metadata, connector: payload.connector },
    }),
  });
  return resp.json();
}

async function recallMemory(payload: {
  projectId: string;
  query: string;
}): Promise<{ context: string }> {
  const token = await getToken();
  const resp = await fetch(`${GATEWAY_URL}/memory/recall`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` },
    body: JSON.stringify({ project_id: payload.projectId, query: payload.query }),
  });
  return resp.json();
}
