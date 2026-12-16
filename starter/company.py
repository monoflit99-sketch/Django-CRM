name = 'ASCENDRIX SOLUTIONS LTD'
number = '17602840'
office = 'Office 2231, 60 Tottenham Court Road, Fitzrovia, London, W1T 2EW, United Kingdom'
registry = 'https://find-and-update.company-information.service.gov.uk/company/' + number
registration = f'Registered in England and Wales · Company number <a href="{registry}">{number}</a>'
identity = f"""<section class="identity"><div><small>Company information</small>
<h2>{name}</h2><p>{registration}</p><p>Private company limited by shares · Incorporated 25 November 2026</p></div>
<address><b>Registered office</b><br>{office}</address></section>"""
compact = f"""<footer class="compact"><a href="/company">{name}</a> · {registration}
<address>Registered office · {office}</address><a href="/terms">Terms</a> · <a href="/privacy">Privacy</a> · <a href="/contact">Contact</a></footer>"""
def footer(brand):
    return f"""<footer class="end"><section>{brand}
    <nav aria-label="Product"><b>Product</b><a href="/features">Features</a><a href="/industries">Industries</a><a href="/pricing">Pricing</a><a href="/login">Sign in</a></nav>
    <nav aria-label="Resources"><b>Resources</b><a href="/docs">Documentation</a><a href="/journal">Journal</a><a href="/help">Help center</a><a href="/contact">Support</a></nav>
    <nav aria-label="Company"><b>Company</b><a href="/about">About Alder</a><a href="/company">Company details</a><a href="/brand">Brand assets</a><a href="/privacy">Privacy notice</a><a href="/terms">Terms of use</a><a href="/billing">Billing &amp; cancellations</a></nav>
    </section><section class="registered"><p>© 2026 {name}<br>{registration}</p><address>Registered office<br>{office}</address><a href="#top">Back to top ↑</a><a href="/sitemap">Site map</a></section></footer>"""
