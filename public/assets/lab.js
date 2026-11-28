import {compute} from './logic/calculator-logic.js';
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const say=(id,text,good=true)=>{const el=$(id);el.textContent=text;el.classList.toggle('error',!good);el.classList.toggle('ok',good)};
const apiForm = $('#api-form');
const apiButton = apiForm.querySelector('button[type="submit"]');
const apiResult = $('#api-result');
const apiNodes = $$('[data-api-node]');
const apiConnectors = $$('.api-connector');
const apiReducedMotion = matchMedia('(prefers-reduced-motion: reduce)');

apiForm.addEventListener('submit', async event => {
  event.preventDefault();
  if (apiButton.disabled) return;
  const method = $('#method').value;
  const role = $('#role').value;
  const id = Number($('#pickup-id').value);
  apiButton.disabled = true;
  apiResult.setAttribute('aria-busy', 'true');
  apiResult.classList.remove('api-result-flash');
  apiNodes.forEach(node => node.classList.remove('on'));
  apiConnectors.forEach(connector => connector.classList.remove('is-traversed'));

  try {
    for (const [index, node] of apiNodes.entries()) {
      node.classList.add('on');
      const connector = apiConnectors[index];
      if (connector) {
        connector.classList.add('is-traversed');
        if (!apiReducedMotion.matches) await new Promise(resolve => setTimeout(resolve, 115));
      }
    }
    const denied = (method === 'DELETE' && role !== 'Admin') || (method === 'PATCH' && role === 'User');
    const status = denied ? '403 Forbidden' : method === 'POST' ? '201 Created' : '200 OK';
    const body = denied
      ? { detail: 'Teaching rule: this role cannot perform the selected method.' }
      : method === 'DELETE'
        ? { id, deleted: true }
        : { id, status: method === 'POST' ? 'PENDING' : method === 'PATCH' ? 'COLLECTED' : 'ASSIGNED', role };
    const suffix = method === 'GET' || method === 'POST' ? '' : '/' + id;
    apiResult.textContent = `${method} /demo/pickups${suffix}\n${status}\n${JSON.stringify(body, null, 2)}\nLocal simulation — no network request.`;
    if (!apiReducedMotion.matches) apiResult.classList.add('api-result-flash');
  } finally {
    apiResult.removeAttribute('aria-busy');
    apiButton.disabled = false;
  }
});
const entities={users:'users — id (primary key), role. A producer can have multiple pickup requests.',pickups:'pickup_requests — id (primary key), user_id (foreign key to users.id), waste_upload_id, status. A pickup may have multiple history entries.',history:'pickup_status_history — id (primary key), pickup_id (foreign key to pickup_requests.id), status, note, changed_at.'};$$('[data-entity]').forEach(b=>b.addEventListener('click',()=>{$$('[data-entity]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));$('#entity-detail').textContent=entities[b.dataset.entity]}));const rows=[[104,11,'PENDING'],[105,12,'COLLECTED'],[106,11,'PENDING']];function query(){const status=$('#query-status').value;$('#query-results').replaceChildren(...rows.filter(r=>status==='All'||r[2]===status).map(r=>{const tr=document.createElement('tr');r.forEach(v=>{const td=document.createElement('td');td.textContent=v;tr.append(td)});return tr}))}$('#query-status').addEventListener('change',query);query();
const transitions=['ASSIGNED','IN_PROGRESS','PROOF_UPLOADED','COLLECTED','DELIVERED','PROCESSING','COMPLETED'];let index=0;$('#advance').addEventListener('click',()=>{const next=$('#next-state').value;if(transitions[index+1]!==next){say('#flow-result',`Rejected: ${transitions[index]} → ${next} is not permitted in this demo.`,false);return}index++;$('#state').textContent=next;$('#history').textContent='History: '+transitions.slice(0,index+1).join(' → ');say('#flow-result','Transition accepted.');$('#advance').disabled=index===transitions.length-1;if(index<transitions.length-1)$('#next-state').value=transitions[index+1]});$('#reset-flow').addEventListener('click',()=>{index=0;$('#state').textContent=transitions[0];$('#next-state').value=transitions[1];$('#history').textContent='History: ASSIGNED';$('#advance').disabled=false;say('#flow-result','Reset. Ready.')});
$('#calc-form').addEventListener('submit',e=>{e.preventDefault();try{const a=Number($('#calc-a').value),b=Number($('#calc-b').value);if(!Number.isFinite(a)||!Number.isFinite(b))throw Error('Enter finite numbers.');const v=compute(a,b,$('#calc-op').value);if(!Number.isFinite(v))throw Error('Result is outside the supported range.');say('#calc-result',`Result: ${v}`)}catch(error){say('#calc-result',error.message,false)}});$('#run-tests').addEventListener('click',()=>{const cases=[['Addition',()=>compute(2,3,'+')===5],['Subtraction',()=>compute(5,2,'-')===3],['Multiplication',()=>compute(3,4,'*')===12],['Division',()=>compute(12,3,'/')===4],['Rounding',()=>compute(.1,.2,'+')===.3],['Divide by zero rejected',()=>{try{compute(1,0,'/');return false}catch{return true}}],['Modulo by zero rejected',()=>{try{compute(1,0,'%');return false}catch{return true}}]];const results=cases.map(([name,fn])=>{try{return [name,Boolean(fn())]}catch{return [name,false]}});$('#test-result').textContent=results.map(([n,p])=>`${p?'PASS':'FAIL'}  ${n}`).join('\n')+`\n\n${results.filter(r=>r[1]).length}/${results.length} sample checks passed.`});
let expenses=[];const money=n=>new Intl.NumberFormat('en-IN',{style:'currency',currency:'INR'}).format(n/100);function renderExpenses(){const list=$('#expenses');list.replaceChildren(...expenses.map((r,i)=>{const li=document.createElement('li');li.textContent=`${r.name} — ${money(r.cents)} `;const b=document.createElement('button');b.type='button';b.className='iconbtn';b.textContent='Remove';b.setAttribute('aria-label','Remove '+r.name);b.addEventListener('click',()=>{expenses.splice(i,1);renderExpenses()});li.append(b);return li}));say('#expense-total','Total: '+money(expenses.reduce((sum,r)=>sum+r.cents,0)))}$('#expense-form').addEventListener('submit',e=>{e.preventDefault();const name=$('#expense-name').value.trim(),amount=Number($('#expense-amount').value);if(!name||!Number.isFinite(amount)||amount<=0||expenses.length>=50){say('#expense-total','Enter a valid expense (maximum 50 entries).',false);return}expenses.push({name,cents:Math.round(amount*100)});renderExpenses()});$('#clear-expenses').addEventListener('click',()=>{expenses=[];renderExpenses()});
const contacts=[{name:'Sample Ada',email:'ada@example.test'},{name:'Sample Sam',email:'sam@example.test'}];function renderContacts(){const q=$('#contact-search').value.toLowerCase().trim();$('#contacts-list').replaceChildren(...contacts.filter(c=>(c.name+' '+c.email).toLowerCase().includes(q)).map(c=>{const li=document.createElement('li');li.textContent=`${c.name} — ${c.email}`;return li}))}$('#contact-search').addEventListener('input',renderContacts);$('#contact-form').addEventListener('submit',e=>{e.preventDefault();const name=$('#contact-name').value.trim(),email=$('#contact-email').value.trim().toLowerCase();if(!name||contacts.some(c=>c.email===email)||contacts.length>=50){say('#contact-result','A unique sample email and name are required (maximum 50 entries).',false);return}contacts.push({name,email});e.target.reset();$('#contact-search').value='';renderContacts();say('#contact-result','Sample contact added.')});renderContacts();
let secret,attempts,finished;function newGame(){secret=Math.floor(Math.random()*20)+1;attempts=0;finished=false;$('#guess').value='';say('#game-result','A number is ready. Try a guess.')}newGame();$('#new-game').addEventListener('click',newGame);$('#game-form').addEventListener('submit',e=>{e.preventDefault();if(finished){say('#game-result','Start a new game to play again.');return}const guess=Number($('#guess').value);if(!Number.isInteger(guess)||guess<1||guess>20){say('#game-result','Enter an integer from 1 to 20.',false);return}attempts++;finished=guess===secret;say('#game-result',finished?`Correct! ${attempts} attempt${attempts===1?'':'s'}.`:`Too ${guess<secret?'low':'high'}. Attempts: ${attempts}.`)});
