create table registrations (
  id bigint generated always as identity primary key,
  created_at timestamptz default now(),
  participation text,
  name text,
  email text unique not null,
  contact text,
  college text,
  domain text,
  year text,
  teammate_name text,
  teammate_email text unique,
  teammate_contact text,
  teammate_college text,
  teammate_domain text,
  teammate_year text,
  coding_language text,
  difficulty_level text
);

-- RLS on, no public policies: only the service_role key (server-side) can read/write
alter table registrations enable row level security;