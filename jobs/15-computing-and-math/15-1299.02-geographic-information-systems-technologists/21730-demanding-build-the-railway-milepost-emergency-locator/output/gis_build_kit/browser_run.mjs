// Opens the locator in Edge or Chrome, types each line into the box, presses Enter, and prints what came back.
//   node browser_run.mjs  LOCATOR_HTML  LINES_JSON  [BROWSER_PATH]     (Node 22 or later)
import {spawn} from 'node:child_process';import {readFileSync,mkdtempSync} from 'node:fs';import {tmpdir} from 'node:os';import {join,resolve} from 'node:path';import {pathToFileURL} from 'node:url';
const [,,html,lines,exe='google-chrome']=process.argv,list=JSON.parse(readFileSync(lines));
const b=spawn(exe,['--headless=new','--no-sandbox','--remote-debugging-port=0','--user-data-dir='+mkdtempSync(join(tmpdir(),'loc')),'--window-size=1920,1080','about:blank'],{stdio:['ignore','ignore','pipe']});
const ws=await new Promise(r=>{let s='';b.stderr.on('data',d=>{s+=d;const m=s.match(/ws:\/\/127\.0\.0\.1:(\d+)/);if(m)r(m[1]);});});
const tab=(await (await fetch(`http://127.0.0.1:${ws}/json`)).json()).find(t=>t.type==='page');
const s=new WebSocket(tab.webSocketDebuggerUrl);await new Promise(r=>s.onopen=r);let id=0;const wait=new Map(),errs=[];
s.onmessage=e=>{const m=JSON.parse(e.data);if(m.id)wait.get(m.id)(m);else if(m.method==='Runtime.exceptionThrown')errs.push(m.params.exceptionDetails.exception?.description);};
const send=(method,params={})=>new Promise(r=>{wait.set(++id,m=>{if(m.error)throw Error(JSON.stringify(m.error));r(m.result);});s.send(JSON.stringify({id,method,params}));});
const ev=async x=>{const r=await send('Runtime.evaluate',{expression:x,returnByValue:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description);return r.result.value;};
await send('Runtime.enable');await send('Page.enable');await send('Page.navigate',{url:pathToFileURL(resolve(html)).href});
for(let i=0;i<100&&!await ev('document.readyState==="complete"&&typeof locate==="function"&&!!window.mapState');i++)await new Promise(r=>setTimeout(r,50));
const key=async(k,c)=>{for(const type of['keyDown','keyUp'])await send('Input.dispatchKeyEvent',{type,key:k,code:k,windowsVirtualKeyCode:c,...(k==='Enter'&&type==='keyDown'?{text:'\r'}:{})});};
const out=[];
for(const t of list){await key('Escape',27);await send('Input.insertText',{text:t});await key('Enter',13);
  out.push(await ev('({typed:document.getElementById("q").value,...JSON.parse(JSON.stringify(window.lastResult)),screen:document.getElementById("out").innerText})'));}
const notes=await ev('SIGN');const posts={};for(const g of notes)if(g.st!==null)(posts[g.sub+g.n]??=[]).push(g.st);
process.stdout.write(JSON.stringify({results:out,posts,errors:errs}),()=>{s.close();b.kill();process.exit(0);});
