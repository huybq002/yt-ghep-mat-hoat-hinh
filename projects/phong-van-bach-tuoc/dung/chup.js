const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{
  const [,, mode, a]=process.argv;const dir=path.resolve(__dirname);
  const b0=await chromium.launch();const p=await b0.newPage({viewport:{width:1080,height:1920}});
  p.on('pageerror',e=>console.error('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.error('CONSOLE',m.text())});
  await p.goto('file://'+dir+'/render.html');
  const imgs={};for(const k of ['o02','o03','o05','o08','o11','o12','d2','s2'])imgs[k]='data:image/jpeg;base64,'+fs.readFileSync(dir+'/../anh/'+k+'.jpg').toString('base64');
  const tim=JSON.parse(fs.readFileSync(dir+'/../am_thanh/thoi_gian.json','utf8'));
  await p.evaluate(async ([cap,im,tm])=>{await window.__init(cap,im,tm)},[JSON.parse(fs.readFileSync(dir+'/../am_thanh/phu_de.json','utf8')),imgs,tim]);
  const out=dir+'/khung';fs.mkdirSync(out,{recursive:true});
  const frames=(mode==='thu'||mode==='ds')?a.split(',').map(Number):Array.from({length:Math.ceil(tim.tong*30)},(_,i)=>i);
  for(const f of frames){
    const d=await p.evaluate(f=>{window.__draw(f);return document.getElementById('c').toDataURL('image/jpeg',.93)},f);
    fs.writeFileSync(`${out}/${mode==='thu'?'thu_':'k_'}${String(f).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'));
  }
  await b0.close();
})();
