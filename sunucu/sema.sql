-- Neon veritabanı şeması. Sunucu her açılışta çalıştırır, var olan veriye dokunmaz.
create table if not exists hesap (id uuid primary key default gen_random_uuid(), saglayici text not null check (saglayici in ('google', 'apple')), kimlik text not null, eposta text, ad text, foto text, apple_jeton text, olustu timestamptz not null default now(), son_giris timestamptz not null default now(), unique (saglayici, kimlik));
create table if not exists oturum (ozet text primary key, hesap uuid not null references hesap(id) on delete cascade, bitis timestamptz not null);
create index if not exists oturum_hesap on oturum (hesap);
create table if not exists tek_kullanim (ozet text primary key, bitis timestamptz not null);
create table if not exists kayit (hesap uuid primary key references hesap(id) on delete cascade, surum int not null, veri jsonb not null, yazildi timestamptz not null default now());
create table if not exists oyuncu (id uuid primary key, sir uuid not null, hesap uuid references hesap(id) on delete cascade, ad text not null default 'Gazi', yasak boolean not null default false, olustu timestamptz not null default now());
create index if not exists oyuncu_hesap on oyuncu (hesap);
create table if not exists skor (hafta int not null, oyuncu uuid not null references oyuncu(id) on delete cascade, puan int not null default 0, devir int not null default 1, sefer int not null default 0, yazildi timestamptz not null default now(), primary key (hafta, oyuncu));
create index if not exists skor_sira on skor (hafta, puan desc);
create or replace function oyun_haftasi() returns int language sql stable as $$ select floor(((now() at time zone 'Europe/Istanbul')::date - date '1970-01-01' + 3) / 7.0)::int $$;
create or replace function skor_yaz(p_id uuid, p_sir uuid, p_hesap uuid, p_ad text, p_hafta int, p_puan int, p_devir int, p_sefer int) returns void language plpgsql as $$
declare o oyuncu; eski skor; ad_ text := left(btrim(regexp_replace(coalesce(p_ad, ''), '[^[:alnum:] ._-]', '', 'g')), 14);
begin
  if p_hafta <> oyun_haftasi() or p_puan < 0 or p_puan > 20000 or p_devir not between 1 and 500 or p_sefer not between 0 and 5000 then return; end if;
  insert into oyuncu(id, sir) values (p_id, p_sir) on conflict (id) do nothing;
  select * into o from oyuncu where id = p_id for update; if o.sir <> p_sir or o.yasak then return; end if;
  update oyuncu set ad = coalesce(nullif(ad_, ''), 'Gazi'), hesap = coalesce(p_hesap, hesap) where id = p_id;
  select * into eski from skor where hafta = p_hafta and oyuncu = p_id;
  if found and (p_puan <= eski.puan or p_puan - eski.puan > 160 + 3 * extract(epoch from now() - eski.yazildi)) then return; end if; -- süreye göre imkânsız artış yazılmaz
  insert into skor(hafta, oyuncu, puan, devir, sefer) values (p_hafta, p_id, p_puan, p_devir, p_sefer)
  on conflict (hafta, oyuncu) do update set puan = excluded.puan, devir = greatest(skor.devir, excluded.devir), sefer = greatest(skor.sefer, excluded.sefer), yazildi = now();
end $$;
