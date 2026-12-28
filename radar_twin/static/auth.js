/* Optional admin token sign-in UI — hidden automatically when RADAR_ADMIN_TOKEN is unset. */
(function () {
  let AUTH_STATE = { auth_enabled: false, authenticated: true };

  function ensureModal() {
    let modal = document.getElementById('radarAuthModal');
    if (modal) return modal;
    modal = document.createElement('div');
    modal.id = 'radarAuthModal';
    modal.style.cssText = 'display:none;position:fixed;inset:0;z-index:120;background:rgba(15,23,42,0.5);align-items:center;justify-content:center;padding:16px;';
    modal.innerHTML = `
      <div style="background:#fff;border:1px solid #e2e8f0;border-radius:12px;width:min(380px,100%);padding:20px;box-shadow:0 20px 50px rgba(0,0,0,0.22);font-family:Inter,system-ui,sans-serif;">
        <div style="font-size:15px;font-weight:700;color:#0f172a;margin-bottom:4px;">Admin Sign-In Required</div>
        <div style="font-size:12.5px;color:#64748b;margin-bottom:14px;">Enter the workspace admin token to approve changes, run scans, or generate AI course docs.</div>
        <form id="radarAuthForm" style="display:flex;flex-direction:column;gap:10px;">
          <input id="radarAuthInput" type="password" placeholder="Admin token…" autocomplete="current-password" required
            style="height:36px;padding:0 12px;border:1px solid #cbd5e1;border-radius:8px;font-size:13px;outline:none;" />
          <div id="radarAuthErr" style="display:none;font-size:12px;color:#b91c1c;"></div>
          <div style="display:flex;justify-content:flex-end;gap:8px;margin-top:4px;">
            <button type="button" id="radarAuthCancel" style="height:34px;padding:0 12px;border:1px solid #cbd5e1;border-radius:8px;background:#fff;font-size:12.5px;cursor:pointer;">Cancel</button>
            <button type="submit" id="radarAuthSubmit" style="height:34px;padding:0 14px;border:none;border-radius:8px;background:#2563eb;color:#fff;font-weight:600;font-size:12.5px;cursor:pointer;">Sign In</button>
          </div>
        </form>
      </div>`;
    document.body.appendChild(modal);

    document.getElementById('radarAuthCancel').addEventListener('click', () => {
      modal.style.display = 'none';
    });
    modal.addEventListener('click', (e) => {
      if (e.target === modal) modal.style.display = 'none';
    });
    document.getElementById('radarAuthForm').addEventListener('submit', async (e) => {
      e.preventDefault();
      const input = document.getElementById('radarAuthInput');
      const errEl = document.getElementById('radarAuthErr');
      const btn = document.getElementById('radarAuthSubmit');
      errEl.style.display = 'none';
      btn.disabled = true;
      btn.textContent = 'Checking…';
      try {
        const res = await origFetch('/api/auth/login', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ token: input.value.trim() }),
        });
        const data = await res.json();
        if (!res.ok || !data.ok) {
          errEl.textContent = data.error || 'Invalid token';
          errEl.style.display = 'block';
          return;
        }
        input.value = '';
        modal.style.display = 'none';
        AUTH_STATE.authenticated = true;
        renderAuthButton();
        if (typeof window.toast === 'function') window.toast('Signed in as Admin');
      } catch (err) {
        errEl.textContent = 'Network error — please try again.';
        errEl.style.display = 'block';
      } finally {
        btn.disabled = false;
        btn.textContent = 'Sign In';
      }
    });
    return modal;
  }

  function openAuthModal() {
    const modal = ensureModal();
    document.getElementById('radarAuthErr').style.display = 'none';
    modal.style.display = 'flex';
    setTimeout(() => document.getElementById('radarAuthInput').focus(), 40);
  }

  function renderAuthButton() {
    let btn = document.getElementById('radarAuthBtn');
    if (!AUTH_STATE.auth_enabled) {
      if (btn) btn.remove();
      return;
    }
    const host = document.querySelector('.header-actions') || document.querySelector('header .actions');
    if (!host) return;
    if (!btn) {
      btn = document.createElement('button');
      btn.type = 'button';
      btn.id = 'radarAuthBtn';
      btn.className = 'btn';
      btn.addEventListener('click', async () => {
        if (AUTH_STATE.authenticated) {
          await origFetch('/api/auth/logout', { method: 'POST' });
          AUTH_STATE.authenticated = false;
          renderAuthButton();
          if (typeof window.toast === 'function') window.toast('Signed out');
        } else {
          openAuthModal();
        }
      });
      host.prepend(btn);
    }
    btn.textContent = AUTH_STATE.authenticated ? 'Admin · Sign Out' : 'Admin Sign In';
  }

  const origFetch = window.fetch.bind(window);
  window.fetch = async function (...args) {
    const res = await origFetch(...args);
    if (res.status === 401 && AUTH_STATE.auth_enabled) {
      const url = typeof args[0] === 'string' ? args[0] : (args[0] && args[0].url) || '';
      if (!url.includes('/api/auth/login')) {
        AUTH_STATE.authenticated = false;
        renderAuthButton();
        openAuthModal();
      }
    }
    return res;
  };

  async function initAuth() {
    try {
      const res = await origFetch('/api/auth/status');
      if (!res.ok) return;
      AUTH_STATE = await res.json();
      renderAuthButton();
    } catch (_) {
      // ignore if offline
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initAuth);
  } else {
    initAuth();
  }
})();
