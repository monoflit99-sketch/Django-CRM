"""Bundle the static starter into a single Cloudflare Worker."""
from pathlib import Path
import json
assets = {url: [(Path(__file__).parent / name).read_text(), mime] for url, name, mime in [
    ("/", "index.html", "text/html"), ("/style.css", "style.css", "text/css"),
    ("/app.js", "app.js", "text/javascript"), ("/alder.svg", "alder.svg", "image/svg+xml")]}
print("const files = " + json.dumps(assets) + ";")
print("""export default {fetch(request){
const path = new URL(request.url).pathname;
if(!Object.hasOwn(files,path)) return new Response('Not found',{status:404});
const [body,type]=files[path];
return new Response(request.method==='HEAD'?null:body,{headers:{
'Content-Type':type+'; charset=utf-8',
'Cache-Control':'no-store',
'Referrer-Policy':'no-referrer',
'X-Content-Type-Options':'nosniff',
'Content-Security-Policy':"default-src 'self'; connect-src https://dpsqrooujfgolpmqnetb.supabase.co; frame-ancestors 'none'; base-uri 'none'; form-action 'self'; object-src 'none'"
}});
}};""")
