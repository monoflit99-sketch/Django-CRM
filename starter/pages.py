from html import escape
from pathlib import Path

host = 'https://alder-crm.sharjeel-apps-79.workers.dev'
brand = '<a class="brand" href="/"><img src="/alder.svg" width="35" height="35" alt="">Alder CRM</a>'
cta = '<a class="btn start" href="/signup">Get started free <span>→</span></a>'
links = {'/features':'Features','/pricing':'Pricing','/about':'About','/help':'Help center','/contact':'Contact','/privacy':'Privacy','/terms':'Terms'}
products = [
 ('Contacts','Remember the details','Keep phone numbers, email addresses and notes together. Search a name before your next call to pick up where you left off.'),
 ('Leads','Know who to call next','Filter new, contacted and qualified leads. Add a date for the next conversation while it’s fresh.'),
 ('Deals','See what’s still in play','Enter each deal in taka. Open and proposal amounts count toward your pipeline until you mark them won or lost.'),
 ('Tasks','Follow through','Give each task a due date and a status. Mark it done to take it off your remaining task count.')]
faq = [
 ('What does Alder CRM cost?', 'The current Starter plan is free. There is no trial countdown, payment form or credit card requirement.'),
 ('Can I share a workspace?', 'Each login has its own private workspace. Team access, shared pipelines and role management are not available in this edition.'),
 ('How do I start?', 'Create an account, confirm your email, then sign in. Choose Contacts and select Add contact to save your first customer.'),
 ('What currency can I use?', 'Deal amounts and the open pipeline total use Bangladeshi taka (BDT).'),
 ('Does Alder send reminders?', 'Due dates appear on records. Check Tasks for upcoming work. Automatic reminders and email campaigns are not included.')]
def questions(items):
    return '<div class="questions">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items)+'</div>'
def intro(k,t,d):
    return f'<section class="intro"><small>{k}</small><h1>{t}</h1><p>{d}</p></section>'
def block(title,body):
    return f'<section class="section"><h2>{title}</h2>{body}</section>'
cards = '<div class="cards">'+''.join(f'<article id="{k.lower()}"><small>0{i} &nbsp; / &nbsp; {k}</small><h3>{t}</h3><p>{d}</p></article>' for i,(k,t,d) in enumerate(products,1))+'</div>'
demo = """<section id="demo" aria-label="Interactive demo">
<div class="window"><div class="bar"><b><img src="/alder.svg" width="24" height="24" alt=""> Alder CRM</b><span>Sample workspace</span><i>AK</i></div>
<div class="inside"><nav aria-label="Sample records">""" + ''.join(f'<button data-kind="{k}" aria-pressed="{str(k=="Deals").lower()}">{k}</button>' for k,*_ in products)+"""</nav>
<div class="desk"><div class="line"><h3 id="kind">Deals</h3><button id="reset">Reset demo</button></div>
<div class="metrics"><div>Open pipeline<strong id="total">৳1,80,000</strong></div><div>Active leads<strong id="active">2</strong></div><div>Tasks left<strong id="left">2</strong></div></div>
<div id="sample" aria-live="polite"></div><p class="tip">Try changing a status. Sample changes stay on this page.</p></div></div></div></section>"""
home = """<section class="hero"><small><i></i> Personal CRM for independent sellers</small>
<h1>Every conversation<br>has a <em>next step.</em></h1>
<p>Track leads, manage deals and remember who to call next.<br>One private workspace, free to start.</p>
<div class="actions">"""+cta+"""<a href="#demo" class="btn light">Try the demo ↓</a></div></section>"""
plan = """<div class="plan"><div><small>Starter</small><h2>৳0 <span>/ month</span></h2><p>One private workspace per account.</p>"""+cta+"""</div><ul><li>Contacts and customer notes</li><li>Lead tracking and status filters</li><li>Deal values and pipeline totals in BDT</li><li>Tasks and due dates</li><li>Search across each record type</li></ul></div>"""
pages = {
 '/':('Personal sales workspace','Manage contacts, leads, deals and tasks in a free personal CRM with a sales pipeline in Bangladeshi taka.',home+demo+block('From first call to closed deal',cards)+block('Questions, answered',questions(faq[:3]))),
 '/features':('Features','Explore the four tools in your Alder CRM workspace.',intro('Features','The work behind <em>every sale.</em>','Switch tabs and change statuses in the sample workspace below. No account needed.')+demo+block('Inside your workspace',cards)),
 '/pricing':('Pricing','A free personal CRM with no card required.',intro('Pricing','Start at <em>৳0.</em>','One free plan. No card required. No trial deadline.')+plan+block('Pricing questions',questions(faq))),
 '/about':('About','Why we built Alder CRM for independent sellers.',intro('About Alder','A clearer way to <em>follow up.</em>','Alder is for people who handle the entire sale, from the first message to the final handover.')+block('Built for a working day',"""<div class="copy"><p>A buyer calls about a wholesale order. You save their number, note the quantity and set a date to send a quote. A week later, you can find the conversation by searching the company name.</p><p>That’s the routine Alder is designed around. The current web edition focuses on individual sellers, with deal values in Bangladeshi taka and a private workspace for each account.</p><a href="/features">Explore the features →</a></div>""")),
 '/help':('Help center','Get help with sign-in, records and sales totals.',intro('Help center','How can we <em>help?</em>','Find answers about your account and daily sales work.')+questions(faq[2:3]+[('Where is my confirmation email?','Check your spam folder and make sure you entered the right address. If you already confirmed, return to Sign in. Email delivery depends on the authentication provider.'),('Why did I get signed out?', 'Your session is stored in this browser tab. After closing it, open Sign in and use your email and password again.'),('How do I edit or remove a record?', 'Choose its tab, search for the record and open it. Save your edits or select Delete and confirm. Deletion is permanent.'),('How is my open pipeline calculated?', 'Alder adds amounts for Open and Proposal deals. Won and Lost deals remain in your records but leave the open total.')]+faq[1:2]+faq[4:])+ '<p class="center"><a href="/contact">Contact support →</a></p>'),
 '/contact':('Contact','Send a private question, feedback or privacy request.',intro('Contact','Get in <em>touch.</em>','Send a private message from your account. For sign-in guidance, visit the <a href="/help">help center</a>.')+"""<section class="copy" id="contact"><div id="gate"><p>Sign in to submit a request linked to your account.</p><a class="btn" href="/login?next=contact">Sign in to contact us →</a></div>
<form hidden><label>Topic<select name="category"><option>Help</option><option>Privacy</option><option>Feedback</option></select></label><label>Message<textarea name="message" minlength="5" maxlength="2000" rows="5" required></textarea></label><p>Leave out passwords, payment details and customer information.</p><button class="btn">Send message →</button></form><p role="status"></p></section>"""),
 '/privacy':('Privacy','How the starter web app handles account and customer data.',intro('Privacy','Your data in Alder','This notice covers the current Alder CRM web app.')+"""<div class="copy"><h3>Account and records</h3><p>Supabase handles email and password authentication and stores your contacts, leads, deals, tasks and notes. Access rules limit each account to its own CRM records. Authorized project administrators can access the database.</p><h3>Hosting and sessions</h3><p>Cloudflare serves this site. Cloudflare and Supabase process technical request information such as IP addresses. Your browser stores sign-in tokens in session storage. Sign out on shared devices. This edition uses no advertising trackers.</p><h3>Deletion and support</h3><p>Records stay in the workspace until deleted. Provider backups may retain copies. Support messages are stored separately for review and may remain after account deletion. For an account deletion or data request, select Privacy on the <a href="/contact">contact page</a>.</p></div>"""),
 '/terms':('Terms','Terms of use for Alder CRM Starter.',intro('Terms','Using Alder CRM','These terms cover the free personal workspace.')+"""<div class="copy"><h3>Your account</h3><p>Use an email address you control. Keep your credentials private and use Alder only for lawful business activities. Do not interfere with the service or attempt to access another account.</p><h3>Your records</h3><p>You retain your rights to your content. Only enter information you have permission to process. Keep independent copies of essential records. Avoid storing passwords, payment credentials or sensitive personal documents.</p><h3>Service availability</h3><p>The current edition is free and has no guaranteed uptime. Features and availability may change. You can stop using Alder at any time. Send questions or account requests through <a href="/contact">Contact</a>.</p></div>"""),
 '/404':('Page not found','This address is unavailable.',intro('404','Page not found','<a href="/">Return to Alder CRM →</a>'))}
def render(path):
    title,desc,body=pages[path]
    def nav(n):
        return ''.join('<a href="'+u+'"'+(' aria-current="page"' if path==u else '')+'>'+label+'</a>' for u,label in list(links.items())[:n])
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} | Alder CRM</title>
<meta name="description" content="{escape(desc)}"><link rel="canonical" href="{host}{path}"><meta property="og:title" content="{title} | Alder CRM"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{host}{path}"><meta name="theme-color" content="#faf9f3"><link rel="icon" href="/alder.svg"><link rel="stylesheet" href="/site.css"><script defer src="/site.js"></script></head>
<body><header>{brand}<nav id="menu">{nav(4)}</nav><div><a class="login" href="/login">Sign in</a>{cta}<button id="toggle" aria-label="Menu" aria-controls="menu" aria-expanded="false">☰</button></div></header>
<main>{body}</main><footer><div>{brand}<nav>{nav(7)}</nav><span>© Alder CRM</span></div></footer></body></html>"""
