// Laboratorio de lectura. Sólo geometrías sintéticas en la red privada de Compose.
import { Client, Pool } from 'pg';
import { createClient } from 'redis';
import { performance } from 'node:perf_hooks';
import assert from 'node:assert/strict';

const mode=process.argv[2]||'base';
const pg=new Client({host:'datos',user:'ensayo',database:'pruebas',password:'solo-laboratorio-efimero',connectionTimeoutMillis:2000});
const redis=createClient({socket:{host:'cache',port:6379,connectTimeout:450,reconnectStrategy:false},disableOfflineQueue:true});
redis.on('error',()=>{});
const out={modo:mode,node:process.version,pruebas:[]}, ok=msg=>out.pruebas.push(msg);
const viewport=[-63.8,-35.9,-62.8,-34.9], special=[-63.6,-35.8,-63.58,-35.78];
const db=(s,a)=>pg.query(s,a).then(r=>r.rows);
const norm=(n)=>Math.round(n*1000)/1000;
const area='ST_Intersects(punto,ST_MakeEnvelope($2,$3,$4,$5,4326))';
const where='agencia=$1 AND disponible AND '+area;
const columns='agencia,id,precio,referencia';
const direct=(tenant,box)=>db('SELECT '+columns+' FROM muestra WHERE '+where+' ORDER BY id LIMIT 25',[tenant,...box]);
const gen=async t=>(await db('SELECT edicion FROM catalogo WHERE agencia=$1',[t]))[0].edicion;
const key=(t,g,b)=>['lab','e04','v1',t,g,'primera25',...b].join(':');
const sleep=ms=>new Promise(resolve=>setTimeout(resolve,ms));
const tryRedis=async (fn,otherwise)=>{if(!redis.isReady)return otherwise;let tm;
  try{return await Promise.race([fn(),new Promise(res=>{tm=setTimeout(()=>res(otherwise),60)})])}
  catch{return otherwise}finally{clearTimeout(tm)}
};
async function cached(t,b,afterLookup=null){
  if(!redis.isReady)return {rows:await direct(t,b),status:'bypass'};
  const g=await gen(t), k=key(t,g,b);
  const val=await tryRedis(()=>redis.get(k),undefined);
  if(val===undefined)return {rows:await direct(t,b),status:'bypass'};
  if(afterLookup)await afterLookup();
  if(val){
    let ids;try{ids=JSON.parse(val)}catch{}
    if(Array.isArray(ids)&&ids.length>0&&ids.length<=25&&ids.every((x,i)=>Number.isSafeInteger(x)&&x>0&&(!i||x>ids[i-1]))){
      const rows=await db('SELECT '+columns+' FROM muestra WHERE '+where+
        ' AND id=ANY($6::int[]) AND EXISTS (SELECT 1 FROM catalogo WHERE agencia=$1 AND edicion=$7) ORDER BY id',[t,...b,ids,g]);
      if(rows.length===ids.length)return {rows,status:'hit'};
    }
    return {rows:await direct(t,b),status:'relectura'};
  }
  const rows=await direct(t,b);
  if(rows.length)await tryRedis(()=>redis.set(k,JSON.stringify(rows.map(x=>x.id)),{EX:90}),null);
  return {rows,status:'miss'};
}
async function seed(){
  await db('CREATE EXTENSION IF NOT EXISTS postgis');
  await db('CREATE TABLE catalogo(agencia int PRIMARY KEY, edicion int NOT NULL)');
  await db('INSERT INTO catalogo VALUES (1,1),(2,1)');
  await db('CREATE TABLE muestra(agencia int, id int, precio int, disponible boolean, referencia text, punto geometry(Point,4326), resumen text, PRIMARY KEY(agencia,id), UNIQUE(agencia,referencia))');
  await db(`INSERT INTO muestra SELECT a,i, a*100000+i, true, 'c-'||i,
    ST_SetSRID(ST_MakePoint(-64+2*((i*7907)%12007)/12007.0, -36+2*((i*1013)%12007)/12007.0),4326),
    repeat('Propiedad de ensayo ',8) FROM generate_series(1,2) a CROSS JOIN generate_series(1,12000) i`);
  await db('CREATE INDEX mapa_gist ON muestra USING gist(punto)');
  await db('CREATE INDEX vigentes ON muestra(agencia,id) WHERE disponible');
  await db('ANALYZE muestra');
}
const one='SELECT referencia,precio,resumen FROM muestra WHERE agencia=1 AND disponible AND referencia=$1';
const full='SELECT json_agg(json_build_object(\'referencia\',referencia,\'precio\',precio,\'resumen\',resumen) ORDER BY id) AS lista FROM muestra WHERE agencia=1 AND disponible';
const stats=arr=>{const a=[...arr].sort((x,y)=>x-y);return {n:a.length,p50_ms:+a[Math.ceil(.5*a.length)-1].toFixed(3),p95_ms:+a[Math.ceil(.95*a.length)-1].toFixed(3)}};
async function measureDetail(){
  const a=[],b=[];let bytes=0,min=0;
  for(let i=-3;i<25;i++){
    const ref='c-'+(10000+i);
    const start=performance.now();const rows=(await db(full))[0].lista;
    const obj=rows.find(r=>r.referencia===ref);const delta=performance.now()-start;
    const t=performance.now();const fast=(await db(one,[ref]))[0];const ft=performance.now()-t;
    assert.deepEqual(obj,fast);if(i>=0){a.push(delta);b.push(ft)}
    if(!i){bytes=Buffer.byteLength(JSON.stringify(rows));min=Buffer.byteLength(JSON.stringify(fast))}
  }
  return {agregado:stats(a),referencia:stats(b),bytesJSONAgregado:bytes,bytesJSONFicha:min};
}
async function measureMap(pattern,boxes,prime){
  const a=[],c=[],st={};
  for(let i=0;i<10;i++)await direct(1,boxes[i%boxes.length]);
  if(prime)for(const b of boxes)await cached(1,b);
  for(let i=0;i<160;i++){
    const b=boxes[i%boxes.length];
    let real,test;
    for(const type of (i%2?['sql','cache']:['cache','sql'])){
      const t=performance.now();
      if(type==='sql'){real=await direct(1,b);a.push(performance.now()-t)}
      else{test=await cached(1,b);c.push(performance.now()-t);st[test.status]=(st[test.status]||0)+1}
    }
    assert.deepEqual(real,test.rows);
  }
  return {patron:pattern,sql:stats(a),conRedis:stats(c),resultados:st};
}
async function change(t,id){
 await db('BEGIN');
 try{
   await db('UPDATE muestra SET disponible=false WHERE agencia=$1 AND id=$2',[t,id]);
   await db('UPDATE catalogo SET edicion=edicion+1 WHERE agencia=$1',[t]);
   await db('COMMIT');
 }catch(e){await db('ROLLBACK');throw e}
}
async function validate(){
 let a=await cached(1,viewport),b=await cached(2,viewport);
 assert.equal(a.rows.length,25);assert.equal(b.rows.length,25);
 assert.equal(a.rows[0].id,b.rows[0].id);assert.notEqual(a.rows[0].precio,b.rows[0].precio);
 for(const t of [1,2]){const r=await cached(t,viewport);assert.equal(r.status,'hit');assert(r.rows.every(x=>x.agencia===t))}
 ok('Dos agencias con referencias iguales conservan precios distintos');
 let prev=key(1,await gen(1),viewport);const first=a.rows[0].id;
 await change(1,first);a=await cached(1,viewport);
 assert(await redis.exists(prev));assert.equal(a.status,'miss');assert(!a.rows.some(x=>x.id===first));
 assert.equal((await cached(2,viewport)).rows[0].id,first);ok('Baja en una agencia con la clave anterior todavía presente');
 const second=a.rows[0].id;
 const r=await cached(1,viewport,()=>change(1,second));
 assert.equal(r.status,'relectura');assert(!r.rows.some(x=>x.id===second));assert.deepEqual(r.rows,await direct(1,viewport));
 ok('Cambio confirmado entre leer la clave y recuperar las ofertas');
 a=await cached(1,viewport);
 const k=key(1,await gen(1),viewport);
 await redis.set(k,'texto_invalido',{EX:10});
 assert.deepEqual((await cached(1,viewport)).rows,await direct(1,viewport));ok('Entrada malformada descartada');
 await redis.pExpire(k,40);await sleep(110);
 assert.equal((await cached(1,viewport)).status,'miss');ok('Expiración y recarga desde PostGIS');
 const saved=JSON.parse(await redis.get(k));assert(saved.every(Number.isSafeInteger));assert((await redis.ttl(k))>0);
 ok('Valor con IDs enteros y vencimiento');
 await cached(1,special);
 assert.deepEqual((await cached(1,special)).rows,await direct(1,special));ok('Cambio de ventana espacial');
}
// Variante B. Guardar la edición junto a los IDs y validarla en el mismo SELECT que trae la página.
const vkey=(t,b)=>['lab','e04','v2',t,'primera25',...b].join(':');
async function fast(t,b,afterLookup=null,read=db){
 const k=vkey(t,b), val=await tryRedis(()=>redis.get(k),undefined);
 if(val===undefined)return {rows:await read('SELECT '+columns+' FROM muestra WHERE '+where+' ORDER BY id LIMIT 25',[t,...b]),status:'bypass'};
 if(afterLookup)await afterLookup();
 if(val){
   let payload;try{payload=JSON.parse(val)}catch{}
   const {ids,g}=payload||{};
   if(Number.isSafeInteger(g)&&Array.isArray(ids)&&ids.length>0&&ids.length<=25&&ids.every((x,i)=>Number.isSafeInteger(x)&&x>0&&(!i||x>ids[i-1]))){
     const rows=await read('SELECT '+columns+' FROM muestra WHERE '+where+
       ' AND id=ANY($6::int[]) AND EXISTS (SELECT 1 FROM catalogo WHERE agencia=$1 AND edicion=$7) ORDER BY id',[t,...b,ids,g]);
     if(rows.length===ids.length)return {rows,status:'hit'};
   }
 }
 const rows=await read('SELECT '+columns+', (SELECT edicion FROM catalogo WHERE agencia=$1) AS rev FROM muestra WHERE '+where+' ORDER BY id LIMIT 25',[t,...b]);
 if(rows.length)await tryRedis(()=>redis.set(k,JSON.stringify({g:rows[0].rev,ids:rows.map(x=>x.id)}),{EX:90}),null);
 return {rows:rows.map(({rev,...row})=>row),status:val?'relectura':'miss'};
}
async function compare(){
 const box=(x,y,w)=>[norm(x),norm(y),norm(x+w),norm(y+w)];
 const samples=[
   ['amplias_repetidas',Array.from({length:4},(_,i)=>box(-63.9+i*.1,-35.95,1.1))],
   ['acotadas_repetidas',Array.from({length:4},(_,i)=>box(-63.5+i*.16,-35.25,.09))],
   ['acotadas_distintas',Array.from({length:160},(_,i)=>box(-63.98+i*.01,-35.75,.09))]
 ];
 out.mapa=[];
 for(const [name,boxes] of samples){
    const duration=[[],[],[]],counts=[{},{}];
    for(let i=0;i<12;i++)await direct(1,boxes[i%boxes.length]);
    if(boxes.length===4)for(const b of boxes){await cached(1,b);await fast(1,b)}
    for(let i=0;i<160;i++){
       const b=boxes[i%boxes.length],res=[];
       for(let j=0;j<3;j++){
         const k=(i+j)%3,start=performance.now();
         const q=k===0?{rows:await direct(1,b)}:k===1?await cached(1,b):await fast(1,b);
         duration[k].push(performance.now()-start);
         if(k)counts[k-1][q.status]=(counts[k-1][q.status]||0)+1;
         res[k]=q.rows;
       }
       assert.deepEqual(res[0],res[1]);assert.deepEqual(res[0],res[2]);
    }
    out.mapa.push({patron:name,sql:stats(duration[0]),redisA:stats(duration[1]),redisB:stats(duration[2]),conteos:counts});
 }
 ok('480 comparaciones SQL frente a dos diseños de caché con filas y orden idénticos');
 const a=await fast(1,viewport),id=a.rows[0].id;
 const b=await fast(1,viewport,()=>change(1,id));assert.equal(b.status,'relectura');
 assert.deepEqual(b.rows,await direct(1,viewport));assert(!b.rows.some(r=>r.id===id));ok('Variante B descarta la versión anterior al cambiar el inventario');
 await fast(2,viewport);const r=await fast(2,viewport);assert.equal(r.status,'hit');assert(r.rows.every(x=>x.agencia===2));
 ok('Se dejó una página caliente de la agencia 2 para probar la caída de PostgreSQL');
}

try{
 await redis.connect().catch(()=>{});
 if(mode==='sin-postgres'){
    assert(redis.isReady);assert(await redis.exists(vkey(2,viewport)));
    const client=new Pool({host:'datos',user:'ensayo',database:'pruebas',password:'solo-laboratorio-efimero',connectionTimeoutMillis:1500,max:1});
    let error='',result=null,checked=false;
    try{result=await fast(2,viewport,()=>{checked=true},(s,args)=>client.query(s,args).then(r=>r.rows))}
    catch(e){error=e.code||e.message}finally{await client.end()}
    assert(checked);assert(!result);assert(error);
    out.error=error;out.ofertasEntregadas=result?.rows?.length||0;
    ok('Con clave caliente y PostgreSQL detenido, la lectura de la variante B falla sin devolver ofertas');
 }else{
    await pg.connect();
    if(mode==='base'){
      assert(redis.isReady);await seed();
      out.motor=(await db('SELECT version() AS pg,postgis_lib_version() AS postgis'))[0];
      out.redis=(await redis.info('server')).match(/redis_version:([^\r\n]+)/)[1];
      out.ficha=await measureDetail();
      const box=(x,y,w)=>[norm(x),norm(y),norm(x+w),norm(y+w)];
      out.mapa=[];
      out.mapa.push(await measureMap('amplias_repetidas',Array.from({length:4},(_,i)=>box(-63.9+i*.1,-35.95,1.1)),true));
      out.mapa.push(await measureMap('acotadas_repetidas',Array.from({length:4},(_,i)=>box(-63.5+i*.16,-35.25,.09)),true));
      out.mapa.push(await measureMap('acotadas_distintas',Array.from({length:160},(_,i)=>box(-63.98+i*.01,-35.75,.09)),false));
      ok('480 comparaciones de mapa con las mismas filas y el mismo orden');
      await validate();
    }else if(mode==='comparar'){assert(redis.isReady);await compare();
    }else if(mode==='sin-redis'){
      assert(!redis.isReady);const q=await cached(1,viewport);assert.equal(q.status,'bypass');assert.equal(q.rows.length,25);
      assert.deepEqual(q.rows,await direct(1,viewport));ok('Redis detenido al iniciar. Misma página consultada directamente en PostgreSQL');
    }else if(mode==='recuperado'){
      assert(redis.isReady);assert.equal((await cached(2,viewport)).status,'miss');assert.equal((await cached(2,viewport)).status,'hit');
      ok('Redis reiniciado vacío. Primera lectura rellena y segunda reutiliza los IDs');
    }else throw Error('Modo desconocido');
 }
 console.log(JSON.stringify(out));
}finally{if(redis.isOpen)redis.destroy();await pg.end().catch(()=>{})}
