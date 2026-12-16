from icons import icon
from html import escape
from company import footer
from guides import extend, modules, grid

host = 'https://ascendrixsolutions.com'
brand = '<a class="brand" href="/"><img src="/alder.svg" width="35" height="35" alt="">Alder CRM</a>'
cta = '<a class="btn start" href="/signup">Get started free <span>→</span></a>'
links = {'/features':'Features','/industries':'Industries','/pricing':'Pricing','/docs':'Docs','/journal':'Journal','/help':'Support','/contact':'Contact','/privacy':'Privacy','/terms':'Terms'}
products = [
 ('Contacts','Remember the details','Keep phone numbers, email addresses and notes together. Search a name before your next call to pick up where you left off.'),
 ('Leads','Know who to call next','Filter new, contacted and qualified leads. Add a date for the next conversation while it’s fresh.'),
 ('Deals','See what’s still in play','Enter each deal in US dollars. Open and proposal amounts count toward your pipeline until you mark them won or lost.'),
 ('Tasks','Follow through','Give each task a due date and a status. Mark it done to take it off your remaining task count.')]
faq = [
 ('What does Alder CRM cost?', 'The current Starter plan is free. There is no trial countdown, payment form or credit card requirement.'),
 ('Can I share a workspace?', 'Each login has its own private workspace. Team access, shared pipelines and role management are not available in this edition.'),
 ('How do I start?', 'Create an account, confirm your email, then sign in. Choose Contacts and select Add contact to save your first customer.'),
 ('Which currency does Alder use?', 'Plans, deals, invoices and pipeline totals all use US dollars (USD).'),
 ('Does Alder send reminders?', 'Due dates appear on records. Check Tasks for upcoming work. Automatic reminders and email campaigns are not included.')]
def questions(items):
    return '<div class="questions">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items)+'</div>'
def intro(k,t,d):
    return f'<section class="intro"><small>{k}</small><h1>{t}</h1><p>{d}</p></section>'
def block(title,body):
    return f'<section class="section"><h2>{title}</h2>{body}</section>'
cards = '<div class="cards">'+''.join(f'<article id="{k.lower()}"><small>0{i} &nbsp; / &nbsp; {k}</small><h3>{t}</h3><p>{d}</p></article>' for i,(k,t,d) in enumerate(products,1))+'</div>'
demo = """<section id="demo" aria-label="Interactive demo">
<div class="window"><div class="bar"><b><img src="/alder.svg" width="24" height="24" alt=""> Alder CRM</b><span>Interactive preview</span><i>AK</i></div>
<div class="inside"><nav aria-label="Sample records">""" + ''.join(f'<button data-kind="{k}" aria-pressed="{str(k=="Deals").lower()}">{icon(k)}{k}</button>' for k,*_ in modules)+"""</nav>
<div class="desk"><div class="line"><h3 id="kind">Deals</h3><button id="reset">Reset demo</button></div>
<div class="metrics"><div>Open pipeline<strong id="total">$18,000</strong></div><div>Active leads<strong id="active">2</strong></div><div>Tasks left<strong id="left">2</strong></div></div>
<div id="sample" aria-live="polite"></div><p class="tip">Change a deal to Won to see the open total update. Sample changes stay on this page.</p></div></div></div></section>"""
from marketing import landing, pricing, compare, billing, closing
pages = {
 '/':('Personal sales workspace','Manage contacts, leads, deals and tasks in a free personal CRM with a sales pipeline in US dollars.',landing(cta,demo,grid([("/features/"+k.lower(),k,title,d) for k,title,d,*_ in modules]),block,questions,faq)),
 '/features':('Features','Explore the four tools in your Alder CRM workspace.',intro('Features','The work behind <em>every sale.</em>','Switch tabs and change statuses in the sample workspace below. No account needed.')+demo+block('Inside your workspace',cards)),
 '/pricing':('Pricing','Compare Starter with proposed Pro, Team and Business plans in USD.',intro('Pricing','Start at <em>$0.</em>','Use Starter today and explore what’s planned for growing teams.')+pricing(cta)+block('<span id="compare">Compare plans</span>',compare())+block('Pricing questions',questions(billing+faq[:2]))+closing(cta)),
 '/about':('About','Why we built Alder CRM for independent sellers.',intro('About Alder','A clearer way to <em>follow up.</em>','Alder is for people who handle the entire sale, from the first message to the final handover.')+block('Built for a working day',"""<div class="copy"><p>A buyer calls about a wholesale order. You save their number, note the quantity and set a date to send a quote. A week later, you can find the conversation by searching the company name.</p><p>That’s the routine Alder is designed around. The current web edition focuses on individual sellers, with deal values in US dollars and a private workspace for each account.</p><a href="/features">Explore the features →</a></div>""")),
 '/help':('Help center','Get help with sign-in, records and sales totals.',intro('Help center','How can we <em>help?</em>','Find answers about your account and daily sales work.')+questions(faq[2:3]+[('Where is my confirmation email?','Check your spam folder and make sure you entered the right address. If you already confirmed, return to Sign in. Email delivery depends on the authentication provider.'),('Why did I get signed out?', 'Your session is stored in this browser tab. After closing it, open Sign in and use your email and password again.'),('How do I edit or remove a record?', 'Choose its tab, search for the record and open it. Save your edits or select Delete and confirm. Deletion is permanent.'),('How is my open pipeline calculated?', 'Alder adds amounts for Open and Proposal deals. Won and Lost deals remain in your records but leave the open total.')]+faq[1:2]+faq[4:])+ '<p class="center"><a href="/contact">Contact support →</a></p>'),
 '/contact':('Contact','Send a private question, feedback or privacy request.',intro('Contact','Get in <em>touch.</em>','Send a private message from your account. For sign-in guidance, visit the <a href="/help">help center</a>.')+"""<section class="copy" id="contact"><div id="gate"><p>Sign in to submit a request linked to your account.</p><a class="btn" href="/login?next=contact">Sign in to contact us →</a></div>
<form hidden><label>Topic<select name="category"><option>Help</option><option>Privacy</option><option>Feedback</option></select></label><label>Message<textarea name="message" minlength="5" maxlength="2000" rows="5" required></textarea></label><p>Leave out passwords, payment details and customer information.</p><button class="btn">Send message →</button></form><p role="status"></p></section>"""),
 '/privacy':('Privacy','How the starter web app handles account and customer data.',intro('Privacy','Your data in Alder','This notice covers the current Alder CRM web app.')+"""<div class="copy"><h3>Account and records</h3><p>Supabase handles email and password authentication and stores your contacts, leads, accounts, deals, tasks, tickets, invoice records, articles and notes. Access rules limit each account to its own CRM records. Authorized project administrators can access the database.</p><h3>Hosting and sessions</h3><p>Cloudflare serves this site. Cloudflare and Supabase process technical request information such as IP addresses. Your browser stores sign-in tokens in session storage. Sign out on shared devices. This edition uses no advertising trackers.</p><h3>Deletion and support</h3><p>Records stay in the workspace until deleted. Provider backups may retain copies. Support messages are stored separately for review and may remain after account deletion. For an account deletion or data request, select Privacy on the <a href="/contact">contact page</a>.</p></div>"""),
 '/terms':('Terms','Terms of use for Alder CRM Starter.',intro('Terms','Using Alder CRM','These terms cover the free personal workspace.')+"""<div class="copy"><h3>Your account</h3><p>Use an email address you control. Keep your credentials private and use Alder only for lawful business activities. Do not interfere with the service or attempt to access another account.</p><h3>Your records</h3><p>You retain your rights to your content. Only enter information you have permission to process. Keep independent copies of essential records. Avoid storing passwords, payment credentials or sensitive personal documents.</p><h3>Service availability</h3><p>The current edition is free and has no guaranteed uptime. Features and availability may change. You can stop using Alder at any time. Send questions or account requests through <a href="/contact">Contact</a>.</p></div>"""),
 '/404':('Page not found','This address is unavailable.',intro('404','Page not found','<a href="/">Return to Alder CRM →</a>'))}
extend(pages,intro,cta,demo)

pages['/brand']=('Brand assets','Download the Alder CRM logo, wordmarks and app icons.',intro('Brand assets','Alder CRM artwork','Choose a scalable vector for print or a high-resolution PNG for screens.')+
    '<div class="brandkit">'+''.join(f'<a href="{url}" download><img src="{preview}" alt="Alder CRM {label}"><b>{label} ↓</b></a>' for url,preview,label in [
    ('/logo.svg','/logo.svg','Wordmark on light · SVG'),('/brand/logo-dark.svg','/brand/logo-dark.svg','Wordmark on dark · SVG'),
    ('/alder.svg','/alder.svg','Vector mark · SVG'),('/brand/icon-4096.png','/logo.png','4K mark · 4096 × 4096 PNG'),
    ('/brand/social.png','/brand/social.png','Social preview · 1200 × 630 PNG'),('/favicon.ico','/favicon.svg','Browser icons · ICO')])+'</div>')
pages['/sitemap']=('Site map','Explore every public Alder CRM page.',intro('Site map','Find your way around Alder.','<a href="/sitemap.xml">XML sitemap</a>')+
    '<div class="directory">'+''.join(f'<a href="{url}"><b>{escape(title)} →</b></a>' for url,(title,*_) in pages.items() if url!='/404')+'</div>')

def render(path):
    title,desc,body=pages[path]
    def nav(n):
        return ''.join('<a href="'+u+'"'+(' aria-current="page"' if path==u else '')+'>'+label+'</a>' for u,label in list(links.items())[:n])
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} | Alder CRM</title>
<meta name="description" content="{escape(desc)}"><link rel="canonical" href="{host}{path}"><meta property="og:title" content="{title} | Alder CRM"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{host}{path}"><meta name="theme-color" content="#faf9f3"><link rel="icon" href="/alder.svg"><link rel="stylesheet" href="/site.css"><script defer src="/site.js"></script></head>
<body id="top"><a class="skip" href="#main">Skip to content</a><header>{brand}<nav id="menu">{nav(6)}</nav><div><a class="login" href="/login">Sign in</a>{cta}<button id="toggle" aria-label="Menu" aria-controls="menu" aria-expanded="false">☰</button></div></header>
<main id="main">{body}</main>{footer(brand)}</body></html>"""
