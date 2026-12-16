alter table public.alder_records
 drop constraint alder_records_kind_check,
 drop constraint alder_records_check,
 add constraint alder_kind_status check (
 (kind='Contacts' and status in ('Active','Inactive')) or
 (kind='Leads' and status in ('New','Contacted','Qualified','Lost')) or
 (kind='Accounts' and status in ('Prospect','Customer','Partner','Inactive')) or
 (kind='Deals' and status in ('Open','Proposal','Won','Lost')) or
 (kind='Tasks' and status in ('To do','In progress','Done')) or
 (kind='Tickets' and status in ('Open','In progress','Waiting','Resolved')) or
 (kind='Invoices' and status in ('Draft','Sent','Paid','Void')) or
 (kind='Articles' and status in ('Draft','Published','Archived'))
 );
