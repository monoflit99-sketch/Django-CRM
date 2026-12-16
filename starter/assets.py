from pathlib import Path
from base64 import b64encode
from icons import icon
import json

root = Path(__file__).parent
def attach(assets, host, pages):
    for file in (root/'brand').iterdir():
        if file.suffix not in ('.png','.ico','.svg'):
            continue
        url='/brand/'+file.name
        if file.suffix=='.svg':
            assets[url]=[file.read_text(),'image/svg+xml']
        else:
            assets[url]=[b64encode(file.read_bytes()).decode(),'image/png' if file.suffix=='.png' else 'image/x-icon',True]
    for name,path in {'favicon.svg':'alder.svg','favicon.ico':'brand/favicon.ico','apple-touch-icon.png':'brand/icon-180.png','favicon-16x16.png':'brand/icon-16.png','favicon-32x32.png':'brand/icon-32.png','logo.svg':'brand/logo-light.svg','logo.png':'brand/icon-512.png'}.items():
        assets['/'+name]=assets['/'+path]
    manifest=dict(name='Alder CRM',short_name='Alder',id='/',start_url='/app',scope='/',display='standalone',theme_color='#0c3e34',background_color='#fbfaf6',icons=[dict(src=f'/brand/icon-{n}.png',type='image/png',sizes=f'{n}x{n}') for n in (192,512)])
    assets['/site.webmanifest']=[json.dumps(manifest),'application/manifest+json']
    assets['/motion.css']=[(root/'motion.css').read_text(),'text/css']
    symbols=''.join(f'<template id="glyph-{k}">{icon(k)}</template>' for k in ['Today','Contacts','Leads','Accounts','Deals','Tasks','Tickets','Invoices','Articles'])
    tags = """<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" href="/favicon-32x32.png" sizes="32x32" type="image/png"><link rel="icon" href="/favicon.svg" type="image/svg+xml" sizes="any"><link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest"><link rel="stylesheet" href="/motion.css">"""
    preview=f"""<meta property="og:site_name" content="Alder CRM"><meta property="og:type" content="website"><meta property="og:image" content="{host}/brand/social.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Alder CRM — Every deal has a next step."><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{host}/brand/social.png">"""
    for path in [*pages,'/app','/login','/signup']:
        html=assets[path][0].replace('<link rel="icon" href="/alder.svg">','')
        html=html.replace('</head>',tags+(preview if path in pages else '')+'</head>')
        if path not in pages:
            html=html.replace('</body>',symbols+'</body>')
        assets[path]=[html,'text/html']
