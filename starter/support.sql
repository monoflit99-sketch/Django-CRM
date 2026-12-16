create table public.alder_support (
 id uuid primary key default gen_random_uuid(),
 submitted_by uuid default auth.uid() references auth.users on delete set null,
 category text not null check(category in ('Help','Privacy','Feedback')),
 message text not null check(length(trim(message)) between 5 and 2000),
 created_at timestamptz not null default now()
);
create index alder_support_user on public.alder_support(submitted_by);
alter table public.alder_support enable row level security;
revoke all on public.alder_support from anon,authenticated,public;
grant insert(category,message) on public.alder_support to authenticated;
create policy submit_own on public.alder_support for insert to authenticated with check(submitted_by=(select auth.uid()));
