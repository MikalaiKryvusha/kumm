// One private review round. A vote is valid only for the artwork and revision
// on which it was made. The combined gallery delegates to this same writer.
// [TESTED: 2026-12-26 · revision, retry and refusal, testcases/reports/2026-12-26_komp050_gallery.md]
import {readFileSync,existsSync,mkdirSync,renameSync,writeFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';

export function readRound(root,doc,out){
 const snapshot=readFileSync(doc,'utf8');
 const catalog=snapshot.match(/const catalog='([a-f0-9]{64})'/)?.[1];
 if(!catalog)throw Error('Missing build ID');
 const data='<script id="data" type="application/json">';
 const pos=snapshot.indexOf(data)+data.length;
 const inventory=JSON.parse(snapshot.slice(pos,snapshot.indexOf('</script>',pos)));
 const captionPath=resolve(root,'.work/icon_review',catalog+'.captions.json');
 const captions=existsSync(captionPath)?JSON.parse(readFileSync(captionPath,'utf8')):{};
 const ids=new Map(inventory.map(({key,sha,title,n})=>[key,{sha,title,n}]));
 const letters=new Map(inventory.map(({key,picks})=>[key,(picks||[]).map(p=>p.k)]));
 if(!ids.size||ids.size!==inventory.length)throw Error('Missing or duplicated icon');
 const saved=existsSync(out)?JSON.parse(readFileSync(out,'utf8')):{
  document:'KrinikOblivionIcons',catalog,by:'Николай',total:ids.size,choices:{}
 };
 if(saved.catalog!==catalog||!saved.choices||Object.keys(saved.choices).some(k=>ids.get(k)?.sha!==saved.choices[k].sha))
  throw Error('A different review already exists. Keep it and start the new review under another file name.');
 mkdirSync(dirname(out),{recursive:true});
 const artwork=new Map();
 const index=inventory.map(({image,old,arm,picks,...meta},n)=>{
  const path='/art/'+catalog+'/'+n;
  const shots=[image,old,arm,...(picks||[]).map(p=>p.image)];
  const unique=[...new Set(shots.filter(Boolean))];
  artwork.set(path,Buffer.from(JSON.stringify({unique,slots:shots.map(s=>unique.indexOf(s))})));
  const caption=captions[meta.key];
  if(caption?.sha===meta.sha){
   if(caption.title===null)meta.title='Общий значок';
   else if(meta.names.includes(caption.title))meta.title=caption.title
  }
  return {...meta,path,old:!!old,arm:!!arm,picks:picks?.map(({image,...p})=>p)}
 });
 return {catalog,ids,letters,saved,out,index,artwork,
  heading:snapshot.match(/<title>.*?<\/title>|<h1>.*?<\/h1>|^const sets=.*$/gm)||[]};
}

export function saveVote({catalog,ids,letters,saved,out},row,send){
 if(row?.catalog&&row.catalog!==catalog)return send(410,{});
 const item=ids.get(row?.key);
 if(!item||row.catalog!==catalog||row.sha!==item.sha||!['yes','no',''].includes(row.choice)||typeof row.comment!=='string'||row.comment.length>4000||!Number.isSafeInteger(row.revision))return send(400,{});
 const pick=row.pick||'';
 if(pick&&(row.choice!=='yes'||!letters.get(row.key).includes(pick)))return send(400,{});
 const old=saved.choices[row.key]||{revision:0,choice:'',comment:''};
 if(old.choice===row.choice&&old.comment===row.comment&&(old.pick||'')===pick)return send(200,{revision:old.revision});
 if(row.revision!==old.revision)return send(409,{conflict:old});
 const at=new Date().toISOString();
 const next={...item,choice:row.choice,comment:row.comment,...(pick?{pick}:{}),revision:old.revision+1,at};
 const image={...saved,at,choices:{...saved.choices,[row.key]:next}};
 try{
  writeFileSync(out+'.tmp',JSON.stringify(image,null,1)+'\n',{encoding:'utf8',flush:true});
  renameSync(out+'.tmp',out);
  Object.assign(saved,image);send(200,{revision:next.revision})
 }catch(error){console.error('Cannot save',error.code);send(503,{})}
}
