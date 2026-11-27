-- =========================================================================
-- Gages : schéma Supabase
-- À coller une seule fois dans Supabase > SQL Editor > New query > Run.
--
-- Personne ne peut lire ou écrire les tables directement : tout passe par
-- les fonctions ci-dessous, qui vérifient le code secret du groupe.
-- Le code et les joueurs se règlent dans le bloc "RÉGLAGES" tout en bas.
-- =========================================================================

create table if not exists joueurs (
  nom   text primary key,
  ordre int not null default 0
);

create table if not exists gages (
  id             bigint generated always as identity primary key,
  texte          text not null,
  niveau         smallint not null check (niveau between 0 and 3), -- 0 = gage custom
  points         smallint not null check (points between 1 and 3),
  statut         text not null default 'pool' check (statut in ('pool', 'actif', 'fait', 'passe')),
  auteur         text references joueurs(nom) on update cascade,
  semaine_custom date,
  tire_le        timestamptz,
  fait_par       text references joueurs(nom) on update cascade,
  fait_le        timestamptz,
  passe_le       timestamptz,
  cree_le        timestamptz not null default now()
);
create index if not exists gages_statut_niveau on gages (statut, niveau);

create table if not exists reglages (
  cle    text primary key,
  valeur text not null
);

alter table joueurs  enable row level security;
alter table gages    enable row level security;
alter table reglages enable row level security;
-- Aucune policy : l'accès direct aux tables est fermé.

-- Début de la semaine de jeu : le jeudi à 6 h, heure de Paris.
create or replace function semaine_debut(ts timestamptz)
returns date language sql stable as $$
  select d - ((extract(isodow from d)::int - 4 + 7) % 7)
  from (select ((ts at time zone 'Europe/Paris') - interval '6 hours')::date as d) s
$$;

create or replace function _verifier(p_code text)
returns void language plpgsql security definer set search_path = public as $$
begin
  if not exists (
    select 1 from reglages
    where cle = 'code' and valeur = encode(sha256(convert_to(coalesce(p_code, ''), 'UTF8')), 'hex')
  ) then
    raise exception 'code_invalide';
  end if;
end $$;
revoke execute on function _verifier(text) from public, anon, authenticated;

-- Tout l'état visible du jeu (sans les gages encore cachés dans la pioche).
create or replace function etat(p_code text)
returns json language plpgsql security definer set search_path = public as $$
begin
  perform _verifier(p_code);
  return json_build_object(
    'maintenant', now(),
    'semaine',    semaine_debut(now()),
    'joueurs',    (select coalesce(json_agg(nom order by ordre, nom), '[]'::json) from joueurs),
    'restants',   (select coalesce(json_object_agg(niveau, n), '{}'::json)
                   from (select niveau, count(*) n from gages where statut = 'pool' group by niveau) s),
    'gages',      (select coalesce(json_agg(g order by g.id), '[]'::json) from (
                     select id, texte, niveau, points, statut, auteur, semaine_custom,
                            tire_le, fait_par, fait_le, passe_le
                     from gages where statut <> 'pool') g)
  );
end $$;

-- Tirer un gage au hasard dans la pioche : il quitte la pioche pour toujours.
create or replace function tirer(p_code text, p_niveau int)
returns json language plpgsql security definer set search_path = public as $$
declare r gages;
begin
  perform _verifier(p_code);
  update gages set statut = 'actif', tire_le = now()
  where id = (select id from gages where statut = 'pool' and niveau = p_niveau
              order by random() limit 1 for update skip locked)
  returning * into r;
  if r.id is null then raise exception 'pioche_vide'; end if;
  return row_to_json(r);
end $$;

-- Valider un gage : un seul joueur peut le prendre.
create or replace function valider(p_code text, p_id bigint, p_joueur text)
returns json language plpgsql security definer set search_path = public as $$
declare r gages;
begin
  perform _verifier(p_code);
  if not exists (select 1 from joueurs where nom = p_joueur) then raise exception 'joueur_inconnu'; end if;
  select * into r from gages where id = p_id for update;
  if r.id is null or r.statut <> 'actif' then raise exception 'deja_pris'; end if;
  if r.niveau = 0 and r.semaine_custom <> semaine_debut(now()) then raise exception 'custom_expire'; end if;
  if r.niveau = 0 and r.auteur = p_joueur then raise exception 'propre_gage'; end if;
  update gages set statut = 'fait', fait_par = p_joueur, fait_le = now() where id = p_id returning * into r;
  return row_to_json(r);
end $$;

-- Annuler une validation faite par erreur (30 minutes maximum).
create or replace function annuler(p_code text, p_id bigint)
returns json language plpgsql security definer set search_path = public as $$
declare r gages;
begin
  perform _verifier(p_code);
  update gages set statut = 'actif', fait_par = null, fait_le = null
  where id = p_id and statut = 'fait' and fait_le > now() - interval '30 minutes'
  returning * into r;
  if r.id is null then raise exception 'trop_tard'; end if;
  return row_to_json(r);
end $$;

-- Passer un gage trop nul : il ne rapporte rien et disparaît pour toujours.
create or replace function passer(p_code text, p_id bigint)
returns json language plpgsql security definer set search_path = public as $$
declare r gages;
begin
  perform _verifier(p_code);
  update gages set statut = 'passe', passe_le = now()
  where id = p_id and statut = 'actif'
  returning * into r;
  if r.id is null then raise exception 'deja_pris'; end if;
  return row_to_json(r);
end $$;

-- Proposer un gage custom pour la semaine (1 point).
create or replace function proposer(p_code text, p_texte text, p_auteur text)
returns json language plpgsql security definer set search_path = public as $$
declare r gages; t text := btrim(coalesce(p_texte, ''));
begin
  perform _verifier(p_code);
  if not exists (select 1 from joueurs where nom = p_auteur) then raise exception 'joueur_inconnu'; end if;
  if char_length(t) < 5 or char_length(t) > 300 then raise exception 'texte_invalide'; end if;
  insert into gages (texte, niveau, points, statut, auteur, semaine_custom, tire_le)
  values (t, 0, 1, 'actif', p_auteur, semaine_debut(now()), now())
  returning * into r;
  return row_to_json(r);
end $$;

-- Remplir la pioche (utilisé par tools/remplir_pioche.py).
create or replace function ajouter_gages(p_code text, p_liste jsonb)
returns int language plpgsql security definer set search_path = public as $$
declare n int;
begin
  perform _verifier(p_code);
  insert into gages (texte, niveau, points)
  select e->>'texte', (e->>'niveau')::smallint, (e->>'niveau')::smallint
  from jsonb_array_elements(p_liste) e
  where (e->>'niveau')::int between 1 and 3
    and not exists (select 1 from gages g where g.texte = e->>'texte');
  get diagnostics n = row_count;
  return n;
end $$;

-- Vider la pioche (gages pas encore tirés) avant d'en importer une nouvelle.
-- L'historique (gages tirés, faits ou passés) n'est pas touché.
create or replace function vider_pioche(p_code text)
returns int language plpgsql security definer set search_path = public as $$
declare n int;
begin
  perform _verifier(p_code);
  delete from gages where statut = 'pool';
  get diagnostics n = row_count;
  return n;
end $$;

-- =========================================================================
-- RÉGLAGES : remplace le code et les prénoms avant de lancer.
-- =========================================================================
insert into reglages (cle, valeur)
values ('code', encode(sha256(convert_to('REMPLACE-MOI', 'UTF8')), 'hex'))
on conflict (cle) do update set valeur = excluded.valeur;

insert into joueurs (nom, ordre) values
  ('Joueur 1', 1), ('Joueur 2', 2), ('Joueur 3', 3), ('Joueur 4', 4)
on conflict (nom) do update set ordre = excluded.ordre;
