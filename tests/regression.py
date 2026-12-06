from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parents[1]
(root/'screenshots').mkdir(exist_ok=True)
html=(root/'index.html').read_text(encoding='utf-8')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']); p=b.new_page(viewport={'width':1366,'height':850}); errors=[]; req=[]
 p.on('pageerror',lambda e:errors.append(str(e)));p.on('request',lambda r:req.append(r.url))
 p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem:k=>window.__store?.[k]??null,setItem:(k,v)=>(window.__store??={})[k]=v,removeItem:k=>delete window.__store[k]},configurable:true})");p.set_content(html);p.locator('#start').click()
 assert p.locator('.progress i').count()==30
 assert p.evaluate('MAX')==30
 p.evaluate("s.current='librarywork';s.queue=[];save();game()")
 p.locator('[data-choice="0"]').click();p.screenshot(path=str(root/'screenshots'/'勤工俭学.png'),animations='disabled');assert p.evaluate('s.balance')==10120;assert p.evaluate('ledger().income')==120;assert p.evaluate('s.loss')==0
 p.evaluate("newGame();s.current='dormfee';s.queue=[];save();game()")
 p.locator('[data-choice="0"]').click();assert p.evaluate('s.balance')==9925;assert p.evaluate('ledger().expense')==75;assert p.evaluate('s.loss')==0
 p.evaluate('newGame()')
 # Use a deterministic scenario for regression, not the production starting event.
 p.evaluate("s.current='investment';s.queue=[];save();game()")
 p.locator('[data-choice="0"]').click();assert p.evaluate('s.balance')==9300
 p.locator('#next').click();assert p.evaluate('s.current')=='investment2'
 p.locator('[data-choice="0"]').click();assert p.evaluate('s.balance')==2800
 p.locator('#quit').click();p.get_by_role('button',name='返回首页').click();p.locator('#start').click();assert p.evaluate('s.balance')==2800
 p.locator('#next').click();assert p.evaluate('s.current')=='recover'
 p.locator('[data-choice="0"]').click();assert p.evaluate('s.balance')==0
 p.locator('#next').click();assert p.locator('#again').count()==1
 assert not p.locator('.decision-review').evaluate('(e)=>e.open');p.screenshot(path=str(root/'screenshots'/'结算-折叠.png'),full_page=True,animations='disabled')
 p.locator('.decision-review summary').click();assert p.locator('.decision-review').evaluate('(e)=>e.open');assert p.locator('.decision-review .review').count()==3
 assert p.evaluate('s.loss')==10000
 # Real safe exit from same initial scenario.
 p.locator('#again').click();p.evaluate("s.current='investment';s.queue=[];save();game()")
 p.locator('[data-choice="0"]').click();p.locator('#next').click();p.locator('[data-choice="1"]').click();assert p.evaluate('s.balance')==9300;assert p.evaluate('s.queue.length')==0
 # Verify thresholds and probabilities without relying on chance.
 assert p.evaluate("""()=>[199,200,10000].map(b=>{let c={life:0,income:0,mixed:0};for(let i=0;i<10000;i++)c[rollCategory(b,(i+.5)/10000)]++;return c})""")==[{'life':500,'income':9000,'mixed':500},{'life':500,'income':0,'mixed':9500},{'life':500,'income':0,'mixed':9500}]
 # Verify live balance changes select a different pool and pending follow-ups take priority.
 assert p.evaluate("""()=>{newGame();s.balance=199;s.seed=1000;s.queue=[];s.phase='feedback';next();return POOLS.income.includes(s.current)}""")
 assert p.evaluate("""()=>{s.balance=200;s.seed=1000;s.queue=[];s.phase='feedback';next();return POOLS.mixed.includes(s.current)}""")
 assert p.evaluate("""()=>{s.balance=199;s.queue=[{id:'investment2',due:s.day+1}];s.phase='feedback';next();return s.current==='investment2'}""")
 # Compare two mechanical policies, not player behavior.
 stats=p.evaluate("""()=>{const saved={render,game,finish,save};render=()=>{};game=()=>{};finish=()=>{s.ended=true};save=()=>{};let bad=0,safeRisk=0,safeMin=Infinity,lowDraws=0,starts=new Set(),drawCounts={life:0,income:0,mixed:0};try{for(let i=0;i<400;i++){for(const safe of [false,true]){newGame();starts.add(s.current);let guard=0;while(!s.ended&&guard++<80){const e=MAP[s.current];if(!e)throw Error('unknown event');if(s.balance<200&&POOLS.income.includes(e.id))lowDraws++;const idx=safe?e.options.reduce((best,o,j)=>o[2]>e.options[best][2]||(o[2]===e.options[best][2]&&o[4]==='核验')?j:best,0):0;choose(idx);const c=ledger();if(s.balance!==START+c.income-c.expense-s.loss||s.balance<0)throw Error('ledger');next()}if(!s.ended)throw Error('not finished');if(safe){if(s.day!==30)throw Error('safe ended early');safeRisk+=s.loss;safeMin=Math.min(safeMin,s.balance)}else if(!s.balance)bad++}}return {events:E.length,base:BASE.length,pools:Object.fromEntries(Object.entries(POOLS).map(([k,v])=>[k,v.length])),distinctStarts:starts.size,bankrupt:bad,runs:800,lowIncomeEvents:lowDraws,safeRisk,safeMin}}finally{Object.assign(window,saved)}}""")
 assert stats['events']==71 and stats['base']==64 and stats['safeRisk']==0 and stats['bankrupt']>0 and stats['lowIncomeEvents']>0,stats
 print(stats)
 assert not errors,errors;assert not [u for u in req if u.startswith(('http:','https:')) and u!='https://sky-survival.test/'],req
 m=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);m.set_content(html);m.locator('#start').click();assert m.evaluate('document.documentElement.scrollWidth<=innerWidth');m.screenshot(path=str(root/'screenshots'/'移动端.png'),full_page=True,animations='disabled')
 print('PASS: random deck, 800 engine simulations, large loss, bankruptcy, stop-loss, simulated storage resume, default folded review, mobile overflow, no external requests, no JS errors')
 b.close()
