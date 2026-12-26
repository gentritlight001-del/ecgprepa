-- ══════════════════════════════════════════════════════════════════
--  ECG Prépa : le défi du jour (décembre 2026)
--
--  Cinq questions par jour, les mêmes pour tous ; la question 2 change
--  selon la matière de l'élève (HGG ou ESH), la question 5 selon ses
--  langues (LVA le premier jour, puis LVB, et ainsi de suite). Classement de tout le site,
--  sous pseudo, remis à zéro chaque lundi (heure de Paris).
--
--  • Les questions et leurs réponses ne sont JAMAIS lisibles d'avance :
--    aucune table n'est ouverte au navigateur, tout passe par les
--    fonctions ci-dessous. La réponse n'est donnée qu'une fois jouée.
--    Ne jamais mettre les questions à venir dans le dépôt, qui est public.
--  • Une réponse est définitive. La correction et le chronomètre sont
--    faits ici : le chronomètre part quand la question s'affiche et
--    s'arrête à la réponse (180 s au plus, lecture du corrigé non comptée).
--  • Un compte administrateur peut jouer, il n'est jamais classé.
--
--  À appliquer après premium.sql et questionnaire.sql. Peut être relancé.
-- ══════════════════════════════════════════════════════════════════

create table if not exists public.defi_questions (
  jour        date not null,
  rang        smallint not null check (rang between 1 and 5),
  option      text not null default '',
  matiere     text not null check (length(matiere) between 2 and 30),
  type        text not null check (type in ('choix', 'carte', 'erreur', 'ordre', 'nombre', 'mot', 'trou', 'courbe')),
  contenu     jsonb not null,
  reponse     jsonb not null,
  explication jsonb not null default '{}'::jsonb,
  maj         timestamptz not null default now(),
  primary key (jour, rang, option)
);
-- option vide : la version par défaut (au rang 5, l'anglais). hgg / esh au rang 2, espagnol / allemand au rang 5.
alter table public.defi_questions drop constraint if exists defi_questions_option_check;
alter table public.defi_questions drop constraint if exists defi_questions_check;
alter table public.defi_questions drop constraint if exists defi_questions_variante;
alter table public.defi_questions add constraint defi_questions_variante
  check (option = '' or (rang = 2 and option in ('hgg', 'esh')) or (rang = 5 and option in ('espagnol', 'allemand')));

create table if not exists public.defi_joueurs (
  utilisateur uuid primary key references public.profils(id) on delete cascade,
  pseudo      text,
  option      text not null check (option in ('hgg', 'esh')),
  annee       text not null default 'autre' check (annee in ('1', '2', 'autre')),
  classe      boolean not null default true,
  cree        timestamptz not null default now()
);
alter table public.defi_joueurs add column if not exists langues text[];          -- LVA, puis LVB
alter table public.defi_joueurs add column if not exists langues_depuis date;     -- dernier changement de langues
alter table public.defi_joueurs drop constraint if exists defi_joueurs_langues;
alter table public.defi_joueurs add constraint defi_joueurs_langues
  check (langues <@ array['anglais', 'espagnol', 'allemand'] and cardinality(langues) between 1 and 2);
create unique index if not exists defi_pseudo_unique on public.defi_joueurs (lower(pseudo));

create table if not exists public.defi_reponses (
  utilisateur uuid not null references public.profils(id) on delete cascade,
  jour        date not null,
  rang        smallint not null check (rang between 1 and 5),
  option      text not null default '',
  vue_le      timestamptz not null default now(),
  repondu_le  timestamptz,
  valeur      jsonb,
  juste       boolean,
  duree_ms    integer,
  primary key (utilisateur, jour, rang)
);
create index if not exists defi_reponses_jour on public.defi_reponses (jour) where repondu_le is not null;

alter table public.defi_questions enable row level security;
alter table public.defi_joueurs   enable row level security;
alter table public.defi_reponses  enable row level security;
revoke all on public.defi_questions, public.defi_joueurs, public.defi_reponses from anon, authenticated;

-- ─── Outils internes ───────────────────────────────────────────────
create or replace function public.defi_aujourdhui() returns date
language sql stable set search_path = public
as $$ select (now() at time zone 'Europe/Paris')::date $$;

create or replace function public.defi_lundi(d date) returns date
language sql immutable set search_path = public
as $$ select d - (extract(isodow from d)::int - 1) $$;

-- Minuscules, sans accents ni ponctuation, espaces simples : pour comparer un mot tapé.
create or replace function public.defi_normal(t text) returns text
language sql immutable set search_path = public
as $$
  select btrim(regexp_replace(
    translate(replace(replace(lower(coalesce(t, '')), 'œ', 'oe'), 'ß', 'ss'),
      'àâäáãåçéèêëíìîïñóòôöõúùûüýÿ', 'aaaaaaceeeeiiiinooooouuuuyy'),
    '[^a-z0-9]+', ' ', 'g'))
$$;

-- Version d'une question pour un élève : sa matière au rang 2, sa langue au rang 5.
-- Langues dans l'ordre LVA, LVB : la LVA le premier jour, puis une fois sur deux (un jour non joué ne compte pas).
drop function if exists public.defi_variante(int, date, text, text[]);
create or replace function public.defi_variante(r int, u uuid, d date, p_option text, l text[]) returns text
language sql stable security definer set search_path = public
as $$
  select case when r = 2 then coalesce(p_option, 'hgg')
              when r = 5 and cardinality(l) > 0 then
                replace(l[1 + (select count(*) from public.defi_reponses x
                                where x.utilisateur = u and x.rang = 5 and x.repondu_le is not null and x.jour < d
                                  and x.jour >= coalesce((select j.langues_depuis from public.defi_joueurs j where j.utilisateur = u), '-infinity'))::int
                              % cardinality(l)], 'anglais', '')
              else '' end
$$;

-- Distance en kilomètres entre deux points { lon, lat }.
create or replace function public.defi_km(a jsonb, b jsonb) returns numeric
language sql immutable set search_path = public
as $$
  select round((12742 * asin(least(1, sqrt(
      power(sin(radians((b->>'lat')::float - (a->>'lat')::float) / 2), 2)
    + cos(radians((a->>'lat')::float)) * cos(radians((b->>'lat')::float))
    * power(sin(radians((b->>'lon')::float - (a->>'lon')::float) / 2), 2)))))::numeric)
$$;

-- La réponse est-elle juste ? Une valeur mal formée est fausse, jamais une erreur.
create or replace function public.defi_juger(p_type text, p_rep jsonb, v jsonb) returns boolean
language plpgsql immutable set search_path = public
as $$
begin
  return coalesce(case p_type
    when 'carte'  then public.defi_km(v, p_rep) <= (p_rep->>'rayon')::numeric
    when 'ordre'  then v = p_rep->'ordre'
    when 'nombre' then abs((v#>>'{}')::numeric - (p_rep->>'valeur')::numeric)
                       <= abs((p_rep->>'valeur')::numeric) * (p_rep->>'tolerance')::numeric
    when 'mot'    then exists (select 1 from jsonb_array_elements_text(p_rep->'accepte') a
                               where public.defi_normal(a) = public.defi_normal(v#>>'{}'))
    when 'courbe' then v->>'courbe' = p_rep->>'courbe' and v->>'sens' = p_rep->>'sens'
    else v = p_rep->'bon' end, false);
exception when others then return false;
end $$;

-- Le défi d'un jour est prêt : questions 1, 3, 4, 5, et la 2 pour tous ou en HGG et en ESH.
create or replace function public.defi_pret(d date) returns boolean
language sql stable security definer set search_path = public
as $$
  select count(*) filter (where option = '' and rang <> 2) = 4
     and (count(*) filter (where option = '' and rang = 2) = 1
       or count(*) filter (where option <> '' and rang = 2) = 2)
    from public.defi_questions where jour = d
$$;

create or replace function public.defi_actif(u uuid) returns boolean
language sql stable security definer set search_path = public
as $$ select exists (select 1 from public.profils where id = u and statut = 'actif') $$;

-- Pseudos refusés : insultes, haine, faux comptes officiels. Le propriétaire peut en retirer d'autres (mes-defis.html).
create or replace function public.defi_pseudo_ok(p text) returns boolean
language sql immutable set search_path = public
as $$
  select p ~ '^[[:alnum:]][[:alnum:] _.-]{1,18}[[:alnum:]]$'
     and not (translate(replace(public.defi_normal(p), ' ', ''), '01345', 'oieas')
       ~ '(put(e|ain)|connard|connass|encul|salop|salaud|batard|^nique|nique(ta|ton|tout|moi)|(^|[^ha])bite|couille|chatte|merde|^pede|sale(pede|juif|arabe|noir)|gouine|tapette|negr|nigg|bougnoul|youpin|bicot|hitler|nazi|heil|fuck|shit|bitch|cunt|porn|viol(eur|er)|suicid|cancer|ecgprepa|administrateur|moderateur|^admin$)')
$$;

-- Série de jours terminés d'affilée, jusqu'à aujourd'hui (ou hier si aujourd'hui n'est pas fini).
create or replace function public.defi_serie(u uuid) returns integer
language sql stable security definer set search_path = public
as $$
  with j as (
    select jour from public.defi_reponses
     where utilisateur = u and repondu_le is not null group by jour having count(*) = 5
  ), n as (
    select jour, jour + (row_number() over (order by jour desc))::int as g from j
  )
  select count(*)::int from n
   where g = (select g from n where jour >= public.defi_aujourdhui() - 1 order by jour desc limit 1)
$$;

-- Temps prévu pour une question, en secondes : les maths demandent plus de temps qu'un choix rapide.
create or replace function public.defi_temps(p_rang int, p_type text) returns int
language sql immutable set search_path = public
as $$
  select case when p_rang = 3 then 90 when p_type = 'ordre' then 60 when p_type = 'mot' then 45
              when p_type in ('nombre', 'courbe') then 40 else 30 end
$$;

-- Points d'une réponse : 0 si elle est fausse ; juste, 100 pendant le premier sixième du temps prévu, puis de moins en moins, jamais sous 50.
create or replace function public.defi_note(p_juste boolean, p_ms int, p_rang int, p_type text) returns int
language sql immutable set search_path = public
as $$
  select case when p_juste then round(100 - 50 * least(1, greatest(0,
           (coalesce(p_ms, 0) / 1000.0 / public.defi_temps(p_rang, p_type) - 1 / 6.0) * 6 / 5.0)))::int else 0 end
$$;

-- Points et temps des joueurs classés entre deux jours (usage interne).
drop function if exists public.defi_points(date, date, text, boolean);
create or replace function public.defi_points(p_de date, p_a date, p_annee text default null, p_finis boolean default false)
returns table (utilisateur uuid, pseudo text, points int, justes int, temps bigint, place bigint)
language sql stable security definer set search_path = public
as $$
  with s as (
    select r.utilisateur, j.pseudo,
           sum(public.defi_note(r.juste, r.duree_ms, r.rang, m.type))::int points,
           (count(*) filter (where r.juste))::int justes, sum(r.duree_ms)::bigint temps
      from public.defi_reponses r
      join public.defi_questions m on m.jour = r.jour and m.rang = r.rang and m.option = r.option
      join public.defi_joueurs j on j.utilisateur = r.utilisateur and j.classe and j.pseudo is not null
      join public.profils p on p.id = r.utilisateur and p.role <> 'admin' and p.statut = 'actif'
     where r.jour between p_de and p_a and r.repondu_le is not null
       and (p_annee is null or j.annee = p_annee)
     group by r.utilisateur, j.pseudo
    having not p_finis or count(*) = 5
  )
  select s.*, rank() over (order by s.points desc, s.temps) from s
$$;

revoke all on function public.defi_aujourdhui(), public.defi_lundi(date), public.defi_normal(text), public.defi_variante(int, uuid, date, text, text[]),
  public.defi_km(jsonb, jsonb), public.defi_juger(text, jsonb, jsonb), public.defi_pret(date), public.defi_actif(uuid),
  public.defi_pseudo_ok(text), public.defi_temps(int, text), public.defi_note(boolean, int, int, text), public.defi_serie(uuid), public.defi_points(date, date, text, boolean)
  from public, anon, authenticated;

-- ─── Où en est l'élève aujourd'hui ─────────────────────────────────
create or replace function public.defi_etat() returns json
language plpgsql stable security definer set search_path = public
as $$
declare
  u uuid := auth.uid(); d date := public.defi_aujourdhui();
  j public.defi_joueurs; q record; v_rep json; n int;
begin
  if u is null then return json_build_object('erreur', 'anonyme'); end if;
  if not public.defi_actif(u) then return json_build_object('erreur', 'compte'); end if;
  if not public.defi_pret(d) then return json_build_object('jour', d, 'pret', false); end if;
  select * into j from public.defi_joueurs where utilisateur = u;
  select annee, eco, array_remove(langues, 'autre') langues into q from public.questionnaire where utilisateur = u;
  select coalesce(json_agg(json_build_object('rang', r.rang, 'juste', r.juste, 'option', r.option,
           'points', public.defi_note(r.juste, r.duree_ms, r.rang, m.type)) order by r.rang), '[]'::json),
         count(*) into v_rep, n
    from public.defi_reponses r join public.defi_questions m on m.jour = r.jour and m.rang = r.rang and m.option = r.option
   where r.utilisateur = u and r.jour = d and r.repondu_le is not null;
  return json_build_object(
    'jour', d, 'pret', true,
    'joueur', case when j.utilisateur is null then null else
      json_build_object('pseudo', j.pseudo, 'option', j.option, 'annee', j.annee, 'classe', j.classe, 'langues', j.langues) end,
    'connu', json_build_object('annee', case when q.annee = 'cube' then '2' when q.annee in ('1', '2') then q.annee end, 'option', q.eco, 'langues', q.langues),
    'matieres', (select json_agg(x.matiere order by x.rang) from (
        select distinct on (m.rang) m.rang, m.matiere from public.defi_questions m
          left join public.defi_reponses r on r.utilisateur = u and r.jour = d and r.rang = m.rang
         where m.jour = d and m.option in ('', coalesce(r.option, public.defi_variante(m.rang, u, d, coalesce(j.option, q.eco), coalesce(j.langues, q.langues))))
         order by m.rang, m.option desc) x),
    'reponses', v_rep, 'fini', n = 5,
    'serie', public.defi_serie(u));
end $$;

-- ─── S'inscrire, ou changer de pseudo et de matière ────────────────
drop function if exists public.defi_inscrire(text, text, text, boolean);
create or replace function public.defi_inscrire(p_pseudo text, p_option text, p_annee text, p_classe boolean, p_langues text[] default null) returns json
language plpgsql volatile security definer set search_path = public
as $$
declare u uuid := auth.uid(); v text := nullif(btrim(regexp_replace(coalesce(p_pseudo, ''), '\s+', ' ', 'g')), '');
begin
  if u is null or not public.defi_actif(u) then return json_build_object('erreur', 'compte'); end if;
  if p_option not in ('hgg', 'esh') or p_option is null then return json_build_object('erreur', 'option'); end if;
  if coalesce(p_classe, true) and v is null then return json_build_object('erreur', 'pseudo_vide'); end if;
  if v is not null and not public.defi_pseudo_ok(v) then return json_build_object('erreur', 'pseudo_refuse'); end if;
  if p_langues is not null and not (p_langues <@ array['anglais', 'espagnol', 'allemand'] and cardinality(p_langues) between 1 and 2) then
    return json_build_object('erreur', 'langues');
  end if;
  if cardinality(p_langues) = 2 and p_langues[1] = p_langues[2] then return json_build_object('erreur', 'langues'); end if;
  insert into public.defi_joueurs (utilisateur, pseudo, option, annee, classe, langues, langues_depuis)
    values (u, v, p_option, case when p_annee in ('1', '2') then p_annee else 'autre' end, coalesce(p_classe, true), p_langues,
      -- question de langue déjà jouée aujourd'hui : la nouvelle LVA commence demain
      public.defi_aujourdhui() + (select count(*) from public.defi_reponses where utilisateur = u and jour = public.defi_aujourdhui() and rang = 5 and repondu_le is not null)::int)
  on conflict (utilisateur) do update
    set pseudo = coalesce(excluded.pseudo, defi_joueurs.pseudo), option = excluded.option,
        annee = excluded.annee, classe = excluded.classe,
        langues_depuis = case when excluded.langues is null or excluded.langues = defi_joueurs.langues
                              then defi_joueurs.langues_depuis else excluded.langues_depuis end,
        langues = coalesce(excluded.langues, defi_joueurs.langues);
  return json_build_object('ok', true);
exception when unique_violation then return json_build_object('erreur', 'pseudo_pris');
end $$;

-- ─── Une question (dans l'ordre) ───────────────────────────────────
create or replace function public.defi_question(p_rang int) returns json
language plpgsql volatile security definer set search_path = public
as $$
declare
  u uuid := auth.uid(); d date := public.defi_aujourdhui();
  j public.defi_joueurs; q public.defi_questions; r public.defi_reponses; n int;
begin
  if u is null or not public.defi_actif(u) then return json_build_object('erreur', 'compte'); end if;
  if not public.defi_pret(d) then return json_build_object('erreur', 'pas_pret'); end if;
  select * into j from public.defi_joueurs where utilisateur = u;
  if not found then return json_build_object('erreur', 'inscription'); end if;
  select count(*) into n from public.defi_reponses where utilisateur = u and jour = d and repondu_le is not null;
  if p_rang is null or p_rang < 1 or p_rang > least(5, n + 1) then return json_build_object('erreur', 'ordre'); end if;
  select * into r from public.defi_reponses where utilisateur = u and jour = d and rang = p_rang;
  select * into q from public.defi_questions
   where jour = d and rang = p_rang and option in ('', coalesce(r.option, public.defi_variante(p_rang, u, d, j.option, j.langues))) order by option desc limit 1;
  if r.utilisateur is null then
    insert into public.defi_reponses (utilisateur, jour, rang, option) values (u, d, p_rang, q.option)
    on conflict do nothing;
  end if;
  return json_build_object('jour', d, 'rang', q.rang, 'matiere', q.matiere, 'type', q.type, 'contenu', q.contenu,
    'temps', public.defi_temps(q.rang, q.type),
    'passe', case when r.utilisateur is null then 0 else greatest(0, extract(epoch from clock_timestamp() - r.vue_le)) end,
    'jouee', case when r.repondu_le is null then null else json_build_object(
      'juste', r.juste, 'points', public.defi_note(r.juste, r.duree_ms, r.rang, q.type),
      'valeur', r.valeur, 'reponse', q.reponse, 'explication', q.explication) end);
end $$;

-- ─── Répondre (une seule fois) ─────────────────────────────────────
create or replace function public.defi_repondre(p_rang int, p_valeur jsonb) returns json
language plpgsql volatile security definer set search_path = public
as $$
declare
  u uuid := auth.uid(); d date := public.defi_aujourdhui();
  q public.defi_questions; r public.defi_reponses; ok boolean; v_n int; v_t int;
begin
  if u is null or not public.defi_actif(u) then return json_build_object('erreur', 'compte'); end if;
  if p_valeur is null or length(p_valeur::text) > 400 then return json_build_object('erreur', 'valeur'); end if;
  select * into r from public.defi_reponses where utilisateur = u and jour = d and rang = p_rang for update;
  if not found then return json_build_object('erreur', 'ordre'); end if;   -- question jamais ouverte, ou minuit passé
  select * into q from public.defi_questions where jour = d and rang = p_rang and option = r.option;
  if r.repondu_le is null then
    ok := public.defi_juger(q.type, q.reponse, p_valeur);
    update public.defi_reponses set repondu_le = clock_timestamp(), valeur = p_valeur, juste = ok,
           duree_ms = least(180000, greatest(0, extract(epoch from clock_timestamp() - vue_le) * 1000))::int
     where utilisateur = u and jour = d and rang = p_rang returning * into r;
  end if;
  select count(*), count(*) filter (where x.juste) into v_n, v_t
    from public.defi_reponses x join public.profils p on p.id = x.utilisateur and p.role <> 'admin'
   where x.jour = d and x.rang = p_rang and x.option = r.option and x.repondu_le is not null;
  return json_build_object('juste', r.juste, 'points', public.defi_note(r.juste, r.duree_ms, r.rang, q.type), 'valeur', r.valeur, 'reponse', q.reponse, 'explication', q.explication,
    'trouve', case when v_n >= 10 then round(100.0 * v_t / v_n) end,
    'km', case when q.type = 'carte' then public.defi_km(r.valeur, q.reponse) end);
exception when invalid_text_representation or numeric_value_out_of_range then
  return json_build_object('erreur', 'valeur');
end $$;

-- ─── Classement ────────────────────────────────────────────────────
-- p_filtre : 'tous', '1' (ECG1) ou '2' (ECG2). Les 100 premiers de la semaine, l'élève et ses voisins,
-- sa place du jour et la répartition des notes du jour. Jamais d'identifiant ni d'adresse.
create or replace function public.defi_classement(p_filtre text default 'tous') returns json
language plpgsql stable security definer set search_path = public
as $$
declare
  u uuid := auth.uid(); d date := public.defi_aujourdhui(); l date := public.defi_lundi(d);
  a text := case when p_filtre in ('1', '2') then p_filtre end; res json;
begin
  if u is null or not public.defi_actif(u) then return json_build_object('erreur', 'compte'); end if;
  with s as (
    select *, row_number() over (order by place, pseudo) o from public.defi_points(l, d, a)
  ), moi as (select * from s where utilisateur = u),
  j as (select * from public.defi_points(d, d, a, true)),
  hier as (select place from public.defi_points(l, d - 1, a) where utilisateur = u),
  notes as (
    select n, count(x.utilisateur) c from generate_series(0, 5) n left join j x on x.justes = n group by n
  )
  select json_build_object(
    'lundi', l, 'jour', d, 'total', (select count(*) from s),
    'premiers', coalesce((select json_agg(json_build_object('place', place, 'pseudo', pseudo, 'points', points, 'moi', utilisateur = u) order by o)
                  from s where o <= 100), '[]'::json),
    'moi', (select json_build_object('place', place, 'points', points,
                  'gagne', (select place from hier) - place) from moi),
    'voisins', coalesce((select json_agg(json_build_object('place', s.place, 'pseudo', s.pseudo, 'points', s.points, 'moi', s.utilisateur = u) order by s.o)
                  from s, moi where s.o between moi.o - 2 and moi.o + 2), '[]'::json),
    'aujourdhui', (select json_build_object('place', place, 'points', points, 'justes', justes, 'total', (select count(*) from j)) from j where utilisateur = u),
    'notes', (select json_agg(c order by n) from notes)
  ) into res;
  return res;
end $$;

-- ─── Administration (mes-defis.html) ───────────────────────────────
create or replace function public.defi_admin_semaine(p_debut date) returns json
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.premium_est_admin() then raise exception 'non_autorise'; end if;
  return (select coalesce(json_agg(json_build_object('jour', q.jour, 'rang', q.rang, 'option', q.option, 'matiere', q.matiere,
      'type', q.type, 'contenu', q.contenu, 'reponse', q.reponse, 'explication', q.explication,
      'joueurs', s.n, 'justes', s.t) order by q.jour, q.rang, q.option desc), '[]'::json)
    from public.defi_questions q
    left join lateral (select count(*) n, count(*) filter (where r.juste) t from public.defi_reponses r
      where r.jour = q.jour and r.rang = q.rang and r.option = q.option and r.repondu_le is not null) s on true
   where q.jour between p_debut and p_debut + 6);
end $$;

-- Jours prêts à partir d'aujourd'hui (nombre d'avance).
create or replace function public.defi_admin_avance() returns json
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.premium_est_admin() then raise exception 'non_autorise'; end if;
  return json_build_object('jour', public.defi_aujourdhui(),
    'prets', (select coalesce(json_agg(jour order by jour), '[]'::json) from
      (select distinct jour from public.defi_questions where jour >= public.defi_aujourdhui()) x where public.defi_pret(jour)),
    'joueurs', (select count(*) from public.defi_joueurs));
end $$;

-- Ajoute ou corrige des questions. Une réponse corrigée après coup refait la correction de tous ceux qui ont joué.
create or replace function public.defi_admin_enregistrer(p_questions jsonb) returns json
language plpgsql volatile security definer set search_path = public
as $$
declare q jsonb; n int := 0;
begin
  if not public.premium_est_admin() then raise exception 'non_autorise'; end if;
  for q in select * from jsonb_array_elements(p_questions) loop
    insert into public.defi_questions (jour, rang, option, matiere, type, contenu, reponse, explication)
    values ((q->>'jour')::date, (q->>'rang')::smallint, coalesce(q->>'option', ''), q->>'matiere', q->>'type',
            q->'contenu', q->'reponse', coalesce(q->'explication', '{}'::jsonb))
    on conflict (jour, rang, option) do update set matiere = excluded.matiere, type = excluded.type,
      contenu = excluded.contenu, reponse = excluded.reponse, explication = excluded.explication, maj = now();
    update public.defi_reponses set juste = public.defi_juger(q->>'type', q->'reponse', valeur)
     where jour = (q->>'jour')::date and rang = (q->>'rang')::smallint and option = coalesce(q->>'option', '')
       and repondu_le is not null;
    n := n + 1;
  end loop;
  return json_build_object('ok', true, 'n', n);
end $$;

create or replace function public.defi_admin_pseudos(p_recherche text default '') returns json
language plpgsql stable security definer set search_path = public
as $$
begin
  if not public.premium_est_admin() then raise exception 'non_autorise'; end if;
  return (select coalesce(json_agg(x order by x.cree desc), '[]'::json) from (
    select j.utilisateur id, j.pseudo, j.annee, j.option, j.classe, j.cree from public.defi_joueurs j
     where j.pseudo is not null and strpos(lower(j.pseudo), lower(coalesce(p_recherche, ''))) > 0
     order by j.cree desc limit 200) x);
end $$;

-- Retire un pseudo : l'élève n'apparaît plus et doit en choisir un autre pour être classé. Ses points restent.
create or replace function public.defi_admin_retirer_pseudo(p_id uuid) returns json
language plpgsql volatile security definer set search_path = public
as $$
begin
  if not public.premium_est_admin() then raise exception 'non_autorise'; end if;
  update public.defi_joueurs set pseudo = null where utilisateur = p_id;
  return json_build_object('ok', found);
end $$;

do $$
declare f text;
begin
  foreach f in array array['defi_etat()', 'defi_inscrire(text, text, text, boolean, text[])', 'defi_question(int)',
    'defi_repondre(int, jsonb)', 'defi_classement(text)', 'defi_admin_semaine(date)', 'defi_admin_avance()',
    'defi_admin_enregistrer(jsonb)', 'defi_admin_pseudos(text)', 'defi_admin_retirer_pseudo(uuid)'] loop
    execute format('revoke all on function public.%s from public, anon', f);
    execute format('grant execute on function public.%s to authenticated', f);
  end loop;
end $$;
