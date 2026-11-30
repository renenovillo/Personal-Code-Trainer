// Cliente de Supabase para guardar el progreso en la nube.
// - El SDK se carga bajo demanda: quien nunca inicia sesión no lo descarga.
// - La URL y la clave publicable (sb_publishable_…, antes "anon") son públicas por diseño: la seguridad la da Row Level
//   Security en la base (cada usuario solo puede leer/escribir su fila). Ver supabase/schema.sql.
import config from "./config.json";

export const cloudEnabled = Boolean(config.url && config.anonKey);
const STORAGE_KEY = "pct-auth";

let clientPromise = null;
export function getClient() {
  if (!cloudEnabled) return Promise.reject(new Error("La nube no está configurada"));
  clientPromise ||= import("@supabase/supabase-js").then(({ createClient }) =>
    createClient(config.url, config.anonKey, {
      auth: { persistSession: true, autoRefreshToken: true, storageKey: STORAGE_KEY },
    }));
  return clientPromise;
}

// ¿Hay una sesión guardada? (sin descargar el SDK)
export function hasStoredSession() {
  try { return cloudEnabled && localStorage.getItem(STORAGE_KEY) !== null; } catch { return false; }
}

const MENSAJES = [
  [/invalid login credentials/i, "Correo o contraseña incorrectos."],
  [/user already registered/i, "Ese correo ya tiene cuenta: inicia sesión."],
  [/password should be at least/i, "La contraseña debe tener al menos 6 caracteres."],
  [/unable to validate email|invalid email|email address .* is invalid/i, "Ese correo no parece válido."],
  [/email not confirmed/i, "Confirma tu correo desde el enlace que te enviamos y vuelve a intentar."],
  [/rate limit|too many requests/i, "Demasiados intentos. Espera un minuto y vuelve a intentar."],
  [/failed to fetch|networkerror|load failed|fetch/i, "No pude conectar con la nube. Revisa tu conexión; tu progreso sigue guardado en este dispositivo."],
];
export const mensajeError = e => {
  const m = String((e && e.message) || e || "");
  const hit = MENSAJES.find(([re]) => re.test(m));
  return hit ? hit[1] : `Error de la nube: ${m}`;
};

export async function currentUser() {
  const sb = await getClient();
  const { data } = await sb.auth.getSession();
  return data.session ? data.session.user : null;
}

export async function signUp(email, password) {
  const sb = await getClient();
  const { data, error } = await sb.auth.signUp({ email, password });
  if (error) throw error;
  // Con "Confirm email" desactivado (decisión del proyecto) llega la sesión de inmediato.
  return { user: data.user, needsConfirmation: !data.session };
}

export async function signIn(email, password) {
  const sb = await getClient();
  const { data, error } = await sb.auth.signInWithPassword({ email, password });
  if (error) throw error;
  return data.user;
}

export async function signOut() {
  const sb = await getClient();
  await sb.auth.signOut();
}

export async function pull(userId) {
  const sb = await getClient();
  const { data, error } = await sb.from("progress").select("data, updated_at").eq("user_id", userId).maybeSingle();
  if (error) throw error;
  return data ? data.data : null;
}

export async function push(userId, progress) {
  const sb = await getClient();
  const { _sync, ...data } = progress;
  const { error } = await sb.from("progress").upsert({ user_id: userId, data, updated_at: new Date().toISOString() }, { onConflict: "user_id" });
  if (error) throw error;
}

// Pide al navegador no borrar el almacenamiento local por presión de espacio o
// inactividad. Respaldo adicional; la garantía real es la nube.
export async function requestPersistentStorage() {
  try {
    if (navigator.storage && navigator.storage.persist && !(await navigator.storage.persisted())) {
      await navigator.storage.persist();
    }
  } catch { /* navegadores sin soporte: no pasa nada */ }
}
