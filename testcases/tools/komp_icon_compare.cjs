// Make a private, standalone comparison with mobile previews. Never send or modify decisions.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {chromium}=require('D:/work/ai_sandbox/KUIPS/node_modules/playwright');
const root=path.resolve(__dirname,'../..');
const read=f=>fs.readFileSync(path.join(root,f),'utf8');
const choicesPath='interviews/decisions/KrinikOblivionIcons_5.json';
const dest=path.join(root,'.work/icon_review/compare.html');
async function build(){
 const doc=read('reports/KrinikOblivionIcons_5.html');
 const raw=read(choicesPath),source=JSON.parse(raw);
 const catalog=doc.match(/const catalog='([a-f0-9]{64})'/)[1];
 assert.equal(catalog,source.catalog);
 const cards=JSON.parse(doc.split('<script id="data" type="application/json">')[1].split('</script>')[0]);
 assert.equal(cards.length,source.total);
 assert.equal(new Set(cards.map(i=>i.key)).size,cards.length);
 const titles=JSON.parse(read('.work/icon_review/'+catalog+'.captions.json'));
 const browser=await chromium.launch({channel:'chrome',headless:true});
 const items=[];
 try{
  const page=await browser.newPage();
  for(let n=0;n<cards.length;n+=12){
   const rows=cards.slice(n,n+12);
   const mini=await page.evaluate(async rows=>{
    const canvas=document.createElement('canvas'),out=[];
    canvas.width=canvas.height=112;
    const c=canvas.getContext('2d');
    for(const i of rows){
      const pics={},cache=new Map();
      for(const p of [{k:'',image:i.image},...(i.picks||[])]){
        if(!cache.has(p.image)){
          const img=new Image();img.src='data:image/webp;base64,'+p.image;await img.decode();
          c.clearRect(0,0,112,112);c.drawImage(img,0,0,112,112);
          cache.set(p.image,canvas.toDataURL('image/webp',.77).split(',')[1])
        }
        pics[p.k]=cache.get(p.image)
      }
      out.push(pics)
    }
    return out;
   },rows);
   for(const [idx,i] of rows.entries()){
     const {key,n,sha}=i,v=source.choices[key],pics=mini[idx];
     assert.equal(v.sha,sha);assert.equal(v.n,n);
     assert(!v.pick||pics[v.pick]);
     const title=titles[key]?.sha===sha?titles[key].title||i.title:i.title;
     const saved={choice:v.choice,pick:v.pick||'',comment:v.comment};
     items.push({key,n,title,sha,pics,saved})
   }
  }
 }finally{await browser.close()}
 assert.equal(read(choicesPath),raw,'server decisions changed, retry');
 const payload=JSON.stringify({catalog,items}).replaceAll('<','\\u003c');
 const html=read('tools/icon_compare.html').replace('__COMPARISON__',()=>payload);
 fs.writeFileSync(dest,html);
 const small=items.map(i=>({...i,pics:Object.fromEntries(Object.keys(i.pics).map(k=>[k,'']))}));
 const lite=read('tools/icon_compare.html').replace('__COMPARISON__',()=>JSON.stringify({catalog,items:small}).replaceAll('<','\\u003c'));
 fs.writeFileSync(path.join(path.dirname(dest),'compare-lite.html'),lite);
 console.log('Private local comparison',items.length,fs.statSync(dest).size,source.at)
}
build().catch(e=>{console.error(e);process.exitCode=1});
