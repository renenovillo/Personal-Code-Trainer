// Cliente de Supabase para guardar el progreso en la nube.
// - El SDK se carga bajo demanda: quien nunca inicia sesión no lo descarga.
// - La URL y la clave publicable (sb_publishable_…, antes "anon") son públicas por diseño: la seguridad la da Row Level
//   Security en la base (cada usuario solo puede leer/escribir su fila). Ver supabase/schema.sql.
import config from "./config.json";

export const cloudEnabled = Boolean(config.url && config.anonKey);
const STORAGE_KEY = "pct-auth";

// ── Vuelta desde el enlace de confirmación del correo ──
// Supabase redirige a la app con los tokens en el hash (#access_token=…&refresh_token=…&type=signup)
// o con un error (#error_description=…). Se captura AL CARGAR EL MÓDULO, antes de que React
// toque la URL (la app usa el hash para su propia navegación y lo limpia al montar).
const params = new URLSearchParams(typeof window !== "undefined" ? window.location.hash.replace(/^#/, "") : "");
const authRedirect = cloudEnabled && (params.has("access_token") || params.has("error_description"))
  ? { access_token: params.get("access_token"), refresh_token: params.get("refresh_token"), type: params.get("type"), error: params.get("error_description") }
  : null;
export const hasAuthRedirect = () => authRedirect !== null;

// A dónde debe volver el enlace del correo: esta misma app (github.io o dominio propio).
export const appUrl = () => window.location.origin + window.location.pathname;

let clientPromise = null;
export function getClient() {
  if (!cloudEnabled) return Promise.reject(new Error("La nube no está configurada"));
  clientPromise ||= import("@supabase/supabase-js").then(({ createClient }) =>
    createClient(config.url, config.anonKey, {
      // detectSessionInUrl: false → los tokens del enlace los procesa consumeAuthRedirect(), de forma explícita.
      auth: { persistSession: true, autoRefreshToken: true, storageKey: STORAGE_KEY, detectSessionInUrl: false },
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
  [/email not confirmed/i, "Aún no confirmas tu correo. Abre el enlace que te enviamos (revisa también spam) o reenvíalo."],
  [/email address not authorized/i, "Por ahora el registro está limitado a correos autorizados del proyecto."],
  [/error sending confirmation email|error sending .*email/i, "No se pudo enviar el correo de confirmación. Intenta de nuevo en un rato."],
  [/email link is invalid or has expired|otp_expired|token has expired/i, "El enlace de confirmación venció o ya se usó. Inicia sesión; si te pide confirmar, reenvía el correo."],
  [/email rate limit|over_email_send_rate_limit/i, "Se alcanzó el límite de correos por hora. Espera un rato antes de reenviar."],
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
  const { data, error } = await sb.auth.signUp({ email, password, options: { emailRedirectTo: appUrl() } });
  if (error) throw error;
  // Con confirmación activa, un correo ya registrado no da error (para no revelar qué correos
  // existen): llega un usuario sin identidades. Lo tratamos como "ya tiene cuenta".
  if (data.user && Array.isArray(data.user.identities) && data.user.identities.length === 0) {
    throw new Error("User already registered");
  }
  // "Confirm email" activo (decisión del proyecto): no hay sesión hasta abrir el enlace del correo.
  return { user: data.user, needsConfirmation: !data.session };
}

export async function resendConfirmation(email) {
  const sb = await getClient();
  const { error } = await sb.auth.resend({ type: "signup", email, options: { emailRedirectTo: appUrl() } });
  if (error) throw error;
}

// Procesa la vuelta desde el enlace del correo. Devuelve { user } si se confirmó, { error } si
// el enlace falló, o null si la URL no traía nada.
export async function consumeAuthRedirect() {
  if (!authRedirect) return null;
  if (authRedirect.error) return { error: mensajeError(authRedirect.error) };
  const sb = await getClient();
  const { data, error } = await sb.auth.setSession({ access_token: authRedirect.access_token, refresh_token: authRedirect.refresh_token });
  if (error) return { error: mensajeError(error) };
  return { user: data.user, type: authRedirect.type };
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
