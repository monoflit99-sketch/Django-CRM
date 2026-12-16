"""Public content shared between the home and pricing routes."""
from html import escape

# Draft pricing only. These values never grant access or initiate checkout.
plans = [
    ('Starter', 0, 'For your own sales desk', 'One private workspace', 'Lead and deal tracking', 'Tasks and stage boards', 'Accounts and support tickets', 'Invoice tracking and articles'),
    ('Pro', 5, 'For busy solo sellers', 'Everything in Starter', 'Scheduled reminders', 'CSV import and export', 'Custom sales stages'),
    ('Team', 15, 'For up to 5 people', 'Everything in Pro', 'Shared pipeline', 'Lead assignment', 'Team activity history'),
    ('Business', 39, 'For up to 15 people', 'Everything in Team', 'Role permissions', 'Sales forecasts', 'Priority support'),
]

def pricing(cta):
    result = """<section class="tiers" id="plans" aria-label="Pricing options">
    <div class="cycle" role="group" aria-label="Price period"><button data-period="month" aria-pressed="true">Monthly</button><button data-period="year" aria-pressed="false">Yearly · save 2 months</button></div>
    <p class="fine">Starter is available now. Paid plans, features and discounts are proposals only.</p>
    <div class="offers" aria-live="polite">"""
    for name, price, audience, *perks in plans:
        label = 'Planned' if price else 'Available now'
        action = f'<a class="btn" href="/contact?plan={name}">Ask about {name} →</a>' if price else cta
        result += f"""<article><small>{label}</small><h3>{name}</h3><p>{audience}</p>
        <div class="cost" data-month="${price:,}" data-year="${price*10:,}">${price:,}</div>
        <span class="period">USD / month</span>{action}
        <ul>{''.join(f'<li>{item}</li>' for item in perks)}</ul></article>"""
    return result+"""</div><p class="fine">All plan prices are in USD per workspace. No card required. Paid plans cannot be purchased yet.</p></section>"""

def compare():
    rows = [('People included','1','1','5','15'),('Contacts, leads, deals and tasks','Yes','Yes','Yes','Yes'),('Boards, tickets and invoice tracking','Yes','Yes','Yes','Yes'),('Scheduled reminders and CSV tools','—','Yes','Yes','Yes'),('Shared pipeline and assignments','—','—','Yes','Yes'),('Roles and forecasts','—','—','—','Yes')]
    return '<div class="matrix" tabindex="0" role="region" aria-label="Plan comparison"><table><caption>Only Starter is live. Other columns show planned features.</caption><thead><tr><th>Feature</th>'+''.join(f'<th>{p[0]}</th>' for p in plans)+'</tr></thead><tbody>'+''.join('<tr><th scope="row">'+r[0]+'</th>'+''.join(f'<td>{x}</td>' for x in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'

billing = [
    ('Can I buy a paid plan today?', 'No. Pro, Team and Business are previews. Asking about a plan sends a support request and creates no subscription.'),
    ('How would yearly pricing work?', 'The proposed annual total equals ten monthly payments for twelve months of access. Switch to Yearly to see the full amount for each workspace.'),
    ('Will Starter renew or charge me?', 'Starter has no payment details, recurring fees or automatic upgrade. There are currently no paid orders to cancel or refund.'),
]

def closing(cta):
    return '<section class="closing"><small>Start with one customer</small><h2>Who will you call <em>next?</em></h2>'+cta+'<p>Free personal workspace · No card required</p></section>'

def landing(cta,demo,cards,block,questions,faq):
    hero = """<section class="lead"><div class="pitch"><small>Personal CRM for independent sellers</small>
    <h1>Every deal has<br>a <em>next step.</em></h1>
    <p>Track opportunities, answer customer requests and follow unpaid invoices from one private sales desk.</p>
    <div class="actions">"""+cta+"""<a class="btn light" href="#demo">Try the demo ↓</a></div>
    <p class="quiet">Free to use · No credit card needed</p></div>
    <div class="scene" aria-label="Illustrated example of a wholesale deal">
    <div class="sun"></div><div class="hill back"></div><div class="hill front"></div>
    <div class="ticket"><div class="line"><span class="avatar">NH</span><div><b>Nadia Hasan</b><p>Linen House</p></div><span class="pill">Proposal</span></div>
    <hr><p>Summer collection</p><strong>৳1,20,000</strong>
    <div class="steps"><i></i><i></i><i></i></div><div class="line stages"><span>Open</span><b>Proposal</b><span>Won</span></div></div>
    <div class="note"><b>Next task</b><p>Confirm sizes with Nadia</p><span>Due Friday</span></div>
    <span class="example">Sample deal</span></div></section>"""
    stories = [
      ('Wholesale','From sample to order','A retailer asks for 80 pieces in three sizes.','Save the buyer’s preferred colours in Contacts.','Enter the quoted value as a Proposal deal.','Set a task to confirm quantities before cutting.'),
      ('Creative services','From brief to booking','A couple asks about a wedding photography package.','Record the event date and venue in your lead notes.','Add a deal for the package you quoted.','Set a date to check availability and follow up.'),
      ('Consulting','From introduction to project','A referral leads to a discovery call.','Keep the decision maker’s details in Contacts.','Mark the lead Qualified when the scope is clear.','Track the proposal value until the contract is signed.')]
    tabs = ''.join(f'<button data-story="{i}" aria-pressed="{str(i==0).lower()}">{s[0]}</button>' for i,s in enumerate(stories))
    panels = ''.join(f'<article {"hidden" if i else ""}><div><small>Example 0{i+1}</small><h3>{s[1]}</h3><p>{s[2]}</p></div><ol>'+''.join(f'<li>{escape(t)}</li>' for t in s[3:])+'</ol></article>' for i,s in enumerate(stories))
    use = '<section class="stories"><small>Sales in practice</small><h2>What are you selling?</h2><div class="switches">'+tabs+'</div><div class="panels" aria-live="polite">'+panels+'</div><a class="browse" href="/industries">Explore all workflows →</a></section>'
    tour = """<section class="tour"><small>Interactive tour</small><h2>See a deal change the total.</h2><p>Mark Summer collection as Won. Watch ৳1,20,000 leave the open pipeline.</p></section>"""
    calc = """<section class="estimate"><div><small>Pipeline calculator</small><h2>How much is still on the table?</h2><p>Enter the combined value of deals in each stage. Alder counts open deals and proposals, leaving completed sales out of the total.</p><p class="quiet">Try your numbers here. They stay in this tab.</p></div>
    <div class="numbers"><label>Open deals (৳)<input id="openValue" type="number" inputmode="decimal" min="0" max="999999999999" step="0.01" value="60000"></label><label>Proposals (৳)<input id="proposalValue" type="number" inputmode="decimal" min="0" max="999999999999" step="0.01" value="120000"></label>
    <div class="meter"><progress value="1" max="3" aria-label="Open deals as a share of the pipeline"></progress></div>
    <p>Open pipeline</p><output for="openValue proposalValue">৳1,80,000</output></div></section>"""
    privacy = """<section class="safety"><div><small>Private by design</small><h2>Your customer list is yours.</h2></div>
    <div><h3>Separate workspaces</h3><p>Each account sees its own CRM records. Your sample demo never touches customer data.</p>
    <h3>Control over your records</h3><p>Edit or delete your entries directly. For account requests, send a private message from the contact page.</p>
    <a href="/privacy">Read the privacy notice →</a></div></section>"""
    return (hero+'<div class="facts"><span><b>$0</b> Starter</span><span><b>8</b> workspace tools</span><span><b>1</b> private account</span><span><b>0</b> cards required</span></div>'+demo+block('Eight tools. One workspace.',cards)+use+calc+privacy+
        block('Start free. Plan ahead.',pricing(cta))+'<p class="center"><a href="/pricing#compare">Compare all features →</a></p>'+
        block('Common questions',questions(faq+[billing[0]]))+closing(cta))
