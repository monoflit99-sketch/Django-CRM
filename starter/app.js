const base='https://dpsqrooujfgolpmqnetb.supabase.co',key='sb_publishable_0i6pV-ZTr9F9FRCgRrk79Q_N7UcpU-9';
const $=s=>document.querySelector(s), edit=$('#edit'), login=$('#login'), fields=edit.elements;
const statuses={"Contacts":["Active","Inactive"],"Leads":["New","Contacted","Qualified","Lost"],"Accounts":["Prospect","Customer","Partner","Inactive"],"Deals":["Open","Proposal","Won","Lost"],"Tasks":["To do","In progress","Done"],"Tickets":["Open","In progress","Waiting","Resolved"],"Invoices":["Draft","Sent","Paid","Void"],"Articles":["Draft","Published","Archived"]};
const money=n=>'$'+Number(n).toLocaleString('en-US',{maximumFractionDigits:2});
let session=JSON.parse(sessionStorage.getItem('alder')||'null'),kind='Contacts',records=[],selected,signup=false;
function save(s){session=s;sessionStorage.setItem('alder',JSON.stringify(s))}
function reset(){save(null);records=[];location.replace('/login')}
async function api(path,method='GET',data,token){
 const headers={apikey:key,'Content-Type':'application/json'};
 if(token)headers.Authorization='Bearer '+token;
 const response=await fetch(base+path,{method,headers,body:JSON.stringify(data)});
 const body=await response.text(),result=body?JSON.parse(body):null;
 if(!response.ok)throw Error(result?.msg||result?.message||result?.error_description||'Request failed');
 return result
}
async function db(path='',method,data){
 if(session.expires_at<Date.now()/1000+60){
  try{save(await api('/auth/v1/token?grant_type=refresh_token','POST',{refresh_token:session.refresh_token}))}
  catch(e){reset();throw e}
 }
 return api('/rest/v1/alder_records'+path,method,data,session.access_token)
}
$('#switch').onclick=()=>{
 signup=!signup;$('#login h2').textContent=signup?'Create account':'Welcome back';
 $('#hint').textContent=signup?'Start a private workspace with your email.':'Sign in to your private workspace.';
 $('#switch').textContent=signup?'Back to sign in':'Create an account';
 $('#login .primary').textContent=signup?'Create account':'Sign in';
 login.elements.password.autocomplete=signup?'new-password':'current-password';$('#notice').textContent=''
};
login.onsubmit=async e=>{
 e.preventDefault();const btn=$('#login .primary');btn.disabled=true;$('#switch').disabled=true;$('#notice').textContent='Please wait…';
 try{
  const s=await api('/auth/v1/'+(signup?'signup?redirect_to='+encodeURIComponent(location.origin):'token?grant_type=password'),'POST',Object.fromEntries(new FormData(login)));
  if(!s.access_token){$('#switch').onclick();$('#notice').textContent='Check your email for a confirmation link. After confirming, return here to sign in.';return}
  save(s);login.reset();if(new URLSearchParams(location.search).get('next')==='contact'){location.replace('/contact?plan='+encodeURIComponent(new URLSearchParams(location.search).get('plan')??''));return}await start()
 }catch(err){$('#notice').textContent=err.message}finally{btn.disabled=false;$('#switch').disabled=false}
};
$('#logout').onclick=async()=>{try{await api('/auth/v1/logout?scope=local','POST',undefined,session.access_token)}finally{reset()}};
function node(tag,text,parent){const el=document.createElement(tag);el.textContent=text;parent.append(el);return el}
const today=()=>new Date().toLocaleDateString('sv-SE');
const closing=['Won','Lost','Resolved','Paid','Void','Done','Inactive','Archived','Published'];
const pending=r=>r.due && r.due<=today() && !closing.includes(r.status);
const valued=k=>['Deals','Invoices'].includes(k);
const total=list=>money(list.reduce((sum,r)=>sum+Number(r.amount),0));
let board=false;
function choose(k){
 kind=k;$('#search').value='';
 $('#filter').replaceChildren(new Option('All statuses',''),...(statuses[k]||[]).map(s=>new Option(s,s)));
 $('#add').hidden=$('#filter').hidden=$('#mode').hidden=k==='Today';
 $('#add').textContent='+ Add '+k.slice(0,-1).toLowerCase();
 for(const b of $('nav').children)b.classList.toggle('active',b.textContent===k);
 render()
}
function recordCard(r,parent,isBoard){
 const b=node('button','',parent);b.className='row';b.onclick=()=>openEdit(r);
 node('span',r.name,b);node('span',r.company||r.email||r.phone||'—',b);
 if(valued(r.kind))node('span',money(r.amount),b);
 if(r.due)node('span','Due '+r.due,b).className=pending(r)?'attention':'';
 node('small',kind==='Today'?r.kind+' · '+r.status:r.status,b);
 if(!isBoard){node('span','Edit →',b);return}
 b.draggable=true;b.ondragstart=e=>e.dataTransfer.setData('text/plain',r.id);
 const menu=node('select','',parent);menu.setAttribute('aria-label','Move '+r.name);
 for(const s of statuses[r.kind])menu.add(new Option(s,s));
 menu.value=r.status;menu.onchange=()=>move(r,menu.value);
}
async function move(r,status){
 if(!r||r.kind!==kind||!statuses[kind]?.includes(status)||status===r.status)return;
 try{await db('?id=eq.'+r.id,'PATCH',{status});await load()}
 catch(e){render();$('#message').textContent=e.message}
}
function render(){
 const stats=$('#stats'),rows=$('#rows');stats.replaceChildren();rows.replaceChildren();
 const metrics=[
 ['Today','Due or overdue',records.filter(pending).length],
 ['Deals','Open pipeline',total(records.filter(r=>r.kind==='Deals'&&!closing.includes(r.status)))],
 ['Tickets','Open tickets',records.filter(r=>r.kind==='Tickets'&&r.status!=='Resolved').length],
 ['Invoices','Receivables',total(records.filter(r=>r.kind==='Invoices'&&r.status==='Sent'))]
 ];
 for(const [k,label,count] of metrics){
  const b=node('button',label,stats);node('strong',count,b);b.onclick=()=>choose(k)
 }
 $('#companies').replaceChildren(...[...new Set(records.filter(r=>['Accounts','Contacts'].includes(r.kind)).map(r=>r.name))].map(n=>new Option(n,n)));
 const q=$('#search').value.trim().toLowerCase(),f=$('#filter').value;
 const list=records.filter(r=>(kind==='Today'?pending(r):r.kind===kind)&&(!f||r.status===f)&&[r.name,r.company,r.email,r.phone,r.notes].join(' ').toLowerCase().includes(q));
 if(kind==='Today')list.sort((a,b)=>a.due.localeCompare(b.due));
 const showBoard=board&&kind!=='Today';
 $('#mode').textContent=showBoard?'List':'Board';
 $('#mode').setAttribute('aria-pressed',showBoard);
 rows.classList.toggle('board',showBoard);
 if(showBoard){
  for(const s of statuses[kind]){
   const lane=node('section','',rows),items=list.filter(r=>r.status===s);
   node('h3',s+' · '+items.length,lane);
   if(valued(kind))node('p',total(items),lane);
   lane.ondragover=e=>e.preventDefault();
   lane.ondrop=e=>{e.preventDefault();move(list.find(r=>r.id===e.dataTransfer.getData('text/plain')),s)};
   for(const r of items)recordCard(r,lane,true)
  }
 }else{
  for(const r of list)recordCard(r,rows,false);
  if(!list.length)node('p',q||f?'No matching records.':kind==='Today'?'You’re caught up. No outstanding items are due today.':'No '+kind.toLowerCase()+' yet. Add your first '+kind.slice(0,-1).toLowerCase()+' to get started.',rows).className='empty'
 }
}
$('#mode').onclick=()=>{board=!board;$('#filter').value='';render()};
async function load(){
 $('#message').textContent='Loading…';
 try{
  const data=[];let page;
  do{page=await db('?select=*&order=created_at.desc,id.desc&limit=500&offset='+data.length);data.push(...page)}while(page.length===500);
  records=data;render();$('#message').textContent=''
 }catch(e){$('#message').textContent='Could not load records. '+e.message;node('button','Retry',$('#message')).onclick=load}
}
async function start(){
 history.replaceState(null,'','/app');
 $('#auth').hidden=true;$('#workspace').hidden=false;$('#user').textContent=session.user.email;
 choose(kind);await load()
}
function openEdit(r){
 const moduleName=r?.kind||kind;selected=r;edit.reset();$('#error').textContent='';$('#remove').hidden=!r;
 $('#edit h2').textContent=(r?'Edit ':'Add ')+moduleName.slice(0,-1).toLowerCase();
 $('#label').textContent=({Invoices:'Invoice reference',Tickets:'Subject',Accounts:'Account name',Contacts:'Full name',Articles:'Article title'})[moduleName]||moduleName.slice(0,-1);
 fields.status.replaceChildren(...statuses[moduleName].map(s=>new Option(s,s)));
 fields.amount.parentElement.hidden=!valued(moduleName);fields.due.parentElement.hidden=['Contacts','Accounts','Articles'].includes(moduleName);fields.email.parentElement.parentElement.hidden=moduleName==='Articles';
 if(r)for(const el of fields)if(el.name)el.value=r[el.name]??'';
 $('dialog').showModal()
}
async function change(remove){
 const data=Object.fromEntries(new FormData(edit));data.name=data.name.trim();data.amount=Number(data.amount);data.due=data.due||null;
 if(!selected)data.kind=kind;
 const id=selected?'?id=eq.'+selected.id:'';
 for(const b of edit.querySelectorAll('button'))b.disabled=true;
 try{await db(id,remove?'DELETE':selected?'PATCH':'POST',remove?undefined:data);$('dialog').close();await load()}
 catch(e){$('#error').textContent=e.message}
 finally{for(const b of edit.querySelectorAll('button'))b.disabled=false}
}
for(const k of ['Today',...Object.keys(statuses)]){const b=node('button',k,$('nav'));const glyph=document.getElementById('glyph-'+k);if(glyph)b.prepend(glyph.content.cloneNode(true));b.onclick=()=>choose(k)}
$('#search').oninput=render;$('#filter').onchange=render;$('#add').onclick=()=>openEdit();
$('#close').onclick=()=>$('dialog').close();edit.onsubmit=e=>{e.preventDefault();change(false)};
$('#remove').onclick=()=>{if(confirm('Delete this record permanently?'))change(true)};
if(location.hash.includes('access_token='))history.replaceState(null,'',location.pathname);
if(session)start();else if(location.pathname==='/signup')$('#switch').click();
if(!session && location.pathname==='/app')history.replaceState(null,'','/login');
if(new URLSearchParams(location.search).has('error_description'))$('#notice').textContent='That link is invalid or expired. Please try signing in again.';
