import React, { useState } from "react";
import FDE from "./content.json";
import { emptyFde } from "./shared.js";

/* ============================================================
   RUTA FDE · Forward Deployed Engineer de IA (24 semanas)
   Se carga bajo demanda desde App.jsx. Recibe del App un "kit" con
   los tokens de UI y los componentes compartidos (ExerciseCard, etc.)
   para reutilizar exactamente la misma experiencia de práctica.
   ============================================================ */

const DAY = 86400000;
const parseDay = s => { const [y, m, d] = s.split("-").map(Number); return new Date(y, m - 1, d); };
const addDays = (date, n) => new Date(date.getFullYear(), date.getMonth(), date.getDate() + n);
const fmtDay = (date, withYear = false) => date.toLocaleDateString("es-EC", { day: "numeric", month: "short", ...(withYear ? { year: "numeric" } : {}) }).replace(".", "");
const localToday = () => { const n = new Date(); return new Date(n.getFullYear(), n.getMonth(), n.getDate()); };

function useCalendar(progress) {
  const shift = (progress.fde && progress.fde.shift) || 0;
  const start = addDays(parseDay(FDE.start), shift * 7);
  const weekStart = n => addDays(start, (n - 1) * 7);
  const weekEnd = n => addDays(start, n * 7 - 1);
  const today = localToday();
  const raw = Math.floor((today - start) / DAY / 7) + 1;
  const current = raw < 1 ? 0 : Math.min(raw, 24); // 0 = aún no empieza
  const daysToStart = Math.ceil((start - today) / DAY);
  return { shift, start, weekStart, weekEnd, today, current, daysToStart, finished: raw > 24 };
}

const itemKey = it => (it.kind === "quiz" ? "quiz:" : it.kind === "case" ? "case:" : "ex:") + it.id;
const phaseById = id => FDE.phases.find(p => p.id === id);

// ---------- Quiz de lectura de código ----------
function QuizCard({ quiz, progress, onSolved, kit }) {
  const { ui, btn } = kit;
  const key = itemKey(quiz);
  const done = !!progress.done[key];
  const [pick, setPick] = useState(done ? quiz.answer : null);
  const [state, setState] = useState(done ? "ok" : "idle"); // idle | ok | wrong | revealed
  const validate = () => {
    if (pick === null) return;
    if (pick === quiz.answer) { setState("ok"); if (!done) onSolved(key, quiz.xp, quiz); }
    else setState("wrong");
  };
  const showExplain = state === "ok" || state === "revealed";
  return (
    <div style={{ background: ui.card, border: `1px solid ${state === "ok" ? "#BFE3D9" : ui.line}`, borderRadius: 14, padding: 18, marginBottom: 16 }}>
      <div style={{ display: "flex", justifyContent: "space-between", gap: 10, alignItems: "baseline" }}>
        <div style={{ fontWeight: 700, fontSize: 14.5 }}>🧠 {quiz.prompt}</div>
        <div style={{ fontFamily: ui.mono, fontSize: 12, color: state === "ok" ? ui.ok : ui.sub, whiteSpace: "nowrap" }}>{state === "ok" ? "✔ resuelto" : `+${quiz.xp} XP`}</div>
      </div>
      {quiz.code && (
        <div style={{ marginTop: 10 }}>
          <div style={{ fontFamily: ui.mono, fontSize: 10.5, letterSpacing: 1, textTransform: "uppercase", color: ui.sub, marginBottom: 4 }}>{quiz.lang}</div>
          <pre style={{ margin: 0, background: "#0F1B2D", color: "#E8EEF6", borderRadius: 10, padding: 14, fontFamily: ui.mono, fontSize: 12.5, lineHeight: 1.55, overflowX: "auto" }}>{quiz.code}</pre>
        </div>
      )}
      <div role="radiogroup" style={{ display: "grid", gap: 6, marginTop: 12 }}>
        {quiz.options.map((o, i) => {
          const isPick = pick === i;
          const isAnswer = showExplain && i === quiz.answer;
          const isWrongPick = state === "wrong" && isPick;
          return (
            <button key={i} role="radio" aria-checked={isPick} disabled={state === "ok"}
              onClick={() => { setPick(i); if (state === "wrong") setState("idle"); }}
              style={{ textAlign: "left", display: "flex", gap: 10, alignItems: "flex-start", padding: "9px 12px", borderRadius: 9, cursor: state === "ok" ? "default" : "pointer", fontSize: 13.5, fontFamily: ui.sans, color: ui.ink,
                border: `1px solid ${isAnswer ? ui.ok : isWrongPick ? ui.err : isPick ? ui.accent : ui.line}`,
                background: isAnswer ? "#F0FAF7" : isWrongPick ? "#FDF3F2" : isPick ? "#FFF6EE" : "#F7F9FB" }}>
              <span style={{ fontFamily: ui.mono, fontWeight: 800, color: isAnswer ? ui.ok : ui.sub }}>{String.fromCharCode(65 + i)}</span>
              <span>{o}</span>
            </button>
          );
        })}
      </div>
      {state !== "ok" && (
        <div style={{ display: "flex", gap: 8, marginTop: 10, flexWrap: "wrap" }}>
          <button onClick={validate} disabled={pick === null} style={{ ...btn("primary"), opacity: pick === null ? 0.5 : 1 }}>✓ Validar respuesta</button>
          {state !== "revealed" && <button onClick={() => setState("revealed")} style={btn("ghost")}>🔓 Ver la respuesta</button>}
        </div>
      )}
      {state === "wrong" && <div style={{ marginTop: 10, fontSize: 13, color: ui.err }}>✘ No es esa. Vuelve a leer el código línea por línea y prueba otra opción.</div>}
      {showExplain && (
        <div style={{ marginTop: 10, fontSize: 13.5, lineHeight: 1.55, background: state === "ok" ? "#F0FAF7" : "#FFF9F0", border: `1px solid ${state === "ok" ? "#BFE3D9" : "#F0DFC2"}`, borderRadius: 8, padding: "10px 12px" }}>
          <b>{state === "ok" ? "✔ Correcto. " : `Respuesta: ${String.fromCharCode(65 + quiz.answer)}. `}</b>{quiz.explain}
          {state === "revealed" && <div style={{ color: ui.sub, fontSize: 12.5, marginTop: 4 }}>Elige la opción correcta y valida para sumar el XP.</div>}
        </div>
      )}
    </div>
  );
}

// ---------- Entregable de la semana ----------
function DeliverableCard({ week, progress, kit, onDeliver, onUndeliver }) {
  const { ui, btn } = kit;
  const saved = progress.fde.deliverables[week.n];
  const [url, setUrl] = useState(saved ? saved.url : "");
  const [err, setErr] = useState("");
  const submit = () => {
    const u = url.trim();
    if (!/^https?:\/\/\S+\.\S+/.test(u)) { setErr("Pega el enlace al repositorio o a la carpeta en GitHub: el entregable cuenta cuando corre y vive en GitHub."); return; }
    setErr(""); onDeliver(week.n, u);
  };
  return (
    <div style={{ background: saved ? "#F0FAF7" : ui.card, border: `1px solid ${saved ? "#BFE3D9" : ui.line}`, borderLeft: `4px solid ${saved ? ui.ok : ui.accent}`, borderRadius: 12, padding: "14px 18px", marginBottom: 18 }}>
      <div style={{ fontWeight: 800, fontSize: 12, letterSpacing: 1, textTransform: "uppercase", color: ui.sub, marginBottom: 6 }}>📦 Entregable de la semana · +100 XP</div>
      <div style={{ fontSize: 15, fontWeight: 700, marginBottom: 10 }}>{week.deliverable}</div>
      {saved ? (
        <div style={{ display: "flex", gap: 10, alignItems: "center", flexWrap: "wrap", fontSize: 13 }}>
          <span style={{ color: ui.ok, fontWeight: 700 }}>✔ Entregado el {fmtDay(parseDay(saved.date), true)}</span>
          <a href={saved.url} target="_blank" rel="noreferrer" style={{ color: ui.accent, fontFamily: ui.mono, fontSize: 12.5, wordBreak: "break-all" }}>{saved.url}</a>
          <button onClick={() => onUndeliver(week.n)} style={{ ...btn("ghost"), fontSize: 12 }}>Desmarcar</button>
        </div>
      ) : (
        <>
          <div style={{ display: "flex", gap: 8, flexWrap: "wrap" }}>
            <input value={url} onChange={e => setUrl(e.target.value)} placeholder="https://github.com/tu-usuario/tu-repo" aria-label="Enlace al entregable en GitHub"
              style={{ flex: "1 1 260px", padding: "8px 12px", borderRadius: 9, border: `1px solid ${ui.line}`, fontFamily: ui.mono, fontSize: 13 }} />
            <button onClick={submit} style={btn("primary")}>Marcar como entregado</button>
          </div>
          {err && <div style={{ color: ui.err, fontSize: 12.5, marginTop: 6 }}>{err}</div>}
          <div style={{ color: ui.sub, fontSize: 12.5, marginTop: 8 }}>Antes de marcarlo: ¿corre?, ¿está en GitHub?, ¿puedes explicarlo línea por línea sin mirar el código?</div>
        </>
      )}
    </div>
  );
}

// ---------- Página de una semana ----------
function WeekPage({ n, progress, kit, setView, onSolved, onDeliver, onUndeliver }) {
  const { ui, btn, ExerciseCard, langs, setCheatLang } = kit;
  const week = FDE.weeks.find(w => w.n === n);
  const phase = phaseById(week.phase);
  const cal = useCalendar(progress);
  const usedLangs = [...new Set(week.items.filter(i => i.runner !== "none").map(i => i.runner))].map(r => langs[r]);
  return (
    <>
      <div style={{ display: "flex", justifyContent: "space-between", marginBottom: 14, flexWrap: "wrap", gap: 8 }}>
        <button onClick={() => setView({ page: "fde" })} style={btn("ghost")}>← Volver a la Ruta FDE</button>
        <div style={{ display: "flex", gap: 6, flexWrap: "wrap" }}>
          {usedLangs.map(l => <button key={l.id} onClick={() => setCheatLang(l)} style={{ ...btn("ghost"), border: `1px solid ${ui.line}` }}>📄 Cheat sheet {l.name}</button>)}
        </div>
      </div>
      <div style={{ fontSize: 11, fontWeight: 800, letterSpacing: 1.2, textTransform: "uppercase", color: phase.color }}>
        Ruta FDE · {phase.short} · Semana {n} · {fmtDay(cal.weekStart(n))} – {fmtDay(cal.weekEnd(n))}
      </div>
      <h1 style={{ fontSize: 22, margin: "4px 0 10px" }}>{week.theme}</h1>
      <div style={{ display: "flex", gap: 6, flexWrap: "wrap", marginBottom: 14 }}>
        {week.learn.map(t => <span key={t} style={{ fontSize: 12.5, background: "#EDF1F5", borderRadius: 999, padding: "4px 10px", color: ui.ink }}>{t}</span>)}
      </div>

      <DeliverableCard key={n} week={week} progress={progress} kit={kit} onDeliver={onDeliver} onUndeliver={onUndeliver} />

      <div style={{ background: ui.card, border: `1px solid ${ui.line}`, borderLeft: `4px solid ${phase.color}`, borderRadius: 12, padding: "14px 18px", marginBottom: 18 }}>
        <div style={{ fontWeight: 800, fontSize: 12, letterSpacing: 1, textTransform: "uppercase", color: ui.sub, marginBottom: 6 }}>Teoría en 60 segundos</div>
        <ul style={{ margin: 0, paddingLeft: 18, fontSize: 14, lineHeight: 1.7 }}>
          {week.theory.map((t, i) => <li key={i}>{t}</li>)}
        </ul>
      </div>

      <div style={{ fontWeight: 800, fontSize: 12, letterSpacing: 1, textTransform: "uppercase", color: ui.sub, marginBottom: 8 }}>Ahora tú · práctica</div>
      {week.items.map(it => it.kind === "quiz"
        ? <QuizCard key={it.id} quiz={it} progress={progress} onSolved={onSolved} kit={kit} />
        : <ExerciseCard key={it.id} exercise={it} lang={langs[it.runner]} kind={it.kind === "case" ? "case" : "ex"} progress={progress} onSolved={(k, xp) => onSolved(k, xp, it)} />)}

      <div style={{ display: "flex", justifyContent: "space-between", gap: 8, marginTop: 8, flexWrap: "wrap" }}>
        {n > 1 ? <button onClick={() => setView({ page: "fde-week", n: n - 1 })} style={btn("ghost")}>← Semana {n - 1}</button> : <span />}
        {n < 24 && <button onClick={() => setView({ page: "fde-week", n: n + 1 })} style={btn("ghost")}>Semana {n + 1} →</button>}
      </div>
    </>
  );
}

// ---------- Vista general ----------
function Overview({ progress, kit, setView, onShift, onReview }) {
  const { ui, btn, Chevron } = kit;
  const cal = useCalendar(progress);
  const [open, setOpen] = useState(() => ({ supuestos: false, [cal.current ? FDE.weeks[cal.current - 1].phase : "f1"]: true }));
  const toggle = k => setOpen(o => ({ ...o, [k]: !o[k] }));
  const delivered = n => !!progress.fde.deliverables[n];
  const deliveredCount = FDE.weeks.filter(w => delivered(w.n)).length;
  const weekKeys = w => w.items.map(itemKey);
  const allKeys = FDE.weeks.flatMap(weekKeys);
  const practiceDone = allKeys.filter(k => progress.done[k]).length;
  const nextReview = FDE.reviews.find(r => !progress.fde.reviews[r.n]);
  const focusWeek = cal.current || 1;
  const focus = FDE.weeks[focusWeek - 1];

  const card = { background: ui.card, border: `1px solid ${ui.line}`, borderRadius: 14, padding: "16px 18px", marginBottom: 16 };
  const label = { fontWeight: 800, fontSize: 11.5, letterSpacing: 1, textTransform: "uppercase", color: ui.sub };

  return (
    <>
      <div style={{ fontSize: 11, fontWeight: 800, letterSpacing: 1.2, textTransform: "uppercase", color: ui.accent }}>Ruta de carrera · nueva</div>
      <h1 style={{ fontSize: 24, margin: "4px 0 4px" }}>{FDE.title}</h1>
      <p style={{ color: ui.sub, marginTop: 0, fontSize: 14 }}>{FDE.subtitle}</p>
      <p style={{ fontSize: 14, lineHeight: 1.6, marginTop: 0 }}>{FDE.summary}</p>

      {/* Estado actual */}
      <div style={{ ...card, background: ui.ink, color: "#fff", border: "none" }}>
        <div style={{ display: "flex", justifyContent: "space-between", gap: 16, flexWrap: "wrap", alignItems: "flex-start" }}>
          <div style={{ flex: "1 1 280px" }}>
            <div style={{ ...label, color: "rgba(255,255,255,.65)" }}>
              {cal.current === 0 ? `Empieza el ${fmtDay(cal.start, true)} · faltan ${cal.daysToStart} día${cal.daysToStart === 1 ? "" : "s"}` : cal.finished ? "Calendario completado" : `Semana ${cal.current} de 24 · ${fmtDay(cal.weekStart(cal.current))} – ${fmtDay(cal.weekEnd(cal.current))}`}
            </div>
            <div style={{ fontSize: 19, fontWeight: 800, margin: "6px 0 4px" }}>{cal.current === 0 ? "Semana 1 · " : ""}{focus.theme}</div>
            <div style={{ fontSize: 13.5, color: "rgba(255,255,255,.8)" }}>📦 {focus.deliverable}</div>
            <button onClick={() => setView({ page: "fde-week", n: focusWeek })} style={{ ...btn("primary"), marginTop: 12 }}>{cal.current === 0 ? "Adelantar la semana 1 →" : `Ir a la semana ${focusWeek} →`}</button>
          </div>
          <div style={{ display: "grid", gridTemplateColumns: "repeat(3, minmax(84px, 1fr))", gap: 8, flex: "1 1 280px" }}>
            {[["📦 Entregables", `${deliveredCount}/24`], ["🧪 Práctica", `${practiceDone}/${allKeys.length}`], ["🗓 Próx. revisión", nextReview ? fmtDay(cal.weekEnd(nextReview.week)) : "✔"]].map(([k, v]) => (
              <div key={k} style={{ background: "rgba(255,255,255,.08)", borderRadius: 10, padding: "10px 12px" }}>
                <div style={{ fontSize: 11.5, color: "rgba(255,255,255,.7)" }}>{k}</div>
                <div style={{ fontSize: 18, fontWeight: 800, fontFamily: ui.mono }}>{v}</div>
              </div>
            ))}
          </div>
        </div>
        <div style={{ display: "flex", gap: 8, alignItems: "center", flexWrap: "wrap", marginTop: 14, fontSize: 12.5, color: "rgba(255,255,255,.75)" }}>
          <span>¿Perdiste una semana? El calendario se corre, no se comprime.</span>
          <button onClick={() => onShift(1)} style={{ ...btn("ghost"), background: "rgba(255,255,255,.12)", color: "#fff", fontSize: 12 }}>Correr 1 semana</button>
          {cal.shift > 0 && <button onClick={() => onShift(-1)} style={{ ...btn("ghost"), background: "transparent", color: "rgba(255,255,255,.8)", fontSize: 12 }}>Deshacer ({cal.shift} corrida{cal.shift > 1 ? "s" : ""})</button>}
        </div>
      </div>

      {/* Vista general: 5 tramos proporcionales */}
      <div style={card}>
        <style>{`@media (max-width: 560px) { .fde-seg-long { display: none } }`}</style>
        <div style={{ ...label, marginBottom: 10 }}>Vista general · 24 semanas en 5 tramos</div>
        <div style={{ display: "flex", gap: 3, height: 34, borderRadius: 8, overflow: "hidden" }}>
          {FDE.phases.map(p => {
            const len = p.to - p.from + 1;
            return (
              <button key={p.id} onClick={() => setOpen(o => ({ ...o, [p.id]: true }))} title={`${p.short}: ${p.title} (sem. ${p.from}–${p.to})`}
                style={{ flex: len, background: p.color, border: "none", color: "#fff", fontSize: 11.5, fontWeight: 800, cursor: "pointer", overflow: "hidden", whiteSpace: "nowrap", padding: "0 6px", position: "relative" }}>
                {len >= 4 && <span className="fde-seg-long">{p.short} · </span>}{len} sem
              </button>
            );
          })}
        </div>
        <div style={{ position: "relative", height: 16, marginTop: 4 }}>
          {cal.current > 0 && <div style={{ position: "absolute", left: `calc(${((cal.current - 0.5) / 24) * 100}% - 6px)`, fontSize: 11, color: ui.accent }}>▲</div>}
        </div>
        <div style={{ display: "flex", gap: 12, flexWrap: "wrap", fontSize: 12.5, color: ui.sub }}>
          {FDE.phases.map(p => <span key={p.id}><span style={{ display: "inline-block", width: 9, height: 9, borderRadius: 2, background: p.color, marginRight: 5 }} />{p.short}: {p.title}</span>)}
        </div>
        <p style={{ fontSize: 12.5, color: ui.sub, marginBottom: 0 }}>TypeScript se lleva un tercio del tiempo porque es la brecha más grande; la nano ruta de C es un desvío corto de dos semanas entre las dos fases principales.</p>
      </div>

      {/* Supuestos */}
      <div style={card}>
        <button onClick={() => toggle("supuestos")} style={{ background: "transparent", border: "none", padding: 0, cursor: "pointer", display: "flex", alignItems: "center", gap: 8, ...label }}>
          <Chevron open={open.supuestos} /> Supuestos y reglas de la ruta
        </button>
        {open.supuestos && (
          <div style={{ marginTop: 10 }}>
            {FDE.assumptions.map(([k, v]) => (
              <div key={k} style={{ fontSize: 13.5, lineHeight: 1.6, padding: "6px 0", borderBottom: `1px solid ${ui.line}` }}><b>{k}:</b> {v}</div>
            ))}
            <div style={{ fontSize: 12.5, color: ui.sub, lineHeight: 1.6, marginTop: 8 }}>{FDE.practiceNote}</div>
          </div>
        )}
      </div>

      {/* Fases y semanas */}
      {FDE.phases.map(p => {
        const weeks = FDE.weeks.filter(w => w.phase === p.id);
        const pDel = weeks.filter(w => delivered(w.n)).length;
        const isOpen = !!open[p.id];
        return (
          <section key={p.id} style={{ marginBottom: 12 }}>
            <button onClick={() => toggle(p.id)}
              style={{ width: "100%", display: "flex", alignItems: "center", gap: 12, background: ui.card, border: `1px solid ${ui.line}`, borderLeft: `5px solid ${p.color}`, borderRadius: 12, padding: "12px 16px", cursor: "pointer", textAlign: "left" }}>
              <Chevron open={isOpen} />
              <span style={{ flex: 1 }}>
                <span style={{ display: "block", fontSize: 11, fontWeight: 800, letterSpacing: 1, textTransform: "uppercase", color: p.color }}>{p.short} · semanas {p.from}–{p.to}</span>
                <span style={{ fontSize: 15.5, fontWeight: 800, color: ui.ink }}>{p.title}</span>
              </span>
              <span style={{ fontFamily: ui.mono, fontSize: 12, color: pDel === weeks.length ? ui.ok : ui.sub, whiteSpace: "nowrap" }}>{pDel === weeks.length ? "✅ " : ""}📦 {pDel}/{weeks.length}</span>
            </button>
            {isOpen && (
              <div style={{ margin: "10px 0 0 10px" }}>
                <p style={{ fontSize: 13.5, lineHeight: 1.6, margin: "0 0 8px" }}>{p.intro}</p>
                <div style={{ fontSize: 13, background: "#FFF9F0", border: "1px solid #F0DFC2", borderRadius: 8, padding: "8px 12px", marginBottom: 10 }}>
                  <b style={{ color: "#9A6B15" }}>{p.id === "c" ? "Entregable del interludio:" : "Criterio de salida:"}</b> {p.exit}
                </div>
                {p.id === "c" && <CInterlude kit={kit} />}
                {weeks.map(w => {
                  const keys = weekKeys(w);
                  const d = keys.filter(k => progress.done[k]).length;
                  const isCurrent = cal.current === w.n;
                  const late = !delivered(w.n) && cal.weekEnd(w.n) < cal.today;
                  return (
                    <button key={w.n} onClick={() => setView({ page: "fde-week", n: w.n })}
                      style={{ display: "flex", width: "100%", gap: 12, alignItems: "center", textAlign: "left", background: isCurrent ? "#FFF6EE" : "#F7F9FB", border: `1px solid ${isCurrent ? "#F0C9A8" : ui.line}`, borderRadius: 10, padding: "10px 14px", marginBottom: 6, cursor: "pointer", color: ui.ink }}>
                      <span style={{ fontFamily: ui.mono, fontWeight: 800, fontSize: 13, color: p.color, minWidth: 46 }}>S{String(w.n).padStart(2, "0")}</span>
                      <span style={{ flex: 1, minWidth: 0 }}>
                        <span style={{ display: "block", fontWeight: 700, fontSize: 14 }}>{delivered(w.n) ? "✅ " : ""}{w.theme}{isCurrent && <span style={{ fontSize: 11, color: ui.accent, fontWeight: 800, marginLeft: 8 }}>ESTA SEMANA</span>}</span>
                        <span style={{ display: "block", fontSize: 12.5, color: late ? ui.err : ui.sub, whiteSpace: "nowrap", overflow: "hidden", textOverflow: "ellipsis" }}>
                          {fmtDay(cal.weekStart(w.n))} – {fmtDay(cal.weekEnd(w.n))} · {late ? "entregable pendiente · " : ""}📦 {w.deliverable}
                        </span>
                      </span>
                      <span style={{ fontFamily: ui.mono, fontSize: 12, color: d === keys.length ? ui.ok : ui.sub, whiteSpace: "nowrap" }}>🧪 {d}/{keys.length}</span>
                    </button>
                  );
                })}
              </div>
            )}
          </section>
        );
      })}

      {/* Revisiones */}
      <div style={{ ...card, marginTop: 16 }}>
        <div style={{ ...label, marginBottom: 6 }}>Revisión cada 4 semanas · 30 minutos · +30 XP</div>
        <ol style={{ margin: "0 0 10px", paddingLeft: 18, fontSize: 13.5, lineHeight: 1.7 }}>
          {FDE.reviewQuestions.map(q => <li key={q}>{q}</li>)}
        </ol>
        {FDE.reviews.map(r => {
          const doneAt = progress.fde.reviews[r.n];
          const due = cal.weekEnd(r.week);
          return (
            <label key={r.n} style={{ display: "flex", gap: 10, alignItems: "center", padding: "7px 0", borderTop: `1px solid ${ui.line}`, fontSize: 13.5, cursor: "pointer" }}>
              <input type="checkbox" checked={!!doneAt} onChange={() => onReview(r.n)} style={{ width: 16, height: 16, accentColor: ui.ok }} />
              <span style={{ flex: 1 }}><b>Revisión {r.n}:</b> domingo {fmtDay(due, true)} <span style={{ color: ui.sub }}>({r.label})</span></span>
              {doneAt && <span style={{ fontFamily: ui.mono, fontSize: 12, color: ui.ok }}>✔ {fmtDay(parseDay(doneAt))}</span>}
            </label>
          );
        })}
      </div>

      <div style={{ ...card, background: "#F7F9FB" }}>
        <div style={{ ...label, marginBottom: 6 }}>Qué queda fuera</div>
        <p style={{ fontSize: 13.5, lineHeight: 1.6, margin: 0 }}>{FDE.outOfScope}</p>
      </div>
    </>
  );
}

function CInterlude({ kit }) {
  const { ui } = kit;
  const ci = FDE.cInterlude;
  const th = { textAlign: "left", padding: "6px 10px", borderBottom: `1px solid ${ui.line}`, fontSize: 12, color: ui.sub };
  const td = { padding: "6px 10px", borderBottom: `1px solid ${ui.line}`, fontSize: 12.5, verticalAlign: "top" };
  return (
    <div style={{ background: ui.card, border: `1px solid ${ui.line}`, borderRadius: 12, padding: "12px 16px", marginBottom: 10 }}>
      <div style={{ fontWeight: 800, fontSize: 12, letterSpacing: 1, textTransform: "uppercase", color: ui.sub, marginBottom: 6 }}>5 sesiones de ~3 horas</div>
      <ol style={{ margin: "0 0 10px", paddingLeft: 18, fontSize: 13.5, lineHeight: 1.6 }}>
        {ci.sessions.map(([t, d]) => <li key={t}><b>{t}.</b> {d}</li>)}
      </ol>
      <div style={{ overflowX: "auto" }}>
        <table style={{ borderCollapse: "collapse", width: "100%" }}>
          <thead><tr><th style={th}>Concepto</th><th style={th}>En C (a mano)</th><th style={th}>En Python y TypeScript (lo da el lenguaje)</th></tr></thead>
          <tbody>{ci.table.map(row => <tr key={row[0]}>{row.map((c, i) => <td key={i} style={{ ...td, fontWeight: i === 0 ? 700 : 400 }}>{c}</td>)}</tr>)}</tbody>
        </table>
      </div>
      <p style={{ fontSize: 12.5, color: ui.sub, margin: "8px 0 0" }}>{ci.takeaway}</p>
    </div>
  );
}

// ---------- Componente raíz de la ruta ----------
export default function FdeRoute({ view, setView, progress, kit }) {
  const { award } = kit;
  const fdeOf = p => ({ ...emptyFde(), ...(p.fde || {}) });

  const onSolved = (key, xp, item) => award(p => {
    p.done[key] = kit.todayStr();
    if (item && item.runner && item.runner !== "none") p.fde.langs = { ...p.fde.langs, [item.runner]: true };
  }, xp);

  const onDeliver = (n, url) => {
    const first = !fdeOf(progress).xpGiven["d" + n];
    award(p => {
      p.fde.deliverables = { ...p.fde.deliverables, [n]: { url, date: localIso() } };
      p.fde.xpGiven = { ...p.fde.xpGiven, ["d" + n]: true };
    }, first ? 100 : 0, first ? "📦 Entregable registrado" : "📦 Entregable actualizado");
  };
  const onUndeliver = n => award(p => {
    const d = { ...p.fde.deliverables }; delete d[n]; p.fde.deliverables = d;
  }, 0, null);
  const onReview = n => {
    const f = fdeOf(progress);
    if (f.reviews[n]) { award(p => { const r = { ...p.fde.reviews }; delete r[n]; p.fde.reviews = r; }, 0, null); return; }
    const first = !f.xpGiven["r" + n];
    award(p => {
      p.fde.reviews = { ...p.fde.reviews, [n]: localIso() };
      p.fde.xpGiven = { ...p.fde.xpGiven, ["r" + n]: true };
    }, first ? 30 : 0, "🗓 Revisión registrada");
  };
  const onShift = delta => award(p => { p.fde.shift = Math.max(0, (p.fde.shift || 0) + delta); }, 0, null);

  const prog = { ...progress, fde: fdeOf(progress) };
  if (view.page === "fde-week" && FDE.weeks.some(w => w.n === view.n)) {
    return <WeekPage n={view.n} progress={prog} kit={kit} setView={setView} onSolved={onSolved} onDeliver={onDeliver} onUndeliver={onUndeliver} />;
  }
  return <Overview progress={prog} kit={kit} setView={setView} onShift={onShift} onReview={onReview} />;
}

function localIso() {
  const d = new Date();
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, "0")}-${String(d.getDate()).padStart(2, "0")}`;
}
