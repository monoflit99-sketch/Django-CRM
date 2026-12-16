const el=s=>document.querySelector(s);
const session=JSON.parse(sessionStorage.getItem('alder')||'null');
el('#toggle').onclick=e=>e.currentTarget.setAttribute('aria-expanded',el('#menu').classList.toggle('open'));
if(location.hash.includes('access_token=')||location.search.includes('error_description=')){
 location.replace('/login'+location.search+location.hash)
}
if(session){
 el('.login').textContent='Workspace';el('.login').href='/app';
 document.querySelectorAll('.start').forEach(a=>{a.href='/app';a.textContent='Open workspace →'});
}
if(el('#demo')){
 const samples={
  Accounts:[['Linen House','Retail',1],['North Studio','Design',0],['Paper Bird','Print',2]],
  Tickets:[['Size exchange','Nadia',0],['Delivery window','Arif',2],['Sample request','Mira',3]],
  Invoices:[['INV-104',120000,1],['INV-105',60000,0],['INV-106',45000,2]],
  Articles:[['Return process','Service',1],['Sample pricing','Sales',0],['Order guide','Sales',1]],
  Contacts:[['Nadia Khan','Dhaka',0],['Arif Ali','Sylhet',0],['Mira Roy','Khulna',1]],
  Leads:[['North Studio','Nadia',0],['Linen House','Arif',1],['Paper Bird','Mira',3]],
  Deals:[['Summer collection',120000,1],['Studio samples',60000,0],['Event prints',45000,2]],
  Tasks:[['Send a quote','Today',1],['Call Arif','Tomorrow',0],['Confirm sizes','Monday',2]]
 };
 const choices={"Contacts":["Active","Inactive"],"Leads":["New","Contacted","Qualified","Lost"],"Accounts":["Prospect","Customer","Partner","Inactive"],"Deals":["Open","Proposal","Won","Lost"],"Tasks":["To do","In progress","Done"],"Tickets":["Open","In progress","Waiting","Resolved"],"Invoices":["Draft","Sent","Paid","Void"],"Articles":["Draft","Published","Archived"]};
 let data=structuredClone(samples),kind='Deals';
 const money=n=>'৳'+n.toLocaleString('en-IN');
 function update(){
  el('#total').textContent=money(data.Deals.reduce((v,r)=>v+(r[2]<2?r[1]:0),0));
  el('#left').textContent=data.Tasks.filter(r=>r[2]!==2).length;
  el('#active').textContent=data.Leads.filter(r=>r[2]!==3).length;
 }
 function draw(){
  el('#kind').textContent=kind;el('#sample').replaceChildren();
  for(const b of document.querySelectorAll('[data-kind]'))b.setAttribute('aria-pressed',b.dataset.kind===kind);
  for(const row of data[kind]){
   const div=document.createElement('div');div.className='record';
   const name=document.createElement('b'),info=document.createElement('span'),status=document.createElement('select');
   name.textContent=row[0];info.textContent=['Deals','Invoices'].includes(kind)?money(row[1]):row[1];
   status.setAttribute('aria-label',row[0]+' status');
   for(const s of choices[kind])status.add(new Option(s,s));
   status.selectedIndex=row[2];status.onchange=()=>{row[2]=status.selectedIndex;update()};
   div.append(name,info,status);el('#sample').append(div)
  }
  update()
 }
 for(const b of document.querySelectorAll('[data-kind]'))b.onclick=()=>{kind=b.dataset.kind;draw()};
 el('#reset').onclick=()=>{data=structuredClone(samples);kind='Deals';draw()};draw()
}
if(el('#contact')&&session){
 const form=el('#contact form'),msg=el('#contact [role=status]');
 el('#gate').hidden=true;form.hidden=false;
 form.onsubmit=async e=>{
  e.preventDefault();form.querySelector('button').disabled=true;
  try{
   if(session.expires_at<Date.now()/1000+60){el('#gate').hidden=false;form.hidden=true;throw Error('Your session has expired. Return to your workspace to refresh it.')}
   const res=await fetch('https://dpsqrooujfgolpmqnetb.supabase.co/rest/v1/alder_support',{method:'POST',headers:{'Content-Type':'application/json',apikey:'sb_publishable_0i6pV-ZTr9F9FRCgRrk79Q_N7UcpU-9',Authorization:'Bearer '+session.access_token},body:JSON.stringify(Object.fromEntries(new FormData(form)))});
   if(!res.ok)throw Error('Message could not be sent. Check your session and try again.');
   form.reset();form.hidden=true;msg.textContent='Thank you. Your message has been received.'
  }catch(err){msg.textContent=err.message}finally{form.querySelector('button').disabled=false}
 }
}

const all = selector => [...document.querySelectorAll(selector)];
function selectButton(selector, onSelect) {
  const buttons = all(selector);
  for (const button of buttons) button.onclick = () => {
    for (const b of buttons) b.setAttribute('aria-pressed', String(b === button));
    onSelect(button);
  };
}
selectButton('[data-period]', button => {
  const period = button.dataset.period;
  for (const price of all('.cost')) price.textContent = price.dataset[period];
  for (const label of all('.period')) label.textContent = 'USD / ' + period;
});
selectButton('[data-story]', button => {
  all('.panels article').forEach((panel,i) => panel.hidden = i !== Number(button.dataset.story));
});
if (el('.numbers')) {
  const inputs = all('.numbers input');
  const recalculate = () => {
    const [open, proposals] = inputs.map(i => Math.round(i.valueAsNumber * 100));
    const total = open + proposals;
    const valid = inputs.every(i => i.validity.valid && i.value !== '');
    el('.numbers output').textContent = valid
      ? '৳' + (total / 100).toLocaleString('en-IN',{maximumFractionDigits:2})
      : 'Enter two valid amounts';
    el('.meter progress').value = valid && total ? 3 * open / total : 0;
  };
  inputs.forEach(input => input.oninput = recalculate);
  recalculate();
}
if (el('#contact')) {
  const plan = new URLSearchParams(location.search).get('plan');
  if (['Pro','Team','Business'].includes(plan)) {
    el('#gate a').href += '&plan=' + plan;
    el('#contact textarea').value = 'I’m interested in the planned ' + plan + ' plan. ';
    el('#contact select').value = 'Feedback';
  }
}

document.addEventListener('keydown', e=>{
 if(e.key==='Escape' && el('#menu').classList.contains('open')){
  el('#toggle').click();el('#toggle').focus()
 }
});
