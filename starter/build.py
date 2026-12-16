"""Bundle the static starter into a single Cloudflare Worker."""
from pathlib import Path
import json
assets = {url: [(Path(__file__).parent / name).read_text(), mime] for url, name, mime in [
    ("/app", "index.html", "text/html"), ("/style.css", "style.css", "text/css"),
    ("/app.js", "app.js", "text/javascript"), ("/alder.svg", "alder.svg", "image/svg+xml")]}
from pages import pages, render, host
from company import compact
assets["/app"][0] = assets["/app"][0].replace("</body>",compact+"</body>")
for route in pages:
    assets[route] = [render(route), "text/html"]
for route in ("/login","/signup"):
    assets[route] = assets["/app"]
assets["/site.js"] = [Path(__file__).with_name("site.js").read_text(),"text/javascript"]
assets["/site.css"] = [Path(__file__).with_name("site.css").read_text(),"text/css"]
assets["/robots.txt"] = ["User-agent: *\nAllow: /\nSitemap: "+host+"/sitemap.xml", "text/plain"]
assets["/sitemap.xml"] = ['<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+ "".join(f"<url><loc>{host}{p}</loc></url>" for p in pages if p!="/404")+"</urlset>", "application/xml"]
from assets import attach
attach(assets,host,pages)
print("const files = " + json.dumps(assets) + ";")
print("""export default {fetch(request){
const url=new URL(request.url);
if(url.hostname==='www.ascendrixsolutions.com' || url.protocol==='http:'){
  return Response.redirect('https://ascendrixsolutions.com'+url.pathname+url.search,308);
}
let path=url.pathname;
if(path.length>1 && path.endsWith('/')) path=path.slice(0,-1);
if(!Object.hasOwn(files,path)) path='/404';
const [body,type,binary]=files[path];
const payload=request.method==='HEAD'?null:binary?Uint8Array.from(atob(body),c=>c.charCodeAt(0)):body;
return new Response(payload,{status:path==='/404'?404:200,headers:{
'Content-Type':binary?type:type+'; charset=utf-8',
'Cache-Control':type.startsWith('image/')?'public, max-age=3600':'no-store',
'Referrer-Policy':'no-referrer',
'X-Content-Type-Options':'nosniff',
'Content-Security-Policy':"default-src 'self'; connect-src https://dpsqrooujfgolpmqnetb.supabase.co; frame-ancestors 'none'; base-uri 'none'; form-action 'self'; object-src 'none'"
}});
}};""")
