-- Personal Code Trainer · limpieza diaria de cuentas sin confirmar (opcional)
-- Con "Confirm email" activo, un registro crea la cuenta en auth.users aunque nunca se confirme.
-- Esta tarea borra cada día las cuentas que llevan más de 3 días sin confirmar el correo y no
-- tienen progreso guardado. Pégalo en Supabase → SQL Editor → Run. Es idempotente.

create extension if not exists pg_cron;

-- Esquema privado: no lo expone la API REST de Supabase.
create schema if not exists privado;
revoke all on schema privado from public, anon, authenticated;

create or replace function privado.limpiar_cuentas_sin_confirmar()
returns integer
language sql
security definer
set search_path = ''
as $$
  with borradas as (
    delete from auth.users u
     where u.email_confirmed_at is null
       and u.created_at < now() - interval '3 days'
       and not exists (select 1 from public.progress p where p.user_id = u.id)
    returning 1
  )
  select count(*)::int from borradas;
$$;

revoke all on function privado.limpiar_cuentas_sin_confirmar() from public, anon, authenticated;

-- Todos los días a las 07:17 UTC (02:17 en Ecuador).
select cron.schedule('pct-limpiar-cuentas-sin-confirmar', '17 7 * * *', 'select privado.limpiar_cuentas_sin_confirmar()');
