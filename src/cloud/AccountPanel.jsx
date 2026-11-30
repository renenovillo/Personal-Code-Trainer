import React, { useState, useEffect } from "react";

// Panel de cuenta: iniciar sesión / crear cuenta, estado de sincronización y cerrar sesión.
export default function AccountPanel({ ui, btn, user, status, lastSync, error, onSignIn, onSignUp, onSignOut, onSyncNow, onClose }) {
  const [mode, setMode] = useState("signin");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState(null); // { ok, text }
  useEffect(() => {
    const onKey = e => { if (e.key === "Escape") onClose(); };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [onClose]);

  const submit = async e => {
    e.preventDefault();
    if (!email.trim() || !password) { setMsg({ ok: false, text: "Escribe tu correo y tu contraseña." }); return; }
    setBusy(true); setMsg(null);
    const r = await (mode === "signin" ? onSignIn : onSignUp)(email.trim(), password);
    setBusy(false);
    if (r && r.error) setMsg({ ok: false, text: r.error });
    else if (r && r.needsConfirmation) setMsg({ ok: true, text: "Cuenta creada. Confirma tu correo desde el enlace que te enviamos y luego inicia sesión." });
  };

  const input = { width: "100%", boxSizing: "border-box", padding: "10px 12px", borderRadius: 9, border: `1px solid ${ui.line}`, fontSize: 14, fontFamily: ui.sans, marginTop: 4 };
  const statusText = {
    saving: "Sincronizando…",
    saved: lastSync ? `Guardado en la nube · ${lastSync.toLocaleTimeString("es-EC", { hour: "2-digit", minute: "2-digit" })}` : "Guardado en la nube",
    error: error || "No se pudo sincronizar.",
    idle: "Conectado",
  }[status] || "";

  return (
    <div onClick={onClose} style={{ position: "fixed", inset: 0, zIndex: 80, background: "rgba(15,27,45,.45)", display: "flex", alignItems: "center", justifyContent: "center", padding: 16 }}>
      <div onClick={e => e.stopPropagation()} role="dialog" aria-modal="true" aria-label="Guardar progreso en la nube"
        style={{ width: "min(420px, 100%)", background: ui.card, borderRadius: 16, padding: 22, boxShadow: "0 20px 50px rgba(0,0,0,.3)", fontFamily: ui.sans, color: ui.ink }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginBottom: 6 }}>
          <div style={{ fontWeight: 800, fontSize: 17 }}>☁ Guardar en la nube</div>
          <button onClick={onClose} aria-label="Cerrar" style={btn("ghost")}>✕</button>
        </div>

        {user ? (
          <>
            <p style={{ fontSize: 13.5, color: ui.sub, lineHeight: 1.55, marginTop: 4 }}>
              Tu progreso se guarda solo en tu cuenta cada vez que avanzas, y se recupera en cualquier dispositivo donde inicies sesión.
            </p>
            <div style={{ background: "#F7F9FB", border: `1px solid ${ui.line}`, borderRadius: 10, padding: "12px 14px", fontSize: 13.5 }}>
              <div style={{ fontWeight: 700, wordBreak: "break-all" }}>{user.email}</div>
              <div style={{ marginTop: 4, color: status === "error" ? ui.err : status === "saved" ? ui.ok : ui.sub }}>
                {status === "saved" ? "✔ " : status === "error" ? "⚠ " : ""}{statusText}
              </div>
            </div>
            <div style={{ display: "flex", gap: 8, marginTop: 14, flexWrap: "wrap" }}>
              <button onClick={onSyncNow} disabled={status === "saving"} style={btn("primary")}>↻ Sincronizar ahora</button>
              <button onClick={onSignOut} style={btn("ghost")}>Cerrar sesión</button>
            </div>
            <p style={{ fontSize: 12, color: ui.sub, marginBottom: 0 }}>Al cerrar sesión, el progreso queda también en este dispositivo.</p>
          </>
        ) : (
          <>
            <p style={{ fontSize: 13.5, color: ui.sub, lineHeight: 1.55, marginTop: 4 }}>
              Sin cuenta, tu progreso vive solo en este navegador: se pierde si se borran los datos del sitio (limpieza al cerrar,
              una extensión, modo incógnito) o si cambias de computadora. Con una cuenta se guarda en la nube y se sincroniza solo.
              Lo que ya tienes aquí se suma a tu cuenta: no se pierde nada.
            </p>
            <div role="tablist" style={{ display: "flex", gap: 4, background: "#EDF1F5", borderRadius: 10, padding: 4, marginBottom: 12 }}>
              {[["signin", "Iniciar sesión"], ["signup", "Crear cuenta"]].map(([k, label]) => (
                <button key={k} role="tab" aria-selected={mode === k} onClick={() => { setMode(k); setMsg(null); }}
                  style={{ flex: 1, border: "none", borderRadius: 8, padding: "8px 10px", cursor: "pointer", fontWeight: 700, fontSize: 13, background: mode === k ? ui.card : "transparent", color: ui.ink, boxShadow: mode === k ? "0 1px 3px rgba(0,0,0,.12)" : "none" }}>
                  {label}
                </button>
              ))}
            </div>
            <form onSubmit={submit}>
              <label style={{ display: "block", fontSize: 12.5, fontWeight: 700, color: ui.sub }}>Correo
                <input type="email" autoComplete="email" value={email} onChange={e => setEmail(e.target.value)} style={input} />
              </label>
              <label style={{ display: "block", fontSize: 12.5, fontWeight: 700, color: ui.sub, marginTop: 10 }}>Contraseña {mode === "signup" && <span style={{ fontWeight: 400 }}>(mínimo 6 caracteres)</span>}
                <input type="password" autoComplete={mode === "signin" ? "current-password" : "new-password"} value={password} onChange={e => setPassword(e.target.value)} style={input} />
              </label>
              <button type="submit" disabled={busy} style={{ ...btn("primary"), width: "100%", marginTop: 14, padding: "10px 14px", opacity: busy ? 0.6 : 1 }}>
                {busy ? "Conectando…" : mode === "signin" ? "Iniciar sesión y sincronizar" : "Crear cuenta y guardar mi progreso"}
              </button>
            </form>
          </>
        )}
        {msg && <div role="status" style={{ marginTop: 12, fontSize: 13, color: msg.ok ? ui.ok : ui.err }}>{msg.text}</div>}
      </div>
    </div>
  );
}
