-- HRAI-GO · esquema do Postgres que roda dentro do contêiner.
-- Consolida as quatro migrações de supabase/migrations/ (respostas_demo, reacoes, identificacao, rodada1) sem o que era
-- do Supabase: não há auth.uid(), nem RLS, nem publicação supabase_realtime. Quem garante que cada pessoa só escreve a
-- própria linha é o servidor (docker/server/hraigo_server.py), que tira o pid do token assinado. As regras de formato
-- continuam aqui, no banco, para valerem mesmo se alguém escrever por outro caminho.
-- Idempotente: roda a cada partida do contêiner.

create table if not exists public.respostas (
  sala      text        not null check (sala ~ '^[a-z0-9-]{4,40}$'),
  pid       uuid        not null,
  k         text        not null,
  v         jsonb       not null check (octet_length(v::text) <= 1200),
  setor     text        check (setor is null or setor in ('gov','reg','leg','est','aca','soc','pri','out')),
  ts        bigint      not null,
  criado_em timestamptz not null default now(),
  primary key (sala, pid, k)
);

alter table public.respostas drop constraint if exists respostas_k_check;
alter table public.respostas add constraint respostas_k_check
  check (k in ('setor', 'q1', 'q2', 'q2r1', 'q3', 'q4', 'nome') or k ~ '^r:[A-Za-z0-9-]{1,64}$');

alter table public.respostas drop constraint if exists respostas_nome_check;
alter table public.respostas add constraint respostas_nome_check
  check (k <> 'nome' or jsonb_typeof(v) = 'null'
         or (jsonb_typeof(v) = 'string' and char_length(btrim(v #>> '{}')) between 1 and 60));

alter table public.respostas drop constraint if exists respostas_q2r1_check;
alter table public.respostas add constraint respostas_q2r1_check
  check (k <> 'q2r1' or (jsonb_typeof(v) = 'number' and (v #>> '{}')::numeric between -1 and 1));

comment on column public.respostas.k is
  'Chave da resposta: setor, q1..q4, q2r1 (posição cega da rodada 1), nome (identificação opcional; null = anônimo) ou r:<pid> (reação).';

create index if not exists respostas_sala_ts on public.respostas (sala, ts);

-- Tempo real: cada gravação avisa os servidores conectados. O payload cabe nos 8000 bytes do NOTIFY porque v tem no máximo 1200.
create or replace function public.notifica_resposta() returns trigger language plpgsql as $$
begin
  perform pg_notify('respostas', json_build_object('sala', new.sala, 'pid', new.pid, 'k', new.k, 'v', new.v, 'setor', new.setor, 'ts', new.ts)::text);
  return new;
end $$;

drop trigger if exists respostas_notifica on public.respostas;
create trigger respostas_notifica after insert or update on public.respostas
  for each row execute function public.notifica_resposta();

-- Limpeza após a sessão (LGPD: não guardar além do necessário): docker/limpar-sala.sh <sala>
