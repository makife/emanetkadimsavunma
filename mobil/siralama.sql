-- Emanet: Kadim Savunma haftalık sıralama (Supabase, SQL Editor'da bir kez çalıştır)
create table if not exists public.usturlap_oyuncu (id uuid primary key, sir uuid not null, ad text not null default 'Gazi', yasak boolean not null default false, olustu timestamptz not null default now());
create table if not exists public.usturlap_skor (hafta int not null, oyuncu uuid not null references public.usturlap_oyuncu(id) on delete cascade, puan int not null default 0, devir int not null default 1, sefer int not null default 0, yazildi timestamptz not null default now(), primary key (hafta, oyuncu));
create index if not exists usturlap_skor_sira on public.usturlap_skor (hafta, puan desc);
alter table public.usturlap_oyuncu enable row level security; alter table public.usturlap_skor enable row level security; -- politika yok: tablolara doğrudan erişilemez, yalnız aşağıdaki işlevler çalışır
create or replace function public.usturlap_hafta() returns int language sql stable set search_path = '' as $$ select floor(((now() at time zone 'Europe/Istanbul')::date - date '1970-01-01' + 3) / 7.0)::int $$;
create or replace function public.skor_yaz(p_id uuid, p_sir uuid, p_ad text, p_hafta int, p_puan int, p_devir int, p_sefer int) returns void language plpgsql security definer set search_path = '' as $$
declare o public.usturlap_oyuncu; eski public.usturlap_skor; ad_ text := left(btrim(regexp_replace(coalesce(p_ad, ''), '[^[:alnum:] ._-]', '', 'g')), 14);
begin
  if p_hafta <> public.usturlap_hafta() or p_puan < 0 or p_puan > 20000 or p_devir not between 1 and 500 or p_sefer not between 0 and 5000 then return; end if;
  insert into public.usturlap_oyuncu(id, sir, ad) values (p_id, p_sir, coalesce(nullif(ad_, ''), 'Gazi')) on conflict (id) do nothing;
  select * into o from public.usturlap_oyuncu where id = p_id; if o.sir <> p_sir or o.yasak then return; end if;
  update public.usturlap_oyuncu set ad = coalesce(nullif(ad_, ''), 'Gazi') where id = p_id;
  select * into eski from public.usturlap_skor where hafta = p_hafta and oyuncu = p_id;
  if found and (p_puan <= eski.puan or p_puan - eski.puan > 160 + 3 * extract(epoch from now() - eski.yazildi)) then return; end if; -- süreye göre imkânsız artış yazılmaz
  insert into public.usturlap_skor(hafta, oyuncu, puan, devir, sefer) values (p_hafta, p_id, p_puan, p_devir, p_sefer)
  on conflict (hafta, oyuncu) do update set puan = excluded.puan, devir = greatest(public.usturlap_skor.devir, excluded.devir), sefer = greatest(public.usturlap_skor.sefer, excluded.sefer), yazildi = now();
end $$;
create or replace function public.siralama(p_id uuid, p_hafta int) returns table (sira bigint, ad text, puan int, devir int, ben boolean) language sql stable security definer set search_path = '' as $$
  with t as (select row_number() over (order by s.puan desc, s.yazildi) as sira, o.ad, s.puan, s.devir, o.id = p_id as ben from public.usturlap_skor s join public.usturlap_oyuncu o on o.id = s.oyuncu where s.hafta = p_hafta and not o.yasak)
  select t.sira, t.ad, t.puan, t.devir, t.ben from t where t.sira <= 100 or t.ben order by t.sira $$;
revoke all on function public.skor_yaz(uuid, uuid, text, int, int, int, int), public.siralama(uuid, int) from public;
grant execute on function public.skor_yaz(uuid, uuid, text, int, int, int, int), public.siralama(uuid, int) to anon, authenticated;
