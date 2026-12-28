import React, { useState } from "react";

/* Piezas que comparten las rutas (FDE y Ciencia de datos): quiz, ticket del cliente y lección.
   Reciben el "kit" del App con los tokens de UI y los componentes de práctica. */

export const itemKey = it => (it.kind === "quiz" ? "quiz:" : it.kind === "case" ? "case:" : "ex:") + it.id;

// Orden de las opciones de un quiz: barajado, pero siempre el mismo para el mismo id.
// (En el contenido, la opción correcta suele escribirse primera.)
export function quizOrder(id, n) {
  let h = 2166136261;
  for (const c of id) h = Math.imul(h ^ c.charCodeAt(0), 16777619) >>> 0;
  const order = [...Array(n).keys()];
  for (let i = n - 1; i > 0; i--) {
    h = Math.imul(h ^ (h >>> 15), 2246822507) >>> 0;
    h = (h ^ (h >>> 13)) >>> 0;
    const j = h % (i + 1);
    [order[i], order[j]] = [order[j], order[i]];
  }
  return order;
}

// ---------- Quiz de lectura de código ----------
export function QuizCard({ quiz, progress, onSolved, kit }) {
  const { ui, btn } = kit;
  const key = itemKey(quiz);
  const order = quizOrder(quiz.id, quiz.options.length);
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
    <div data-ex={quiz.id} style={{ background: ui.card, border: `1px solid ${state === "ok" ? "#BFE3D9" : ui.line}`, borderRadius: 14, padding: 18, marginBottom: 16 }}>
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
        {order.map((i, pos) => {
          const o = quiz.options[i];
          const isPick = pick === i;
          const isAnswer = showExplain && i === quiz.answer;
          const isWrongPick = state === "wrong" && isPick;
          return (
            <button key={i} data-opt={i} role="radio" aria-checked={isPick} disabled={state === "ok"}
              onClick={() => { setPick(i); if (state === "wrong") setState("idle"); }}
              style={{ textAlign: "left", display: "flex", gap: 10, alignItems: "flex-start", padding: "9px 12px", borderRadius: 9, cursor: state === "ok" ? "default" : "pointer", fontSize: 13.5, fontFamily: ui.sans, color: ui.ink,
                border: `1px solid ${isAnswer ? ui.ok : isWrongPick ? ui.err : isPick ? ui.accent : ui.line}`,
                background: isAnswer ? "#F0FAF7" : isWrongPick ? "#FDF3F2" : isPick ? "#FFF6EE" : "#F7F9FB" }}>
              <span style={{ fontFamily: ui.mono, fontWeight: 800, color: isAnswer ? ui.ok : ui.sub }}>{String.fromCharCode(65 + pos)}</span>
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
      {state === "wrong" && <div style={{ marginTop: 10, fontSize: 13, color: ui.err }}>✘ No es esa. {quiz.code ? "Vuelve a leer el código línea por línea y prueba otra opción." : "Vuelve a leer la pregunta y prueba otra opción."}</div>}
      {showExplain && (
        <div style={{ marginTop: 10, fontSize: 13.5, lineHeight: 1.55, background: state === "ok" ? "#F0FAF7" : "#FFF9F0", border: `1px solid ${state === "ok" ? "#BFE3D9" : "#F0DFC2"}`, borderRadius: 8, padding: "10px 12px" }}>
          <b>{state === "ok" ? "✔ Correcto. " : `Respuesta: ${String.fromCharCode(65 + order.indexOf(quiz.answer))}. `}</b>{quiz.explain}
          {state === "revealed" && <div style={{ color: ui.sub, fontSize: 12.5, marginTop: 4 }}>Elige la opción correcta y valida para sumar el XP.</div>}
        </div>
      )}
    </div>
  );
}

// ---------- Texto con `código`, **negritas** y *cursivas*, en párrafos ----------
export function Rich({ text, ui }) {
  const inline = (t, k) => t.split(/(`[^`]+`|\*\*[^*]+\*\*|\*[^\s*](?:[^*]*[^\s*])?\*)/g).map((part, i) => {
    if (part.startsWith("`") && part.endsWith("`") && part.length > 1)
      return <code key={k + "-" + i} style={{ fontFamily: ui.mono, fontSize: "0.92em", background: "#EEF2F6", padding: "1px 5px", borderRadius: 4 }}>{part.slice(1, -1)}</code>;
    if (part.startsWith("**") && part.endsWith("**")) return <b key={k + "-" + i}>{part.slice(2, -2)}</b>;
    if (/^\*[^*]+\*$/.test(part)) return <em key={k + "-" + i}>{part.slice(1, -1)}</em>;
    return part;
  });
  return text.split(/\n\s*\n/).map((p, i) => <p key={i} style={{ margin: i ? "10px 0 0" : 0, fontSize: 14, lineHeight: 1.65 }}>{inline(p.replace(/\n\s*/g, " "), i)}</p>);
}

// ---------- Ticket del cliente ----------
export function TicketCard({ ticket, title, kit }) {
  const { ui } = kit;
  const iniciales = ticket.de.split(" ").map(w => w[0]).join("").slice(0, 2);
  return (
    <div style={{ background: "#FFFDF8", border: "1px solid #F0DFC2", borderRadius: 14, padding: "16px 18px", marginBottom: 10 }}>
      <div style={{ display: "flex", gap: 12, alignItems: "center", marginBottom: 10 }}>
        <div aria-hidden="true" style={{ width: 38, height: 38, borderRadius: "50%", background: ui.ink, color: "#fff", display: "flex", alignItems: "center", justifyContent: "center", fontWeight: 800, fontSize: 13, flexShrink: 0 }}>{iniciales}</div>
        <div style={{ minWidth: 0 }}>
          <div style={{ fontWeight: 800, fontSize: 14 }}>{ticket.de} <span style={{ fontWeight: 400, color: ui.sub }}>· {ticket.rol}</span></div>
          <div style={{ fontSize: 12, color: ui.sub }}>vía {ticket.canal} · 🎫 {title}</div>
        </div>
      </div>
      <p style={{ margin: 0, fontSize: 14, lineHeight: 1.6, fontStyle: "italic" }}>“{ticket.mensaje}”</p>
      <div style={{ marginTop: 12, fontWeight: 800, fontSize: 11.5, letterSpacing: 1, textTransform: "uppercase", color: "#9A6B15" }}>Criterios de aceptación</div>
      <ul style={{ margin: "6px 0 0", paddingLeft: 0, listStyle: "none", fontSize: 13.5, lineHeight: 1.6 }}>
        {ticket.criterios.map(c => <li key={c} style={{ display: "flex", gap: 8 }}><span aria-hidden="true">☐</span><span>{c}</span></li>)}
      </ul>
    </div>
  );
}

// ---------- Una lección ----------
export function LessonBlock({ lesson, index, open, onToggle, progress, kit, onSolved, sources }) {
  const { ui, btn, Chevron, ExerciseCard, langs } = kit;
  const keys = lesson.items.map(itemKey);
  const done = keys.filter(k => progress.done[k]).length;
  const label = { fontWeight: 800, fontSize: 11.5, letterSpacing: 1, textTransform: "uppercase", color: ui.sub, marginBottom: 8 };
  return (
    <section style={{ marginBottom: 14 }}>
      <button onClick={onToggle} aria-expanded={open}
        style={{ width: "100%", display: "flex", alignItems: "center", gap: 12, background: ui.card, border: `1px solid ${open ? "#F0C9A8" : ui.line}`, borderRadius: 12, padding: "12px 16px", cursor: "pointer", textAlign: "left", color: ui.ink }}>
        <Chevron open={open} />
        <span style={{ flex: 1, minWidth: 0 }}>
          <span style={{ display: "block", fontSize: 11, fontWeight: 800, letterSpacing: 1, textTransform: "uppercase", color: ui.accent }}>Lección {index + 1}{lesson.minutes ? ` · ~${lesson.minutes} min` : ""}</span>
          <span style={{ fontSize: 15.5, fontWeight: 800 }}>{done === keys.length && keys.length ? "✅ " : ""}{lesson.title}</span>
        </span>
        <span style={{ fontFamily: ui.mono, fontSize: 12, color: done === keys.length ? ui.ok : ui.sub, whiteSpace: "nowrap" }}>🧪 {done}/{keys.length}</span>
      </button>
      {open && (
        <div style={{ margin: "12px 0 0 6px" }}>
          {lesson.concepts.length > 0 && (
            <div style={{ display: "grid", gap: 10, marginBottom: 14 }}>
              {lesson.concepts.map((c, i) => (
                <div key={i} style={{ background: ui.card, border: `1px solid ${ui.line}`, borderLeft: `4px solid ${ui.accent}`, borderRadius: 12, padding: "14px 18px" }}>
                  <div style={{ fontWeight: 800, fontSize: 15, marginBottom: 6 }}>{c.title}</div>
                  <Rich text={c.body} ui={ui} />
                </div>
              ))}
            </div>
          )}
          {lesson.bridge && (
            <div style={{ background: ui.card, border: `1px solid ${ui.line}`, borderRadius: 12, padding: "12px 16px", marginBottom: 14 }}>
              <div style={label}>🌉 {lesson.bridge.title || "Puente desde Python"}</div>
              <div style={{ overflowX: "auto" }}>
                <table style={{ borderCollapse: "collapse", width: "100%", fontSize: 12.5 }}>
                  <thead><tr>{[lesson.bridge.base || "Python", lesson.bridge.other, ""].map((h, i) => <th key={i} style={{ textAlign: "left", padding: "6px 10px", borderBottom: `1px solid ${ui.line}`, color: ui.sub, fontSize: 12 }}>{h}</th>)}</tr></thead>
                  <tbody>{lesson.bridge.rows.map((r, i) => (
                    <tr key={i}>
                      <td style={{ padding: "6px 10px", borderBottom: `1px solid ${ui.line}`, fontFamily: ui.mono, verticalAlign: "top" }}>{r[0]}</td>
                      <td style={{ padding: "6px 10px", borderBottom: `1px solid ${ui.line}`, fontFamily: ui.mono, verticalAlign: "top" }}>{r[1]}</td>
                      <td style={{ padding: "6px 10px", borderBottom: `1px solid ${ui.line}`, color: ui.sub, verticalAlign: "top" }}>{r[2]}</td>
                    </tr>))}
                  </tbody>
                </table>
              </div>
            </div>
          )}
          {lesson.example && (
            <div style={{ marginBottom: 14 }}>
              <div style={label}>🔍 Ejemplo resuelto · {lesson.example.lang}</div>
              <pre style={{ margin: 0, background: "#0F1B2D", color: "#E8EEF6", borderRadius: "10px 10px 0 0", padding: 14, fontFamily: ui.mono, fontSize: 12.5, lineHeight: 1.55, overflowX: "auto" }}>{lesson.example.code}</pre>
              <div style={{ background: ui.card, border: `1px solid ${ui.line}`, borderTop: "none", borderRadius: "0 0 10px 10px", padding: "8px 14px" }}>
                {lesson.example.notes.map(([where, what], i) => (
                  <div key={i} style={{ display: "flex", gap: 10, padding: "4px 0", fontSize: 13, borderTop: i ? `1px dashed ${ui.line}` : "none" }}>
                    <code style={{ fontFamily: ui.mono, color: ui.accent, minWidth: 92, flexShrink: 0 }}>{where}</code><span>{what}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
          {lesson.real && (
            <div style={{ background: "#F6F3FB", border: "1px solid #DDD3EE", borderRadius: 12, padding: "14px 18px", marginBottom: 14 }}>
              <div style={{ ...label, color: "#5F3D94", marginBottom: 4 }}>📰 Caso real</div>
              <div style={{ fontWeight: 800, fontSize: 15, marginBottom: 6 }}>{lesson.real.title}</div>
              <Rich text={lesson.real.body} ui={ui} />
              <div style={{ marginTop: 8, fontSize: 12, color: ui.sub, lineHeight: 1.6 }}>
                Fuente: {lesson.real.sources.map((k, i) => (
                  <span key={k}>{i ? " · " : ""}<a href={sources[k][1]} target="_blank" rel="noreferrer" style={{ color: "#5F3D94" }}>{sources[k][0]}</a></span>
                ))}
              </div>
            </div>
          )}
          <div style={label}>Ahora tú · práctica</div>
          {lesson.items.map(it => it.kind === "quiz"
            ? <QuizCard key={it.id} quiz={it} progress={progress} onSolved={onSolved} kit={kit} />
            : <ExerciseCard key={it.id} exercise={it} lang={langs[it.runner]} kind={it.kind === "case" ? "case" : "ex"} progress={progress} onSolved={(k, xp) => onSolved(k, xp, it)} />)}
        </div>
      )}
    </section>
  );
}

