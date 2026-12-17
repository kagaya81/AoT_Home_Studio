import { build } from 'esbuild'; import fs from 'fs'; import path from 'path';
const pub='pub', S={}; const walk=d=>{for(const f of fs.readdirSync(path.join(pub,d))){const p=path.join(d,f); fs.statSync(path.join(pub,p)).isDirectory()?walk(p):/webp|bin|json/.test(f)&&(S[p]=fs.statSync(path.join(pub,p)).size)}}; walk('.');
const mats=['d1','d3f'].flatMap(u=>Object.values(JSON.parse(fs.readFileSync(`pub/${u}/unit.json`)).mats)); const used=new Set(mats.map(m=>m.tex).filter(Boolean).map(t=>`t/${t}.webp`)); for(const k in S) if(k.startsWith('t/')&&!used.has(k)){console.log('drop',k);fs.unlinkSync(path.join(pub,k));delete S[k]}
await build({entryPoints:['main.js'],bundle:true,minify:true,format:'esm',target:'es2022',outfile:'pub/app.js',define:{'__SIZES__':JSON.stringify(S)},legalComments:'none'});
fs.copyFileSync('index.src.html','pub/index.html'); console.log(Object.values(S).reduce((a,b)=>a+b)/1e6,'MB assets', fs.statSync('pub/app.js').size/1e6);
