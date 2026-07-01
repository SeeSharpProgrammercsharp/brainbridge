import * as vscode from 'vscode';
import { BrainBridgeClient } from '@brainbridge/sdk';

let client: BrainBridgeClient;

export function activate(context: vscode.ExtensionContext) {
  const config = vscode.workspace.getConfiguration('brainbridge');
  const apiKey = config.get<string>('apiKey') ?? '';
  const gatewayUrl = config.get<string>('gatewayUrl') ?? 'http://localhost:8000';

  client = new BrainBridgeClient({ apiKey, baseUrl: gatewayUrl });

  context.subscriptions.push(
    vscode.commands.registerCommand('brainbridge.saveMemory', saveMemory),
    vscode.commands.registerCommand('brainbridge.recallMemory', recallMemory),
  );
}

async function saveMemory() {
  const editor = vscode.window.activeTextEditor;
  if (!editor) return;

  const content = editor.selection.isEmpty
    ? editor.document.getText()
    : editor.document.getText(editor.selection);

  const projectId = await resolveProjectId();
  if (!projectId) return;

  await client.remember({
    projectId,
    content,
    metadata: { source: 'vscode', file: editor.document.fileName },
  });

  vscode.window.showInformationMessage('BrainBridge: Memory saved.');
}

async function recallMemory() {
  const query = await vscode.window.showInputBox({ prompt: 'What do you want to recall?' });
  if (!query) return;

  const projectId = await resolveProjectId();
  if (!projectId) return;

  const result = await client.recall({ projectId, query });

  const panel = vscode.window.createWebviewPanel(
    'brainbridge',
    'Memory Recall',
    vscode.ViewColumn.Beside,
    {},
  );
  panel.webview.html = `<!DOCTYPE html><body><pre style="white-space:pre-wrap">${escapeHtml(result.context)}</pre></body></html>`;
}

async function resolveProjectId(): Promise<string | undefined> {
  const config = vscode.workspace.getConfiguration('brainbridge');
  const defaultId = config.get<string>('defaultProjectId');
  if (defaultId) return defaultId;
  return vscode.window.showInputBox({ prompt: 'Enter project ID' });
}

function escapeHtml(text: string): string {
  return text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

export function deactivate() {}
