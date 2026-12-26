const fs=require("node:fs"), path=require("node:path"),assert=require("node:assert/strict");
const {ZenEngine}=require("@gorules/zen-engine");
const engine=new ZenEngine();
const dir=__dirname;
async function run(){
 const casos=JSON.parse(fs.readFileSync(path.join(dir,"casos.json"),"utf8"));
 const contratos=JSON.parse(fs.readFileSync(path.join(dir,"contratos.json"),"utf8"));
 let res=[];
 for(const [nombre,reglas] of Object.entries(contratos)){
 const dec=engine.createDecision(fs.readFileSync(path.join(dir,nombre+".json")));
 for(const {id,entrada,esperado} of casos.filter(x=>x.modelo===nombre)){
 let obtenido;
 if(Object.keys(entrada).length!==Object.keys(reglas).length||!Object.entries(reglas).every(([k,vals])=>vals.includes(entrada[k])))obtenido=["INVALIDO","entrada"];
 else {let {result}=await dec.evaluate(entrada);obtenido=[result.decision,result.motivo];}
 assert.deepEqual(obtenido,esperado,id);
 res.push({id,modelo:nombre,capa:obtenido[0]==="INVALIDO"?"contrato":"ZEN",obtenido,ok:true});
 }}
 assert.equal(res.length,casos.length);
 console.log(JSON.stringify({node:process.version,plataforma:process.platform,arquitectura:process.arch,casos:res},null,2));
}
run().catch(e=>{console.error(e);process.exitCode=1});