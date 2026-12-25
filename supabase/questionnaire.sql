-- ══════════════════════════════════════════════════════════════════
--  ECG Prépa : questionnaire de bienvenue (décembre 2026)
--
--  Cinq questions facultatives posées à chaque membre, une seule fois,
--  dans un coin de l'accueil (questionnaire.js) : année, parcours,
--  langues, ce qu'il vient chercher, comment il a connu le site.
--  Une ligne par compte ; chacun ne lit et n'écrit que la sienne.
--  L'administrateur ne voit que des totaux (stats_questionnaire, onglet
--  « Statistiques » de admin.html) ; les comptes admin n'y comptent pas.
--
--  Appliqué sur Supabase le 25 décembre 2026. Peut être relancé.
-- ══════════════════════════════════════════════════════════════════

create table if not exists public.questionnaire (
  utilisateur uuid primary key references auth.users(id) on delete cascade,
  annee   text check (annee in ('1', '2', 'cube', 'lycee', 'autre')),
  maths   text check (maths in ('appro', 'appli')),
  eco     text check (eco in ('hgg', 'esh')),
  langues text[] not null default '{}'
          check (langues <@ array['anglais', 'espagnol', 'allemand', 'autre'] and cardinality(langues) <= 2),
  envies  text[] not null default '{}'
          check (envies <@ array['cours', 'actu', 'langues', 'flashcards', 'cg', 'concours'] and cardinality(envies) <= 3),
  source  text check (source in ('ami', 'prof', 'tiktok', 'instagram', 'google', 'ia', 'autre')),
  termine boolean not null default false,
  cree    timestamptz not null default now(),
  maj     timestamptz not null default now()
);

alter table public.questionnaire enable row level security;
revoke all on public.questionnaire from anon;
grant select, insert, update on public.questionnaire to authenticated;

drop policy if exists "questionnaire lecture" on public.questionnaire;
create policy "questionnaire lecture" on public.questionnaire
  for select to authenticated using ((select auth.uid()) = utilisateur);
drop policy if exists "questionnaire creation" on public.questionnaire;
create policy "questionnaire creation" on public.questionnaire
  for insert to authenticated with check ((select auth.uid()) = utilisateur);
drop policy if exists "questionnaire modification" on public.questionnaire;
create policy "questionnaire modification" on public.questionnaire
  for update to authenticated using ((select auth.uid()) = utilisateur) with check ((select auth.uid()) = utilisateur);

-- Totaux pour l'administrateur : jamais qui a répondu quoi.
create or replace function public.stats_questionnaire()
returns json
language plpgsql stable security definer set search_path = public
as $$
declare res json;
begin
  if not public.premium_est_admin() then raise exception 'non_autorise'; end if;
  with q as (
    select x.* from public.questionnaire x
      join public.profils p on p.id = x.utilisateur
     where p.role <> 'admin'
  ), r as (
    select 'annee' k, annee v from q where annee is not null
    union all select 'maths', maths from q where maths is not null
    union all select 'eco', eco from q where eco is not null
    union all select 'source', source from q where source is not null
    union all select 'langues', l from q, unnest(langues) l
    union all select 'lva', langues[1] from q where cardinality(langues) > 0
    union all select 'envies', e from q, unnest(envies) e
  ), n as (select k, v, count(*) n from r group by k, v)
  select json_build_object(
    'membres', (select count(*) from public.profils where role <> 'admin'),
    'termines', (select count(*) from q where termine),
    'commences', (select count(*) from q where not termine),
    'reponses', coalesce((select json_object_agg(k, o) from
       (select k, json_object_agg(v, n) o from n group by k) z), '{}'::json)
  ) into res;
  return res;
end $$;
revoke all on function public.stats_questionnaire() from public, anon;
grant execute on function public.stats_questionnaire() to authenticated;
