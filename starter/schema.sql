grant usage on schema public to authenticated;
create table public.alder_records (
 id uuid primary key default gen_random_uuid(),
 owner_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
 kind text not null check(kind in ('Contacts','Leads','Deals','Tasks')),
 name text not null check(length(trim(name)) between 1 and 160),
 company text not null default '' check(length(company)<=160),
 email text not null default '' check(length(email)<=254),
 phone text not null default '' check(length(phone)<=50),
 status text not null check (
 (kind='Contacts' and status in ('Active','Inactive')) or
 (kind='Leads' and status in ('New','Contacted','Qualified','Lost')) or
 (kind='Deals' and status in ('Open','Proposal','Won','Lost')) or
 (kind='Tasks' and status in ('To do','In progress','Done'))),
 amount numeric(14,2) not null default 0 check(amount>=0),
 due date, notes text not null default '' check(length(notes)<=4000),
 created_at timestamptz not null default now()
);
create index alder_owner_time on public.alder_records(owner_id,created_at desc);
alter table public.alder_records enable row level security;
revoke all on public.alder_records from public,anon,authenticated;
grant select,delete on public.alder_records to authenticated;
grant insert(kind,name,company,email,phone,status,amount,due,notes), update(name,company,email,phone,status,amount,due,notes) on public.alder_records to authenticated;
create policy private_workspace on public.alder_records for all to authenticated
 using (owner_id=(select auth.uid())) with check(owner_id=(select auth.uid()));
