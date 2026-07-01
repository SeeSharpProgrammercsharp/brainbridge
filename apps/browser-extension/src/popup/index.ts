const GATEWAY_URL = 'http://localhost:8000';

document.addEventListener('DOMContentLoaded', async () => {
  const saveBtn = document.getElementById('save-btn') as HTMLButtonElement;
  const statusEl = document.getElementById('status') as HTMLElement;
  const projectSelect = document.getElementById('project-select') as HTMLSelectElement;

  await loadProjects(projectSelect);

  saveBtn.addEventListener('click', async () => {
    const projectId = projectSelect.value;
    if (!projectId) {
      statusEl.textContent = 'Select a project first';
      return;
    }

    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    if (!tab.id) return;

    chrome.tabs.sendMessage(tab.id, { type: 'TRIGGER_SAVE', projectId });
    statusEl.textContent = 'Saving...';
    setTimeout(() => { statusEl.textContent = 'Saved!'; }, 1200);
  });
});

async function loadProjects(select: HTMLSelectElement) {
  const token: string = await new Promise((r) =>
    chrome.storage.local.get('token', (res) => r(res['token'] ?? ''))
  );

  try {
    const resp = await fetch(`${GATEWAY_URL}/projects/`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    const projects: Array<{ id: string; name: string }> = await resp.json();

    const placeholder = document.createElement('option');
    placeholder.value = '';
    placeholder.textContent = '— Select Project —';
    select.appendChild(placeholder);

    for (const p of projects) {
      const opt = document.createElement('option');
      opt.value = p.id;
      opt.textContent = p.name;
      select.appendChild(opt);
    }
  } catch {
    const opt = document.createElement('option');
    opt.value = '';
    opt.textContent = 'Could not load projects';
    select.appendChild(opt);
  }
}
