// Fusión de progreso entre este dispositivo y la nube. Funciones puras (sin React ni red).
//
// Dos situaciones distintas:
// 1) Primera vez que este dispositivo se vincula a la cuenta: NO se puede elegir "el más
//    nuevo", porque el progreso anónimo local pisaría lo que hiciste en otro dispositivo.
//    Se hace una UNIÓN: ningún ejercicio, insignia ni entregable se pierde.
// 2) Dispositivo ya vinculado: gana la copia guardada más recientemente (_savedAt). Así un
//    "desmarcar entregable" en otro dispositivo no resucita por una unión.

const maxStr = (a, b) => ((a || "") >= (b || "") ? a : b);
const minStr = (a, b) => (!a ? b : !b ? a : a <= b ? a : b);

export function unionProgress(a, b) {
  if (!a) return b;
  if (!b) return a;
  const done = { ...b.done };
  for (const [k, day] of Object.entries(a.done || {})) done[k] = minStr(done[k], day);

  const xpLog = { ...b.xpLog };
  for (const [day, xp] of Object.entries(a.xpLog || {})) xpLog[day] = Math.max(xpLog[day] || 0, xp);
  const logTotal = Object.values(xpLog).reduce((s, x) => s + x, 0);

  const later = (a.lastDay || "") >= (b.lastDay || "") ? a : b;
  const fa = a.fde || {}, fb = b.fde || {};
  const deliverables = { ...(fb.deliverables || {}) };
  for (const [n, d] of Object.entries(fa.deliverables || {})) {
    if (!deliverables[n] || (d.date || "") > (deliverables[n].date || "")) deliverables[n] = d;
  }

  const da = a.ds || {}, db = b.ds || {};
  const exits = { ...(db.exits || {}) };
  for (const [n, e] of Object.entries(da.exits || {})) {
    if (!exits[n] || (e.date || "") > (exits[n].date || "")) exits[n] = e;
  }

  return {
    ...b,
    ...a,
    xp: Math.max(a.xp || 0, b.xp || 0, logTotal),
    streak: later.streak || 0,
    lastDay: maxStr(a.lastDay, b.lastDay) || null,
    done,
    xpLog,
    badges: [...new Set([...(b.badges || []), ...(a.badges || [])])],
    fde: {
      ...fb,
      ...fa,
      shift: Math.max(fa.shift || 0, fb.shift || 0),
      deliverables,
      reviews: { ...(fb.reviews || {}), ...(fa.reviews || {}) },
      xpGiven: { ...(fb.xpGiven || {}), ...(fa.xpGiven || {}) },
      langs: { ...(fb.langs || {}), ...(fa.langs || {}) },
    },
    ds: { ...db, ...da, exits, xpGiven: { ...(db.xpGiven || {}), ...(da.xpGiven || {}) } },
    _savedAt: maxStr(a._savedAt, b._savedAt),
  };
}

// local: progreso de este dispositivo · cloud: data de la nube (o null) · userId: cuenta activa
// Devuelve { merged, pushNeeded }.
export function reconcile(local, cloud, userId) {
  const linked = local && local._sync && local._sync.user === userId;
  let merged;
  if (!cloud) merged = local;
  else if (!linked) merged = unionProgress(local, cloud);
  else merged = (local._savedAt || "") > (cloud._savedAt || "") ? local : cloud;
  merged = { ...merged, _sync: { user: userId } };
  const pushNeeded = !cloud || JSON.stringify(strip(merged)) !== JSON.stringify(strip(cloud));
  return { merged, pushNeeded };
}

const strip = p => { const { _sync, ...rest } = p || {}; return rest; };
