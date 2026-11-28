"""Browser regression checks. Requires Python Playwright and Chromium."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os, time, json, subprocess, sys
ROOT=Path(__file__).resolve().parents[1]
BASE=os.environ.get('PORTFOLIO_URL','http://127.0.0.1:8765')
CHROME=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium')
routes=['/','/work/','/about/','/lab/','/notes/','/site/','/work/renewgrid/','/work/typescript-suite/','/work/book-reselling/','/work/smart-garbage/','/notes/button-to-database/','/notes/layers/','/notes/state-transitions/','/notes/typed-testing/','/404.html']
count=0; errors=[]; metrics=[]
def check(ok,msg):
 global count
 count+=1
 if not ok:errors.append(msg);print('FAIL',msg,flush=True)

def check_approved_motion(browser):
 context=browser.new_context(viewport={'width':1440,'height':760},reduced_motion='no-preference')
 page=context.new_page()
 page.on('pageerror',lambda error:errors.append('Motion JavaScript exception: '+str(error)))
 page.add_init_script("""window.addEventListener('pagereveal', event => {
   document.documentElement.dataset.testViewTransition = String(Boolean(event.viewTransition));
 });""")
 page.goto(BASE+'/')
 check(page.evaluate("""() => {
   const palette=document.querySelector('.hero');
   const ms=value=>value.endsWith('ms')?parseFloat(value):parseFloat(value)*1000;
   const components=[...document.querySelectorAll('.hero-copy > *, .hero-grid > .workspace')];
   const delays=components.map(el=>ms(getComputedStyle(el).animationDelay));
   return getComputedStyle(palette).backgroundColor === 'rgb(246, 247, 251)'
     && getComputedStyle(palette.querySelector('h1')).color === 'rgb(40, 74, 122)'
     && getComputedStyle(palette.querySelector('.btn.coral')).backgroundColor === 'rgb(255, 138, 112)'
     && delays[0] < delays[1] && delays[1] < delays[2] && delays[2] < delays[3]
     && components.every((el,index)=>delays[index]+ms(getComputedStyle(el).animationDuration)<500);
 }"""),'original palette and entrance order under half a second')
 check(page.locator('#work .head').bounding_box()['y']<760,'selected work peeks into desktop viewport')
 workspace=page.locator('.hero .workspace')
 workspace.hover(position={'x':38,'y':40})
 page.locator('.workspace[data-pointer-active]').wait_for()
 first=workspace.evaluate("element => element.style.getPropertyValue('--spot-x')")
 workspace.hover(position={'x':185,'y':70})
 page.wait_for_function("""initial=>document.querySelector('.workspace').style.getPropertyValue('--spot-x')!==initial""",arg=first)
 check(workspace.evaluate("el => getComputedStyle(el).cursor === 'auto'"),'workspace highlight follows the system cursor')
 page.mouse.move(1,1)
 page.locator('.workspace[data-pointer-active]').wait_for(state='detached')
 check(True,'workspace spotlight clears on pointer exit')
 for selector in ('#work .head','#experience .head','#notes .head'):
  page.locator(selector).evaluate("el=>el.scrollIntoView({block:'center',behavior:'instant'})")
  page.locator(selector+'.entered').wait_for()
  check(True,selector+' reveals at scroll position')
 journey=page.locator('.project .journey')
 journey.evaluate("el=>el.scrollIntoView({block:'center',behavior:'instant'})")
 page.locator('.project .journey.is-traced:not(.is-tracing)').wait_for()
 page.evaluate("scrollTo({top:0,behavior:'instant'})")
 journey.evaluate("el=>el.scrollIntoView({block:'center',behavior:'instant'})")
 check(not page.locator('.journey.is-tracing').count(),'RenewGrid trace completes and does not replay')
 artwork=page.locator('.project-typescript-suite .project-media')
 artwork.hover(position={'x':100,'y':30})
 artwork.locator('.capture-calculator img').evaluate('image=>image.decode()')
 page.wait_for_function("document.querySelector('.project-typescript-suite .project-media').getAttribute('data-pointer-active') !== null")
 check(artwork.evaluate("el=>el.style.getPropertyValue('--art-y') !== ''"),'calculator image reacts inside project artwork')
 page.mouse.move(1,1)
 page.locator('.project-typescript-suite .project-media[data-pointer-active]').wait_for(state='detached')
 page.goto(BASE+'/work/#project-typescript-suite')
 source_image=page.locator('.project-typescript-suite .capture-calculator img')
 check(source_image.evaluate("img=>getComputedStyle(img).viewTransitionName === 'project-calculator'"),'catalogue uses a named calculator transition')
 page.locator('.project-typescript-suite .project-open').click()
 page.wait_for_url('**/work/typescript-suite/')
 check(page.locator('.case-summary .capture-calculator img').evaluate("img=>getComputedStyle(img).viewTransitionName === 'project-calculator'"),'case carries the same calculator artwork')
 if page.evaluate("'onpagereveal' in window"):
  page.wait_for_function("document.documentElement.dataset.testViewTransition !== undefined")
  check(page.locator('html').get_attribute('data-test-view-transition')=='true','native page transition runs')
 page.go_back()
 page.wait_for_url('**/work/#project-typescript-suite')
 card=page.locator('#project-typescript-suite')
 page.wait_for_function("document.querySelector('#project-typescript-suite').getBoundingClientRect().top < innerHeight")
 check(card.evaluate('el=>el.getBoundingClientRect().top < innerHeight && el.getBoundingClientRect().bottom > 0'),'browser Back returns to the calculator card')
 card.locator('.project-open').click()
 page.wait_for_url('**/work/typescript-suite/')
 page.get_by_role('link',name='Back to projects').click()
 page.wait_for_url('**/work/#project-typescript-suite')
 page.wait_for_function("document.querySelector('#project-typescript-suite').getBoundingClientRect().top < innerHeight")
 check(card.evaluate('el=>el.getBoundingClientRect().top < innerHeight && el.getBoundingClientRect().bottom > 0'),'case return link lands on the matching card')
 page.goto(BASE+'/work/renewgrid/#part-3')
 page.locator('.toc a[href="#part-3"][aria-current=location]').wait_for()
 check(page.locator('#part-3').evaluate('el=>el.open && el.matches(":target")'),'deep link opens and highlights a section')
 page.locator('#part-1').evaluate("el=>el.scrollIntoView({block:'start',behavior:'instant'})")
 page.locator('.toc a[href="#part-1"][aria-current=location]').wait_for()
 check(page.locator('.toc.has-current').evaluate("el=>parseFloat(el.style.getPropertyValue('--toc-height'))>0"),'contents indicator follows reading position')
 disclosure=page.locator('#part-2')
 disclosure.locator('summary').press('Enter')
 page.locator('#part-2[data-disclosure-motion=opening]').wait_for()
 page.locator('#part-2[open]:not([data-disclosure-motion])').wait_for()
 check(disclosure.locator('summary').evaluate("el=>getComputedStyle(el,'::after').opacity==='0'"),'technical disclosure expands and plus becomes minus')
 disclosure.locator('summary').press('Enter')
 page.locator('#part-2:not([open])').wait_for()
 check(True,'technical disclosure animates closed using the keyboard')
 page.goto(BASE+'/lab/')
 page.locator('#api-form button').click()
 page.locator('#api-result.api-result-flash').wait_for()
 check(page.locator('.api-connector.is-traversed').count()==3 and '200 OK' in page.locator('#api-result').inner_text(),'Lab traces every connector and highlights the response')
 page.emulate_media(reduced_motion='reduce')
 page.goto(BASE+'/')
 workspace.hover()
 check(workspace.get_attribute('data-pointer-active') is None and not page.locator('.journey.is-tracing').count(),'reduced motion omits spotlight and journey animation')
 context.close()

 touch=browser.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True)
 phone=touch.new_page()
 phone.goto(BASE+'/')
 phone.locator('.hero [data-ws=api]').tap()
 check(phone.locator('.hero [data-ws=api]').get_attribute('aria-selected')=='true','touch selects a workspace tab')
 check(not phone.locator('[data-pointer-active]').count(),'touch has no cursor tracking')
 touch.close()

with sync_playwright() as p:
 b=p.chromium.launch(executable_path=CHROME if Path(CHROME).exists() else None,headless=True,args=['--no-sandbox']);ctx=b.new_context(viewport={'width':1440,'height':900},reduced_motion='reduce');page=ctx.new_page();page.on('pageerror',lambda err:errors.append('JavaScript exception: '+str(err)));page.on('console',lambda m:errors.append('Console error: '+m.text) if m.type=='error' else None);page.on('response',lambda r:errors.append(f'HTTP {r.status}: {r.url}') if r.url.startswith(BASE) and r.status>=400 else None)
 for r in routes:
  res=page.goto(BASE+r,wait_until='load');check(res.status==200,r+' HTTP 200');check(page.locator('h1').count()==1,r+' H1');check(page.locator('footer').count()==0,r+' no footer');check(page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),r+' desktop width');
  for picture in page.locator('img').all():
   picture.scroll_into_view_if_needed()
   check(picture.evaluate('picture => picture.decode().then(() => picture.naturalWidth > 0).catch(() => false)'),r+' image loads')
   check(bool(picture.get_attribute('alt')),r+' image description')
  metrics.append({'route':r,**page.evaluate('''()=>{const n=performance.getEntriesByType('navigation')[0];return {load_ms:Math.round(n.loadEventEnd),dom_ms:Math.round(n.domContentLoadedEventEnd),resources:performance.getEntriesByType('resource').length}}''')})
 for width in [320,390,768,1024]:
  page.set_viewport_size({'width':width,'height':844})
  for r in routes:
   page.goto(BASE+r,wait_until='load');check(page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),f'{r} at {width}px no overflow')
 page.set_viewport_size({'width':1440,'height':900})
 page.goto(BASE+'/')
 check(' '.join(page.locator('h1').inner_text().split())=='Sameena Kausar','home introduces Sameena')
 check(page.locator('.hero-role').inner_text()=='Full-Stack Software Engineer','clear professional headline')
 check(page.locator('.hero .workspace').is_visible(),'interactive workspace restored to home')
 page.locator('.hero [data-ws=api]').click()
 check(page.locator('.hero [data-ws=api]').get_attribute('aria-selected')=='true','homepage workspace tab')
 page.locator('.hero #run-workspace').click()
 check('complete' in page.locator('.hero #ws-status').inner_text(),'homepage workspace demo')
 check(page.locator('#experience .experience-row').count()==4,'all four roles on home')
 check(page.locator('#experience .experience-employer').count()==3,'internships grouped by employer')
 check(page.locator('#experience .experience-employer-multiple .experience-row').count()==2,'two distinct Noorisys roles')
 check(page.locator('#skills .skill-group').count()==5,'all five skill groups on home')
 check(page.locator('#skills .skill-list li').count()==31,'all skill entries retained as list items')
 check(page.locator('#skills').bounding_box()['y'] >= page.locator('#experience').bounding_box()['y'] + page.locator('#experience').bounding_box()['height'],'experience and skills occupy separate rows')
 check(page.get_by_role('link',name='LinkedIn',exact=True).get_attribute('href')=='https://www.linkedin.com/in/sameena70','LinkedIn uses the current profile link')
 check(page.locator('.hero-copy a[download]').is_visible(),'prominent resume download')
 page.locator('.hero-copy a[href="#work"]').click()
 check(page.evaluate('location.hash')=='#work','view projects jumps to selected work')
 check(page.locator('#work .project').count()==4,'4 selected project cards')
 check(page.locator('#work .project .journey li').count()==3,'illustrated RenewGrid workflow')
 page.locator('#work [data-filter="Backend & data"]').click()
 check(page.locator('#work .project:visible').count()==2,'home project filter')
 page.locator('#work [data-filter="All"]').click()
 project_link=page.locator('#work .project a[href="/work/renewgrid/"]')
 project_link.focus()
 project_link.press('Enter')
 page.wait_for_url('**/work/renewgrid/')
 check(page.locator('h1').inner_text()=='RenewGrid','keyboard project navigation')
 check('Sole developer' in page.locator('.case-meta').inner_text(),'individual contribution visible')
 page.locator('.toc a[href="#part-1"]').click()
 check(page.evaluate('location.hash')=='#part-1','case study contents links to architecture')
 check(not page.locator('#part-2').evaluate('item => item.open'),'case details begin collapsed')
 page.locator('.toc a[href="#part-2"]').click()
 check(page.locator('#part-2').evaluate('item => item.open'),'case contents opens technical disclosure')
 page.locator('#part-2 summary').press('Enter')
 check(not page.locator('#part-2').evaluate('item => item.open'),'case disclosure closes with keyboard')
 page.goto(BASE+'/work/renewgrid/#part-3')
 check(page.locator('#part-3').evaluate('item => item.open'),'direct case deep link opens disclosure')
 page.locator('[data-diagram]').click()
 check(page.locator('#lightbox').is_visible(),'lightbox open')
 check(page.locator('#lightbox-content .system-diagram li').count()==4,'enlarged architecture diagram')
 page.keyboard.press('Escape')
 check(not page.locator('#lightbox').is_visible(),'lightbox closed')
 check(page.locator('[data-diagram]').evaluate('button => button === document.activeElement'),'diagram restores focus')
 page.evaluate('scrollTo(0,document.body.scrollHeight)')
 page.wait_for_function("Number(document.querySelector('.progress span').style.transform.match(/[0-9.]+/)[0]) > .95")
 check(True,'reading progress')
 page.goto(BASE+'/work/')
 check(page.locator('[data-category]:visible').count()==4,'4 project catalogue cards')
 page.locator('[data-filter="Backend & data"]').click()
 check(page.locator('[data-category]:visible').count()==2,'project filter backend')
 page.locator('[data-filter="All"]').click()
 check(page.locator('[data-category]:visible').count()==4,'filter reset')
 page.goto(BASE+'/notes/')
 check(page.locator('.note-card a').count()==4,'all four notes have visual cards')
 check(page.locator('.note-card .note-visual li').count()==12,'visual topic previews')
 check(page.locator('.note-card-body p').count()==4,'note previews only show category and title')
 target=page.locator('.note-card a[href="/notes/button-to-database/"]')
 target.focus()
 target.press('Enter')
 page.wait_for_url('**/notes/button-to-database/')
 check(page.locator('.note-intro .note-visual').is_visible(),'note diagram retained in article')
 check(page.locator('.article section').count()==3,'full note still available')
 page.goto(BASE+'/lab/')
 check(page.locator('.lab-index a').count()==9,'Lab directory includes all demos')
 page.locator('.lab-index a[href="#calculator"]').click()
 check(page.evaluate('location.hash')=='#calculator','Lab directory jumps to demo')
 for layer in ['api','data','tests','ui']:
  page.locator('[data-ws='+layer+']').click()
  check(page.locator('[data-ws='+layer+']').get_attribute('aria-selected')=='true',layer+' workspace tab')
  check(page.locator('#workspace-panel .node').count()==3,layer+' workspace nodes')
 page.locator('[data-ws=ui]').press('ArrowRight')
 check(page.locator('[data-ws=api]').get_attribute('aria-selected')=='true','workspace keyboard tabs')
 page.locator('#run-workspace').click()
 check('complete' in page.locator('#ws-status').inner_text(),'workspace demo')
 check('Amount (₹)' in page.locator('#expense-form').inner_text(),'UTF-8 lab currency')
 page.goto(BASE+'/lab/');page.select_option('#method','DELETE');page.select_option('#role','User');page.locator('#api-form button').click();check('403 Forbidden' in page.locator('#api-result').inner_text(),'API forbidden');page.select_option('#role','Admin');page.locator('#api-form button').click();check('200 OK' in page.locator('#api-result').inner_text(),'API allowed');page.select_option('#method','POST');page.locator('#api-form button').click();check('201 Created' in page.locator('#api-result').inner_text(),'API created');page.locator('[data-entity="history"]').click();check('pickup_status_history' in page.locator('#entity-detail').inner_text(),'schema explorer');page.select_option('#query-status','PENDING');check(page.locator('#query-results tr').count()==2,'query pending');page.select_option('#query-status','COLLECTED');check(page.locator('#query-results tr').count()==1,'query collected');page.select_option('#next-state','COMPLETED');page.locator('#advance').evaluate('(e)=>e.click()');check('Rejected' in page.locator('#flow-result').inner_text(),'reject invalid state');page.select_option('#next-state','IN_PROGRESS');
 for s in ['IN_PROGRESS','PROOF_UPLOADED','COLLECTED','DELIVERED','PROCESSING','COMPLETED']:
  page.locator('#advance').evaluate('(e)=>e.click()');check(page.locator('#state').inner_text()==s,'workflow '+s)
 check(page.locator('#advance').is_disabled(),'completed terminal');page.locator('#reset-flow').evaluate('(e)=>e.click()');check(page.locator('#state').inner_text()=='ASSIGNED','reset workflow');page.locator('#calc-form button').click();check('15' in page.locator('#calc-result').inner_text(),'calculator addition');page.select_option('#calc-op','/');page.fill('#calc-b','0');page.locator('#calc-form button').click();check('zero' in page.locator('#calc-result').inner_text(),'division zero');page.locator('#run-tests').click();check('7/7' in page.locator('#test-result').inner_text(),'7 real calculator checks');page.locator('#expense-form button').click();check('250.00' in page.locator('#expense-total').inner_text(),'expense addition');page.locator('#expenses button').evaluate('(e)=>e.click()');check('0.00' in page.locator('#expense-total').inner_text(),'expense remove');page.fill('#contact-name','Duplicate');page.fill('#contact-email','ada@example.test');page.locator('#contact-form button').click();check('unique' in page.locator('#contact-result').inner_text(),'contact duplicate');page.fill('#contact-email','new@example.test');page.locator('#contact-form button').click();check('added' in page.locator('#contact-result').inner_text(),'contact add');page.fill('#contact-search','new@example.test');check(page.locator('#contacts-list li').count()==1,'contact filter');page.fill('#guess','10');page.locator('#game-form button[type=submit]').click();check(any(s in page.locator('#game-result').inner_text() for s in ['Too low','Too high','Correct']),'game feedback');page.locator('#new-game').click();check('ready' in page.locator('#game-result').inner_text(),'game reset');
 page.set_viewport_size({'width':390,'height':844});page.goto(BASE+'/');page.locator('.mobile summary').click();check(page.locator('.mobile nav').is_visible(),'mobile nav');page.locator('.mobile nav a').first.focus();page.keyboard.press('Escape');check(not page.locator('.mobile nav').is_visible(),'escape closes mobile menu');check(page.locator('.mobile summary').evaluate('(x)=>x===document.activeElement'),'mobile menu restores focus');page.locator('.mobile summary').click();page.locator('.mobile nav a[href="/lab/"]').click();page.wait_for_url('**/lab/');check(page.url.endswith('/lab/'),'mobile lab nav');
 page.set_viewport_size({'width':1440,'height':900});page.goto(BASE+'/');page.keyboard.press('Tab');check(page.locator('.skip').evaluate('(x)=>x===document.activeElement'),'skip link keyboard');check(page.evaluate("getComputedStyle(document.documentElement).scrollBehavior==='auto'"),'reduced motion');
 # normal motion and no-JS resilience
 ctx2=b.new_context(viewport={'width':1440,'height':900},reduced_motion='no-preference');p2=ctx2.new_page();p2.on('pageerror',lambda err:errors.append('Motion JavaScript exception: '+str(err)));p2.goto(BASE+'/lab/');p2.locator('#run-workspace').click();p2.wait_for_function("document.querySelector('#ws-status').textContent.includes('complete')");check(not p2.locator('#run-workspace').is_disabled(),'animated workspace completes');p2.goto(BASE+'/');p2.locator('[data-category]').first.scroll_into_view_if_needed();p2.locator('[data-category]').first.hover();p2.wait_for_timeout(600);check(p2.locator('[data-category]').first.evaluate("e=>new DOMMatrix(getComputedStyle(e).transform).m42 < -2"),'card hover lift');p2.emulate_media(reduced_motion='reduce');p2.wait_for_function("document.documentElement.dataset.motion==='off'");check(p2.evaluate("getComputedStyle(document.documentElement).scrollBehavior==='auto'"),'system reduced motion');check(p2.locator('[data-category]').first.evaluate("e=>getComputedStyle(e).transform==='none'"),'reduced motion disables card lift');p2.reload();check(p2.evaluate("document.documentElement.dataset.motion==='off'"),'system setting honored after reload');
 check_approved_motion(b)
 # screenshots of actual generated site, motion disabled
 out=ROOT/'.playwright'/'screenshots';out.mkdir(parents=True,exist_ok=True);page.goto(BASE+'/');page.screenshot(path=str(out/'desktop.png'),full_page=False);page.goto(BASE+'/lab/');page.screenshot(path=str(out/'lab.png'),full_page=False);page.set_viewport_size({'width':390,'height':844});page.goto(BASE+'/');page.screenshot(path=str(out/'mobile.png'),full_page=False);page.goto(BASE+'/work/renewgrid/');page.screenshot(path=str(out/'case-mobile.png'),full_page=False);page.goto(BASE+'/notes/');page.screenshot(path=str(out/'notes-mobile.png'),full_page=False);page.set_viewport_size({'width':1440,'height':900});page.screenshot(path=str(out/'notes.png'),full_page=False);
 c3=b.new_context(java_script_enabled=False);p3=c3.new_page();p3.goto(BASE+'/');check(p3.locator('h1').is_visible(),'no-JS main content');check(p3.locator('a[href="/work/"]').first.is_visible(),'no-JS navigation');check(p3.locator('#work .journey').is_visible(),'no-JS workflow illustration');check(p3.locator('.hero #workspace-panel').is_visible(),'no-JS workspace example');p3.goto(BASE+'/work/');check(p3.locator('[data-category]:visible').count()==4,'no-JS can access all projects');b.close()
 print(f'{count} browser assertions, {len(errors)} failures');print(json.dumps(metrics,indent=2));
 if errors:print('\n'.join(errors));sys.exit(1)
