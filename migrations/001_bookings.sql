create table if not exists bookings (
  id text primary key,
  stripe_session_id text unique,
  service text not null,
  amount_cents integer not null,
  currency text not null default 'usd',
  status text not null,
  client_name text not null,
  email text not null,
  phone text,
  zip text,
  pet_name text,
  species text,
  preferred_date text,
  notes text,
  created_at timestamptz not null default now(),
  paid_at timestamptz
);

create index if not exists bookings_email_created on bookings (email, created_at desc);
