-- TrialistMD Academy database schema (PostgreSQL 14+; works on Supabase).
-- Run once:  psql "$DATABASE_URL" -f db/schema.sql
-- Only the data the privacy notice lists is stored: name, email, progress, quiz results, certificates.

create extension if not exists pgcrypto;

create table if not exists users (
  id          uuid primary key default gen_random_uuid(),
  email       text not null unique,
  name        text not null,
  role        text not null default 'learner' check (role in ('learner', 'admin')),
  created_at  timestamptz not null default now()
);

-- One-time sign-in codes. Only a hash of the code is stored.
create table if not exists login_codes (
  email       text primary key,
  code_hash   text not null,
  token_hash  text not null,
  pending_name text,                                -- name typed by a new learner, used once the code is verified
  expires_at  timestamptz not null,
  attempts    int not null default 0,
  sent_at     timestamptz not null default now()
);

create table if not exists progress (
  user_id         uuid not null references users(id) on delete cascade,
  module_id       text not null,
  sections_viewed text[] not null default '{}',
  last_section    text,
  updated_at      timestamptz not null default now(),
  primary key (user_id, module_id)
);

create table if not exists quiz_attempts (
  id           uuid primary key default gen_random_uuid(),
  user_id      uuid not null references users(id) on delete cascade,
  module_id    text not null,
  started_at   timestamptz not null default now(),
  finished_at  timestamptz,
  answers      jsonb not null default '{}'::jsonb,   -- { questionId: { choice, correct } }
  question_ids text[] not null default '{}',
  score        int,                                   -- percentage 0-100
  passed       boolean
);
create index if not exists quiz_attempts_user_module on quiz_attempts (user_id, module_id);

create table if not exists completions (
  user_id     uuid not null references users(id) on delete cascade,
  module_id   text not null,
  best_score  int not null,
  passed_at   timestamptz not null default now(),
  primary key (user_id, module_id)
);

create table if not exists certificates (
  id           text primary key,                      -- e.g. TMD-7K3Q-9XPA-2M
  user_id      uuid not null references users(id) on delete cascade,
  course_id    text not null,
  course_title text not null,
  learner_name text not null,
  issued_at    timestamptz not null default now(),
  unique (user_id, course_id)
);

-- Module text edited in the admin area. When present (and published), it replaces the file in /content.
create table if not exists module_overrides (
  module_id   text primary key,
  source      text not null,
  updated_at  timestamptz not null default now(),
  updated_by  text not null
);
