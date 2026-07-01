import type { ConnectorType } from '@brainbridge/types';

function detectPlatform(): ConnectorType {
  const host = window.location.hostname;
  if (host.includes('chatgpt.com')) return 'chatgpt';
  if (host.includes('claude.ai')) return 'claude';
  if (host.includes('gemini.google.com')) return 'gemini';
  return 'rest';
}

function captureConversation(): string {
  // TODO: implement platform-specific DOM selectors for clean extraction
  return document.body.innerText.slice(0, 8000);
}

chrome.runtime.onMessage.addListener((message) => {
  if (message.type === 'TRIGGER_SAVE') {
    const content = captureConversation();
    const platform = detectPlatform();

    chrome.runtime.sendMessage({
      type: 'SAVE_MEMORY',
      payload: {
        content,
        projectId: message.projectId,
        connector: { type: platform, version: '1.0' },
        metadata: { url: window.location.href, title: document.title },
      },
    });
  }
});
