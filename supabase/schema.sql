-- Personal Code Trainer · esquema de Supabase
-- Pégalo completo en Supabase → SQL Editor → Run. Es idempotente: se puede correr de nuevo.

-- ─────────────────────────── Progreso por usuario ───────────────────────────
-- Una fila por usuario con el objeto de progreso completo (XP, racha, ejercicios,
-- insignias y Ruta FDE) en JSONB. Row Level Security: cada usuario solo ve y
-- modifica su propia fila ((select auth.uid()) = user_id).
create table if not exists public.progress (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  data       jsonb       not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);

alter table public.progress enable row level security;

drop policy if exists "progreso: leer el propio" on public.progress;
create policy "progreso: leer el propio" on public.progress
  for select to authenticated using ((select auth.uid()) = user_id);

drop policy if exists "progreso: crear el propio" on public.progress;
create policy "progreso: crear el propio" on public.progress
  for insert to authenticated with check ((select auth.uid()) = user_id);

drop policy if exists "progreso: actualizar el propio" on public.progress;
create policy "progreso: actualizar el propio" on public.progress
  for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

-- ─────────────────────────── Latido anti-pausa ───────────────────────────
-- Supabase pausa los proyectos gratuitos con poca actividad de base de datos en 7 días.
-- .github/workflows/keepalive.yml llama a ping() 3 veces al día: es una ESCRITURA real
-- (no solo una conexión), que es lo que cuenta como actividad.
create table if not exists public.heartbeat (
  id        int primary key default 1 check (id = 1),
  last_ping timestamptz not null default now(),
  pings     bigint      not null default 0
);
insert into public.heartbeat (id) values (1) on conflict (id) do nothing;

-- RLS activo y sin políticas: nadie lee ni escribe la tabla directamente;
-- solo a través de ping(), que corre con los permisos de su dueño.
-- El linter de Supabase avisa que ping() es SECURITY DEFINER y ejecutable por anon: es
-- intencional (el latido no inicia sesión) y es lo más restrictivo posible: sin parámetros,
-- solo incrementa un contador en una fila fija.
alter table public.heartbeat enable row level security;

create or replace function public.ping()
returns timestamptz
language sql
security definer
set search_path = public
as $$
  update public.heartbeat
     set last_ping = now(), pings = pings + 1
   where id = 1
  returning last_ping;
$$;

revoke all on function public.ping() from public;
grant execute on function public.ping() to anon, authenticated;
