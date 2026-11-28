const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--autoplay-policy=no-user-gesture-required']});
const p=await b.newPage({viewport:{width:1080,height:1920}});const errs=[];p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/site/index.html');await p.waitForTimeout(2500);
await p.addStyleTag({content:'.wrap{display:block;max-width:none;padding:0}.wrap>div:last-child,.controls{display:none}.stage{width:1080px;border-radius:0}.big{display:none}'});
const [lang,...ts]=process.argv.slice(2);
for(const t of ts){await p.evaluate(([t,l])=>window.__seekRender(+t,l,'yt'),[t,lang]);await p.waitForTimeout(120);await (await p.$('#stage')).screenshot({path:`shots3/${lang}_${t}.jpg`,quality:70});}
console.log(errs.slice(0,10).join('\n')||'no errors');await b.close();})();
