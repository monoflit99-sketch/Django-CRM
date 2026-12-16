# Alder CRM starter

The free Cloudflare Worker serves the files in this directory. The full Django stack remains separate. This starter uses Supabase email/password authentication and a private workspace per user. Deal values use USD. The only key in the browser is a Supabase publishable key.

Run `python3 build.py > /tmp/alder.mjs` and deploy the resulting ES module as the alder-crm Worker. No runtime secrets or paid bindings are required. The deployed project already has schema.sql applied. Use that migration only on a fresh project. Changing projects also requires changing the API URL, publishable key, and Content Security Policy in build.py.

The production URL is https://ascendrixsolutions.com. Use this origin as the Supabase authentication Site URL and allowed signup redirect. Email confirmation is enabled. The browser stores the session in sessionStorage. Use Sign out to revoke the current session.

Public pages are generated from pages.py. The account entry points are /login, /signup and /app. The demo is in memory only. New installations also need support.sql. Review signed-in contact requests in Supabase Table Editor under alder_support. Match submitted_by to Authentication users for replies. No email notifications are sent.

Plan previews use USD in marketing.py. Annual previews multiply monthly amounts by ten. CRM deal values remain USD. No billing integration is enabled. Cloudflare routes ascendrixsolutions.com/* to alder-crm and the www Worker domain redirects to the root.

## Expanded workspace

Apply modules.sql after schema.sql for new installs. It changes only the permitted record types and statuses. Existing row ownership policies continue to apply. Each article's Published status is internal. Invoices are manually tracked, with no payment collection or automatic delivery. Company details are defined in company.py. Do not upload incorporation documents or personal information into this repository.

Brand vectors and raster exports are served by assets.py. Run bash export-brand.sh with Inkscape and ImageMagick to regenerate the PNG and ICO sizes. The 4096 px asset is a download only. Use /brand for downloads, /sitemap for navigation and /sitemap.xml for crawlers. Motion preferences apply to both the workspace and marketing pages.
