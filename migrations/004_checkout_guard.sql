alter table bookings add column if not exists packet_token text;
alter table bookings add column if not exists ip_hash text;
create index if not exists bookings_created_at on bookings (created_at desc);
create index if not exists bookings_ip_created on bookings (ip_hash, created_at desc);
