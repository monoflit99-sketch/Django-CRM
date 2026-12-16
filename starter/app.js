const base='https://dpsqrooujfgolpmqnetb.supabase.co',key='sb_publishable_0i6pV-ZTr9F9FRCgRrk79Q_N7UcpU-9';
const $=s=>document.querySelector(s), edit=$('#edit'), login=$('#login'), fields=edit.elements;
const statuses={Contacts:['Active','Inactive'],Leads:['New','Contacted','Qualified','Lost'],Deals:['Open','Proposal','Won','Lost'],Tasks:['To do','In progress','Done']};
const money=n=>'৳'+Number(n).toLocaleString('en-BD',{maximumFractionDigits:2});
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
function choose(k){
 kind=k;$('#search').value='';$('#filter').replaceChildren(new Option('All statuses',''),...statuses[k].map(s=>new Option(s,s)));
 $('#add').textContent='+ Add '+k.slice(0,-1).toLowerCase();
 for(const b of $('nav').children)b.classList.toggle('active',b.textContent===k);
 render()
}
function render(){
 const stats=$('#stats'),rows=$('#rows');stats.replaceChildren();rows.replaceChildren();
 for(const k of Object.keys(statuses)){
  const all=records.filter(r=>r.kind===k);
  const b=node('button',k==='Deals'?'Open pipeline':k==='Tasks'?'Tasks remaining':k,stats);
  node('strong',k==='Deals'?money(all.reduce((sum,r)=>sum+(['Open','Proposal'].includes(r.status)?Number(r.amount):0),0)):all.filter(r=>r.status!=='Done').length,b);
  b.onclick=()=>choose(k)
 }
 const q=$('#search').value.trim().toLowerCase(),f=$('#filter').value;
 for(const r of records){
  if(r.kind!==kind||(f&&r.status!==f)||![r.name,r.company,r.email,r.phone,r.notes].join(' ').toLowerCase().includes(q))continue;
  const b=node('button','',rows);b.className='row';b.onclick=()=>openEdit(r);
  node('span',r.name,b);node('span',r.company||r.email||r.phone||'—',b);
  if(kind==='Deals')node('span',money(r.amount),b);
  if(r.due)node('span','Due '+r.due,b);
  node('small',r.status,b);node('span','Edit →',b)
 }
 if(!rows.childElementCount)node('p',q||f?'No matching records.':'No '+kind.toLowerCase()+' yet. Add your first '+kind.slice(0,-1).toLowerCase()+' to get started.',rows).className='empty'
}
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
 selected=r;edit.reset();$('#error').textContent='';$('#remove').hidden=!r;
 $('#edit h2').textContent=(r?'Edit ':'Add ')+kind.slice(0,-1).toLowerCase();
 $('#label').textContent=kind==='Tasks'?'Task':kind==='Deals'?'Deal name':'Full name';
 fields.status.replaceChildren(...statuses[kind].map(s=>new Option(s,s)));
 fields.amount.parentElement.hidden=kind!=='Deals';fields.due.parentElement.hidden=kind==='Contacts';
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
for(const k of Object.keys(statuses))node('button',k,$('nav')).onclick=()=>choose(k);
$('#search').oninput=render;$('#filter').onchange=render;$('#add').onclick=()=>openEdit();
$('#close').onclick=()=>$('dialog').close();edit.onsubmit=e=>{e.preventDefault();change(false)};
$('#remove').onclick=()=>{if(confirm('Delete this record permanently?'))change(true)};
if(location.hash.includes('access_token='))history.replaceState(null,'',location.pathname);
if(session)start();else if(location.pathname==='/signup')$('#switch').click();
if(!session && location.pathname==='/app')history.replaceState(null,'','/login');
if(new URLSearchParams(location.search).has('error_description'))$('#notice').textContent='That link is invalid or expired. Please try signing in again.';
