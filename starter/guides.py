from icons import icon
from company import name, office, identity

modules = [
('Contacts','Keep the conversation in context','Store phone numbers, addresses and preferences in one searchable record.','Add the person’s name, company, phone and email.','Use notes for preferences or a summary of your last call.','Filter by Active or Inactive before your next outreach.'),
('Leads','Qualify the next enquiry','Move each opportunity from a first question to a qualified lead.','Save the enquiry as New and give it a follow-up date.','Choose Contacted when you have made the first call.','When the budget and timing are clear, mark it Qualified and create a deal.'),
('Accounts','Group your business relationships','Keep a directory of customers, prospects and partners.','Use the business name as the account name.','Add your main contact and a phone number.','Use the same business name on deals to find them by search.'),
('Deals','See the value of open work','Switch between a list and a stage board. Each column shows its combined deal value.','Add an amount in USD and an expected closing date.','Move the card to Proposal when you share a quote.','Choose Won or Lost to remove the deal from the open total.'),
('Tasks','Make the next step explicit','Give each follow-up a deadline and check the Today view for overdue items.','Name the action and enter its due date.','Move it into In progress while you work.','Mark it Done to clear it from Today.'),
('Tickets','Follow a request to resolution','Keep customer questions separate from sales tasks.','Enter a subject and customer details.','Record the latest conversation in notes and mark Waiting when you need a reply.','Select Resolved after the issue is settled. This is a private tracker with no outbound email.'),
('Invoices','Track outstanding invoices','Record an invoice reference, customer, amount and due date.','Create a Draft using the number on your own invoice.','After sending the invoice separately, choose Sent to include its value in receivables.','Mark it Paid after you receive funds. Alder does not collect payments.'),
('Articles','Build a private knowledge base','Save reusable answers, internal checklists and product notes.','Enter a descriptive title and write the answer in Notes.','Mark reviewed articles Published to distinguish them from drafts. They stay private.','Search for a phrase or archive outdated answers.')]
industries = [
('wholesale','Wholesale','From sample to repeat order','Record the retailer and their size preferences.','Create a proposal for the order and a task to confirm stock.','After delivery, track the invoice and any return requests.'),
('creative','Creative services','From brief to booking','Capture the event date, venue and package in lead notes.','Keep the quote in Deals and assign a date to the booking call.','Use Tasks for delivery and Tickets for revision requests.'),
('consulting','Consulting','From discovery to renewal','Create an account for the client and save the decision maker as a contact.','Add a proposal with a closing date and a task to review scope.','Track payment separately and keep your handover checklist in Articles.'),
('software','Software services','From pilot to support','Record a pilot opportunity with an agreed review date.','Save implementation steps in a private article.','Use the ticket board to track outstanding issues and next replies.')]
def grid(items):
    return '<section class="directory">'+''.join(f'<a href="{url}">{icon(label)}<small>{label} <span>→</span></small><h3>{title}</h3><p>{summary}</p></a>' for url,label,title,summary in items)+'</section>'
def steps(lines):
    return '<ol class="guide">'+''.join(f'<li>{t}</li>' for t in lines)+'</ol>'
def extend(pages,intro,cta,demo):
    def add(path,k,t,d,body):
        pages[path]=(k,d,intro(k,t,d)+body+'<div class="actions">'+cta+'<a class="btn light" href="/docs">Browse guides →</a></div>')
    for k,title,desc,*tips in modules:
        add('/features/'+k.lower(),k,title,desc,steps(tips)+(demo if k in ('Deals','Contacts','Tasks','Leads') else ''))
    catalog=grid([('/features/'+k.lower(),k,title,d) for k,title,d,*_ in modules])
    add('/features','Features','One desk for the whole sale.','Explore the eight tools in your personal workspace. Select a guide to see how each one works.',catalog+demo)
    for slug,k,title,*tips in industries:
        add('/industries/'+slug,k,title,'A sample workflow using the tools in Starter.',steps(tips)+'<p class="center"><a href="/industries">All industries →</a></p>')
    add('/industries','Industries','Start with your kind of work.','See how a single workspace fits four different sales routines.',grid([('/industries/'+s,k,t,d) for s,k,t,d,*_ in industries]))
    add('/docs','Documentation','Your first day with Alder.','Start with a contact, then use the guides below to build your workflow.',steps(['Create an account and confirm your email. Sign in to open your workspace.','Choose Contacts and add your first customer. Save a task with today’s date.','Open Today to see what needs attention. Use Board to move work between stages.'])+catalog)
    stories=[('weekly-review','Sales routine','A ten-minute pipeline review','Open the Deals board and read the proposals column from top to bottom. Which buyer is waiting for you?', 'For each open quote, record the next action and a realistic closing date. If a buyer has declined, mark the deal Lost so it stops inflating the total.', 'Finish with Today. Complete short replies first and set a task for any quote that needs more work.'),
    ('handover','Customer care','Turn a recurring question into a useful answer','Look at the last few tickets you resolved. Choose one question that has come up twice.', 'Write the answer in Articles using the words your customers use. Include one concrete example and leave out personal details.', 'Search for the question before the next reply. If the steps no longer work, move the article back to Draft.')]
    for slug,k,title,*body in stories:
        add('/journal/'+slug,k,title,body[0],'<div class="copy">'+''.join(f'<p>{p}</p>' for p in body[1:])+'</div>')
    add('/journal','Journal','Notes from the sales desk.','Short, practical guides to running a personal sales operation.',grid([('/journal/'+s,k,t,d) for s,k,t,d,*_ in stories]))
    pages['/company']=('Company information','Alder CRM operator and registered office.',intro('Company','Who operates Alder CRM?',f'Alder CRM is operated by {name}.')+identity+'<div class="copy"><h3>Business activity</h3><p>Other information technology service activities (SIC 62090).</p><p>Use <a href="/contact">Support</a> for product questions. For correspondence by post, address your letter to the company at the registered office above.</p></div>')
    pages['/billing']=('Billing and cancellations','Free access, plan previews and account closure.',intro('Billing','Payments and cancellations','Starter is free. No card details are collected.')+'<div class="copy"><h3>Plan previews</h3><p>USD prices on the pricing page illustrate possible future plans. An enquiry does not start a subscription or create a payment obligation.</p><h3>Cancellations and refunds</h3><p>There is no paid subscription to cancel or payment to refund. You can stop using Starter at any time. To request account deletion, choose Privacy on the <a href="/contact">contact form</a> or write to the registered office.</p><h3>Invoices in your workspace</h3><p>Invoice records track your own business activity. Changing their status does not transfer money.</p></div>')
    for p in ['/terms','/privacy','/billing','/contact','/about']:
        title,d,body=pages[p]
        if p in ['/terms','/privacy']:
            body=body.replace('<div class="copy">',f'<div class="copy"><h3>Service operator</h3><p>{name} operates Alder CRM. You can write to the registered office below or <a href="/contact">send a private request</a>.</p>',1)
        pages[p]=(title,d,body+identity)
