import React, { useState } from "react";
import DS from "./content.json";
import { emptyDs } from "./shared.js";
import { itemKey, TicketCard, LessonBlock } from "../route/parts.jsx";

/* ============================================================
   RUTA DATOS · Ciencia de datos: Integridad Cívica (módulos 0 a 12)
   Se carga bajo demanda desde App.jsx. Contenido: content/ds/*.py
   ============================================================ */

const LAST = DS.modules.length - 1;
const MIN_CHARS = 40;
const phaseById = id => DS.phases.find(p => p.id === id);
const fmtDate = iso => { const [y, m, d] = iso.split("-").map(Number); return new Date(y, m - 1, d).toLocaleDateString("es-EC", { day: "numeric", month: "short", year: "numeric" }); };

// ---------- Prueba de salida ----------
function ExitCard({ mod, saved, kit, onPass, onRedo }) {
  const { ui, btn } = kit;
  const [text, setText] = useState(saved ? saved.text || "" : "");
  const [compare, setCompare] = useState(false);
  const ready = text.trim().length >= MIN_CHARS;
  const model = (
    <div style={{ marginTop: 12, background: "#FFF9F0", border: "1px solid #F0DFC2", borderRadius: 10, padding: "12px 14px", fontSize: 13.5, lineHeight: 1.6 }}>
      <b style={{ color: "#8A5F12" }}>Para comparar: </b>{mod.exit.model}
    </div>
  );
  return (
    <section style={{ background: saved ? "#F0FAF7" : ui.card, border: `1px solid ${saved ? "#BFE3D9" : ui.line}`, borderLeft: `4px solid ${ui.ok}`, borderRadius: 12, padding: "16px 18px", margin: "22px 0 18px" }}>
      <div style={{ fontWeight: 800, fontSize: 12, letterSpacing: 1, textTransform: "uppercase", color: ui.sub, marginBottom: 6 }}>🎯 Prueba de salida · +50 XP</div>
      <div style={{ fontSize: 15, fontWeight: 700, lineHeight: 1.5 }}>{mod.exit.prompt}</div>
      {saved ? (
        <>
          <div style={{ color: ui.ok, fontWeight: 700, fontSize: 13, margin: "10px 0 6px" }}>✔ Superada el {fmtDate(saved.date)}</div>
          {saved.text && <p style={{ margin: 0, fontSize: 13.5, lineHeight: 1.6, whiteSpace: "pre-wrap", overflowWrap: "anywhere" }}>{saved.text}</p>}
          {model}
          <button onClick={() => { setCompare(false); onRedo(mod.n); }} style={{ ...btn("ghost"), marginTop: 12 }}>Rehacer la prueba</button>
        </>
      ) : (
        <>
          <textarea value={text} onChange={e => setText(e.target.value)} maxLength={4000} aria-label="Tu respuesta a la prueba de salida" placeholder="Escribe con tus palabras, sin mirar las lecciones."
            style={{ width: "100%", minHeight: 120, marginTop: 10, padding: "10px 12px", borderRadius: 9, border: `1px solid ${ui.line}`, fontFamily: ui.sans, fontSize: 16, lineHeight: 1.5, resize: "vertical", boxSizing: "border-box", color: ui.ink }} />
          {!compare && (
            <div style={{ display: "flex", gap: 10, alignItems: "center", flexWrap: "wrap", marginTop: 8 }}>
              <button onClick={() => setCompare(true)} disabled={!ready} style={{ ...btn("primary"), opacity: ready ? 1 : 0.5 }}>Comparar mi respuesta</button>
              {!ready && <span style={{ fontSize: 12.5, color: ui.sub }}>Escribe un par de frases para comparar.</span>}
            </div>
          )}
          {compare && (
            <>
              {model}
              <p style={{ fontSize: 13.5, margin: "12px 0 8px" }}>¿Tu respuesta tiene las ideas principales? Si te faltó algo, corrígela con tus palabras antes de registrarla.</p>
              <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
                <button onClick={() => onPass(mod.n, text.trim())} disabled={!ready} style={{ ...btn("primary"), opacity: ready ? 1 : 0.5 }}>Sí, la tengo</button>
                <button onClick={() => setCompare(false)} style={btn("ghost")}>Todavía no</button>
              </div>
            </>
          )}
        </>
      )}
    </section>
  );
}

// ---------- Página de un módulo ----------
function ModulePage({ mod, progress, kit, setView, onSolved, onPass, onRedo }) {
  const { ui, btn, ExerciseCard, langs, setCheatLang, Chevron } = kit;
  const phase = phaseById(mod.phase);
  const firstOpen = Math.max(0, mod.lessons.findIndex(l => l.items.some(it => !progress.done[itemKey(it)])));
  const [openIdx, setOpenIdx] = useState(() => new Set([firstOpen]));
  const [showSummary, setShowSummary] = useState(false);
  const toggle = i => setOpenIdx(s => { const c = new Set(s); c.has(i) ? c.delete(i) : c.add(i); return c; });
  const done = mod.items.filter(it => progress.done[itemKey(it)]).length;
  const scen = mod.scenario;
  return (
    <>
      <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 14, flexWrap: "wrap", gap: 8 }}>
        <button onClick={() => setView({ page: "ds" })} style={btn("ghost")}>← Volver a la Ruta Datos</button>
        <button onClick={() => setCheatLang(langs.python)} style={{ ...btn("ghost"), border: `1px solid ${ui.line}` }}>📄 Python</button>
      </div>
      <div style={{ fontSize: 11, fontWeight: 800, letterSpacing: 1.2, textTransform: "uppercase", color: phase.color }}>Módulo {mod.n} · {phase.title}</div>
      <h1 style={{ fontSize: 22, margin: "4px 0 6px" }}>{mod.title}</h1>
      <p style={{ fontSize: 16, lineHeight: 1.5, margin: "0 0 8px" }}>{mod.question}</p>
      <div style={{ fontSize: 13, color: ui.sub, marginBottom: 10 }}>{mod.lessons.length} lecciones · {mod.lessons.reduce((s, l) => s + l.minutes, 0)} min de estudio · 🧪 {done}/{mod.items.length} ejercicios</div>
      <div style={{ display: "flex", gap: 6, flexWrap: "wrap", marginBottom: 14 }}>
        {mod.learn.map(t => <span key={t} style={{ fontSize: 12.5, background: "#EDF1F5", borderRadius: 999, padding: "4px 10px", color: ui.ink }}>{t}</span>)}
      </div>
      {mod.principle && (
        <div style={{ background: ui.ink, color: "#fff", borderRadius: 12, padding: "14px 18px", marginBottom: 14 }}>
          <div style={{ fontSize: 11, fontWeight: 800, letterSpacing: 1, textTransform: "uppercase", color: "rgba(255,255,255,.7)", marginBottom: 4 }}>El principio</div>
          <div style={{ fontSize: 16, fontWeight: 700, lineHeight: 1.45 }}>{mod.principle}</div>
        </div>
      )}
      <div style={{ background: ui.card, border: `1px solid ${ui.line}`, borderLeft: `4px solid ${phase.color}`, borderRadius: 12, padding: "12px 18px", marginBottom: 18 }}>
        <button onClick={() => setShowSummary(!showSummary)} aria-expanded={showSummary} style={{ background: "transparent", border: "none", padding: 0, cursor: "pointer", fontWeight: 800, fontSize: 12, letterSpacing: 1, textTransform: "uppercase", color: ui.sub, display: "flex", alignItems: "center", gap: 8, textAlign: "left" }}>
          <Chevron open={showSummary} /> Resumen del módulo en 60 segundos
        </button>
        {showSummary && <ul style={{ margin: "8px 0 0", paddingLeft: 18, fontSize: 14, lineHeight: 1.7 }}>{mod.summary.map((t, i) => <li key={i}>{t}</li>)}</ul>}
      </div>

      {mod.lessons.map((l, i) => (
        <LessonBlock key={i} lesson={l} index={i} open={openIdx.has(i)} onToggle={() => toggle(i)} progress={progress} kit={kit} onSolved={onSolved} sources={DS.sources} />
      ))}

      <section style={{ marginTop: 22 }}>
        <div style={{ fontWeight: 800, fontSize: 12, letterSpacing: 1, textTransform: "uppercase", color: ui.accent, marginBottom: 8 }}>🏢 Escenario del módulo · {DS.client.name}</div>
        <TicketCard ticket={scen.ticket} title={scen.title} kit={kit} />
        <ExerciseCard key={scen.id} exercise={scen} lang={langs.python} kind="case" progress={progress} onSolved={onSolved} />
      </section>

      <ExitCard mod={mod} saved={progress.ds.exits[mod.n]} kit={kit} onPass={onPass} onRedo={onRedo} />

      <div style={{ display: "flex", justifyContent: "space-between", gap: 8, marginTop: 8, flexWrap: "wrap" }}>
        {mod.n > 0 ? <button onClick={() => setView({ page: "ds-mod", n: mod.n - 1 })} style={btn("ghost")}>← Módulo {mod.n - 1}</button> : <span />}
        {mod.n < LAST && <button onClick={() => setView({ page: "ds-mod", n: mod.n + 1 })} style={btn("ghost")}>Módulo {mod.n + 1} →</button>}
      </div>
    </>
  );
}

// ---------- Vista general ----------
function Overview({ progress, kit, setView }) {
  const { ui, btn, Chevron } = kit;
  const passed = n => !!progress.ds.exits[n];
  const current = DS.modules.find(m => !passed(m.n));
  const focus = current || DS.modules[LAST];
  const [open, setOpen] = useState(() => ({ [focus.phase]: true }));
  const toggle = k => setOpen(o => ({ ...o, [k]: !o[k] }));
  const doneOf = m => m.items.filter(it => progress.done[itemKey(it)]).length;
  const totalItems = DS.modules.reduce((s, m) => s + m.items.length, 0);
  const totalDone = DS.modules.reduce((s, m) => s + doneOf(m), 0);
  const nPassed = DS.modules.filter(m => passed(m.n)).length;
  const card = { background: ui.card, border: `1px solid ${ui.line}`, borderRadius: 14, padding: "16px 18px", marginBottom: 16 };
  const label = { fontWeight: 800, fontSize: 11.5, letterSpacing: 1, textTransform: "uppercase", color: ui.sub };
  const fold = (k, title, body) => (
    <div style={card}>
      <button onClick={() => toggle(k)} aria-expanded={!!open[k]} style={{ background: "transparent", border: "none", padding: 0, cursor: "pointer", display: "flex", alignItems: "center", gap: 8, textAlign: "left", ...label }}>
        <Chevron open={!!open[k]} /> {title}
      </button>
      {open[k] && <div style={{ marginTop: 10 }}>{body}</div>}
    </div>
  );
  return (
    <>
      <h1 style={{ fontSize: 24, margin: "4px 0 4px" }}>{DS.title}</h1>
      <p style={{ color: ui.sub, marginTop: 0, fontSize: 14 }}>{DS.subtitle}</p>
      <p style={{ fontSize: 14, lineHeight: 1.6, marginTop: 0 }}>{DS.summary}</p>

      <div style={{ ...card, background: "#0B3B33", color: "#fff", border: "none" }}>
        <div style={{ ...label, color: "rgba(255,255,255,.75)" }}>{current ? `Módulo ${focus.n} de ${LAST} · avanzas a tu ritmo` : "Ruta completada"}</div>
        <div style={{ fontSize: 19, fontWeight: 800, margin: "6px 0 4px" }}>{focus.title}</div>
        <div style={{ fontSize: 14, color: "rgba(255,255,255,.88)" }}>{focus.question}</div>
        <div style={{ display: "flex", gap: 14, alignItems: "center", flexWrap: "wrap", marginTop: 12 }}>
          <button onClick={() => setView({ page: "ds-mod", n: focus.n })} style={{ ...btn("ghost"), background: "#fff", color: "#0B3B33" }}>{current ? `${totalDone ? "Continuar" : "Empezar"} en el módulo ${focus.n} →` : "Repasar el proyecto →"}</button>
          <span style={{ fontFamily: ui.mono, fontSize: 13 }}>🎯 {nPassed}/{DS.modules.length} pruebas · 🧪 {totalDone}/{totalItems}</span>
        </div>
      </div>

      {DS.phases.map(p => {
        const mods = DS.modules.filter(m => m.phase === p.id);
        const ok = mods.filter(m => passed(m.n)).length;
        const isOpen = !!open[p.id];
        return (
          <section key={p.id} style={{ marginBottom: 12 }}>
            <button onClick={() => toggle(p.id)} aria-expanded={isOpen}
              style={{ width: "100%", display: "flex", alignItems: "center", gap: 12, background: ui.card, border: `1px solid ${ui.line}`, borderLeft: `5px solid ${p.color}`, borderRadius: 12, padding: "12px 16px", cursor: "pointer", textAlign: "left" }}>
              <Chevron open={isOpen} />
              <span style={{ flex: 1, minWidth: 0 }}>
                <span style={{ display: "block", fontSize: 11, fontWeight: 800, letterSpacing: 1, textTransform: "uppercase", color: p.color }}>{p.from === p.to ? `Módulo ${p.from}` : `Módulos ${p.from} a ${p.to}`}</span>
                <span style={{ fontSize: 15.5, fontWeight: 800, color: ui.ink }}>{p.title}</span>
              </span>
              <span style={{ fontFamily: ui.mono, fontSize: 12, color: ok === mods.length ? ui.ok : ui.sub, whiteSpace: "nowrap" }}>{ok === mods.length ? "✅ " : ""}🎯 {ok}/{mods.length}</span>
            </button>
            {isOpen && (
              <div style={{ margin: "10px 0 0 10px" }}>
                <p style={{ fontSize: 13.5, lineHeight: 1.6, margin: "0 0 10px" }}>{p.intro}</p>
                {mods.map(m => {
                  const isCurrent = current && current.n === m.n;
                  const d = doneOf(m);
                  return (
                    <button key={m.n} onClick={() => setView({ page: "ds-mod", n: m.n })}
                      style={{ display: "flex", width: "100%", gap: 12, alignItems: "center", textAlign: "left", background: isCurrent ? "#EFF9F6" : "#F7F9FB", border: `1px solid ${isCurrent ? "#A9DACD" : ui.line}`, borderRadius: 10, padding: "10px 14px", marginBottom: 6, cursor: "pointer", color: ui.ink }}>
                      <span style={{ fontFamily: ui.mono, fontWeight: 800, fontSize: 15, color: p.color, minWidth: 22, textAlign: "center" }}>{m.n}</span>
                      <span style={{ flex: 1, minWidth: 0 }}>
                        <span style={{ display: "block", fontWeight: 700, fontSize: 14 }}>{passed(m.n) ? "✅ " : ""}{m.title}</span>
                        <span style={{ display: "block", fontSize: 12.5, color: ui.sub, lineHeight: 1.45 }}>{m.question}</span>
                      </span>
                      <span style={{ fontFamily: ui.mono, fontSize: 12, color: d === m.items.length ? ui.ok : ui.sub, whiteSpace: "nowrap" }}>🧪 {d}/{m.items.length}</span>
                    </button>
                  );
                })}
              </div>
            )}
          </section>
        );
      })}

      <div style={{ ...card, background: "#FFFDF8", border: "1px solid #F0DFC2", marginTop: 16 }}>
        <div style={{ ...label, color: "#8A5F12", marginBottom: 6 }}>🏢 Tu empresa en esta ruta: {DS.client.name}</div>
        <p style={{ fontSize: 13.5, lineHeight: 1.6, margin: "0 0 10px" }}>{DS.client.desc}</p>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(190px, 1fr))", gap: 8 }}>
          {DS.client.cast.map(([nombre, rol]) => (
            <div key={nombre} style={{ fontSize: 12.5, background: ui.card, border: `1px solid ${ui.line}`, borderRadius: 9, padding: "8px 10px" }}><b>{nombre}</b><div style={{ color: ui.sub }}>{rol}</div></div>
          ))}
        </div>
      </div>

      {fold("reglas", "Cómo funciona la ruta y sus límites", DS.assumptions.map(([k, v]) => (
        <div key={k} style={{ fontSize: 13.5, lineHeight: 1.6, padding: "6px 0", borderBottom: `1px solid ${ui.line}` }}><b>{k}:</b> {v}</div>
      )))}
      {fold("fuentes", "Para profundizar y fuentes", (
        <>
          {DS.resources.map(([k, t, url]) => (
            <div key={k} style={{ fontSize: 13.5, lineHeight: 1.6, padding: "4px 0" }}><b>{k}:</b> {url ? <a href={url} target="_blank" rel="noreferrer" style={{ color: ui.ok }}>{t}</a> : t}</div>
          ))}
          <div style={{ ...label, margin: "14px 0 4px" }}>Documentos y artículos citados</div>
          {Object.entries(DS.sources).map(([k, [t, url]]) => (
            <div key={k} style={{ fontSize: 13, lineHeight: 1.6, padding: "3px 0" }}><a href={url} target="_blank" rel="noreferrer" style={{ color: ui.ok }}>{t}</a></div>
          ))}
        </>
      ))}
    </>
  );
}

// ---------- Componente raíz de la ruta ----------
export default function DsRoute({ view, setView, progress, kit }) {
  const { award, todayStr } = kit;
  const prog = { ...progress, ds: { ...emptyDs(), ...(progress.ds || {}) } };
  const onSolved = (key, xp) => award(p => { p.done[key] = todayStr(); }, xp);
  const onPass = (n, text) => {
    const first = !prog.ds.xpGiven["e" + n];
    award(p => {
      p.ds.exits = { ...p.ds.exits, [n]: { date: localIso(), text } };
      p.ds.xpGiven = { ...p.ds.xpGiven, ["e" + n]: true };
    }, first ? 50 : 0, "🎯 Prueba de salida superada");
  };
  const onRedo = n => award(p => { const e = { ...p.ds.exits }; delete e[n]; p.ds.exits = e; }, 0, null);

  const mod = view.page === "ds-mod" && DS.modules.find(m => m.n === view.n);
  if (mod) return <ModulePage key={mod.n} mod={mod} progress={prog} kit={kit} setView={setView} onSolved={onSolved} onPass={onPass} onRedo={onRedo} />;
  return <Overview progress={prog} kit={kit} setView={setView} />;
}

function localIso() {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}
