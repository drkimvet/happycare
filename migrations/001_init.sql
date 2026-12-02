create table if not exists accounts (
  owner text primary key,
  cash numeric(18, 2) not null default 0,
  sample_data boolean not null default true,
  created_at timestamptz not null default now()
);

create table if not exists positions (
  id text primary key,
  owner text not null references accounts(owner) on delete cascade,
  ticker text not null,
  quantity numeric(18, 6) not null,
  avg_cost numeric(18, 6) not null,
  notes text not null default '',
  updated_at timestamptz not null default now(),
  unique (owner, ticker)
);

create table if not exists trades (
  id text primary key,
  owner text not null references accounts(owner) on delete cascade,
  ticker text not null,
  side text not null check (side in ('buy', 'sell', 'import', 'remove', 'cash')),
  quantity numeric(18, 6) not null default 0,
  price numeric(18, 6) not null default 0,
  cash_delta numeric(18, 2) not null default 0,
  notes text not null default '',
  occurred_at timestamptz not null default now()
);

create index if not exists trades_owner_occurred on trades (owner, occurred_at desc);

create table if not exists watchlist (
  id text primary key,
  owner text not null references accounts(owner) on delete cascade,
  ticker text not null,
  created_at timestamptz not null default now(),
  unique (owner, ticker)
);
