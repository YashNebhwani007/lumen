/**
 * API client for AIDocMind backend.
 * All backend communication goes through here.
 */

const API_BASE = 'http://127.0.0.1:8000';

/**
 * Upload a PDF file to the backend.
 * @param {File} file - The PDF file to upload
 * @param {string|null} sessionId - Optional existing session ID (for multi-PDF)
 * @param {function} onProgress - Progress callback (0-100)
 * @returns {Promise<object>} Upload response with session_id, summary, etc.
 */
export async function uploadPDF(file, sessionId = null, onProgress = null) {
  const formData = new FormData();
  formData.append('file', file);

  const url = sessionId
    ? `${API_BASE}/upload?session_id=${encodeURIComponent(sessionId)}`
    : `${API_BASE}/upload`;

  // Use XMLHttpRequest for progress tracking
  return new Promise((resolve, reject) => {
    const xhr = new XMLHttpRequest();
    xhr.open('POST', url);

    xhr.upload.addEventListener('progress', (e) => {
      if (e.lengthComputable && onProgress) {
        const pct = Math.round((e.loaded / e.total) * 100);
        onProgress(pct);
      }
    });

    xhr.addEventListener('load', () => {
      if (xhr.status >= 200 && xhr.status < 300) {
        resolve(JSON.parse(xhr.responseText));
      } else {
        try {
          const err = JSON.parse(xhr.responseText);
          reject(new Error(err.detail || `Upload failed (${xhr.status})`));
        } catch {
          reject(new Error(`Upload failed (${xhr.status})`));
        }
      }
    });

    xhr.addEventListener('error', () => reject(new Error('Network error during upload')));
    xhr.addEventListener('abort', () => reject(new Error('Upload aborted')));

    xhr.send(formData);
  });
}

/**
 * Send a chat message about the uploaded document.
 * @param {string} query - User's question
 * @param {string} sessionId - Session ID from upload
 * @param {Array} chatHistory - Previous messages [{role, content}]
 * @returns {Promise<object>} Chat response with answer and sources
 */
export async function chatWithDocument(query, sessionId, chatHistory = []) {
  const res = await fetch(`${API_BASE}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      query,
      session_id: sessionId,
      chat_history: chatHistory,
    }),
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || `Chat failed (${res.status})`);
  }

  return res.json();
}

/**
 * Delete a session and all its data.
 * @param {string} sessionId
 */
export async function deleteSession(sessionId) {
  const res = await fetch(`${API_BASE}/session/${sessionId}`, {
    method: 'DELETE',
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || `Delete failed (${res.status})`);
  }

  return res.json();
}

/**
 * Get session info.
 * @param {string} sessionId
 */
export async function getSessionInfo(sessionId) {
  const res = await fetch(`${API_BASE}/session/${sessionId}`);

  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || `Session info failed (${res.status})`);
  }

  return res.json();
}
