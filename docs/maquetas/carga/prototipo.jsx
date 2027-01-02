import {createRoot} from 'react-dom/client'
import {createPortal} from 'react-dom'
import {useState,useEffect,useRef} from 'react'
import {ArrowLeft,ArrowRight,Check,CheckCircle2,AlertCircle,ChevronRight,ChevronDown,ChevronLeft,FileText,Building2,House,Trees,LandPlot,MapPin,ImagePlus,Images,ClipboardCheck,HelpCircle,LayoutGrid,Save,SaveAll,LockKeyhole,Eye,UserRound,Menu,RotateCcw,X,Send,Star,Trash2,MapPinned,KeyRound,Clock3,Info,Plus,ShieldCheck,UploadCloud,FilePenLine,Expand,Camera,Layers3,Search,TriangleAlert,FolderOpen,Scan,Map as MapIcon,Store,Circle,NotebookPen} from 'lucide-react'
const scenarios={inicio:'Nueva propiedad',datos:'Datos para la revisión',ubicacion:'Ubicación de la propiedad',fotos:'Fotos y portada',pendientes:'Completar pendientes',revision:'Revisión y permisos',encargado:'Permiso del encargado',enviada:'Ficha en revisión',borradores:'Retomar un borrador',lote:'Confirmar la fracción',error:'Corregir un error de carga',publicada:'Publicación aprobada'}
const init={ref:'',tipo:'Campo',op:'Venta',nombre:'',zona:'',sup:'',terreno:'',modo:'Pendiente',moneda:'USD',base:'total',precio:'',ubic:false,loteo:'',num:'',nuevo:'',parte:false,confirmada:false,estado:'Borrador',permiso:false,sol:false,fotos:[],guardado:'',detalles:'',uso:'',agua:'',acceso:'',mejoras:'',financiacion:''}
const sample={...init,ref:'CA-014',nombre:'Campo Los Aromos',zona:'Las Acacias, Tandil',sup:'36,1',modo:'Informado',precio:'2500',base:'ha',guardado:'en esta sesión'}
const jpgs=[{id:'campo',name:'Potrero principal',src:'assets/campo.jpg',state:'ok',use:true},{id:'casa',name:'Casa de campo',src:'assets/casa.jpg',state:'ok',use:true}]
const stages=['Datos','Ubicación','Fotos','Revisión']
const units=t=>t==='Campo'?'ha':'m²'
const fmt=x=>Number(x).toLocaleString('es-AR',{maximumFractionDigits:4})
function num(s){return /^(?:\d+|\d{1,3}(?:\.\d{3})+)(?:,\d+)?$/.test(s.trim())?Number(s.replaceAll('.','').replace(',','.')):NaN}
const title=d=>d.nombre.trim()||d.tipo+' en '+d.op.toLowerCase()
const inPilot=d=>['Campo','Lote','Casa'].includes(d.tipo)
const used=d=>d.fotos.filter(f=>f.state==='ok'&&f.use)
const cost=d=>d.modo==='Informado'?(num(d.precio)>0?d.moneda+' '+fmt(num(d.precio))+(d.base==='ha'?' por ha':' en total'):'Importe pendiente'):d.modo==='Pendiente'?'Precio pendiente':'A consultar'
const amount=d=>d.modo==='Informado'&&d.base==='ha'&&num(d.sup)>0&&num(d.precio)>0?d.moneda+' '+fmt(Math.round(num(d.sup)*num(d.precio)*100)/100):''
function todo(d){return [!inPilot(d)&&['Tipo fuera del piloto','list'],!d.nombre.trim()&&['Nombre','nombre'],!d.zona.trim()&&['Paraje o zona','zona'],!(num(d.sup)>0)&&['Superficie','sup'],(d.modo==='Pendiente'||d.modo==='Informado'&&!(num(d.precio)>0))&&['Precio','modo'],d.tipo==='Lote'&&!d.confirmada&&['Confirmación de la fracción','lote']].filter(Boolean)}
function example(s){
 let d={...sample, fotos:[]},page=Object.keys(scenarios).includes(s)?s:'inicio'
 let role='Vendedora'
 if(page==='inicio')d={...init}
 if(['fotos','revision','encargado','enviada','publicada','error'].includes(page))d.fotos=jpgs.map(x=>({...x}))
 if(page==='pendientes'){d.zona='';d.precio='';d.modo='Pendiente';page='revision'}
 if(page==='ubicacion')d.ubic=true
 if(page==='fotos')d.fotos[1]={...jpgs[1],state:'wait',use:false}
 if(page==='error'){page='fotos';d.fotos.push({id:'err',name:'Entrada.webp',state:'fail',msg:'Formato no admitido. Elegí JPG o PNG.'})}
 if(page==='lote'){page='ubicacion';role='Encargado';d={...d,ref:'LT-007',tipo:'Lote',parte:true,loteo:'Las Acacias',num:'7',nombre:'Lote 7 · Las Acacias',sup:'1200',modo:'A consultar',precio:'',base:'total'}}
 if(page==='encargado'){page='revision';role='Encargado';d.sol=true}
 if(['enviada','publicada'].includes(page)){d.estado=page==='enviada'?'En revisión':'Publicada';d.permiso=true;role='Encargado';page='revision'}
 if(page==='borradores'){d.modo='Pendiente';d.base='total';d.precio='';d.fotos=[jpgs[0]]}
 return {d,page,role}
}
const read=()=>{try{const rec=JSON.parse(sessionStorage.getItem('maquetaIR1'));if(rec?.d?.fotos)rec.d.fotos=rec.d.fotos.filter(f=>!f.local);return rec}catch{return null}}
const first=location.hash?example(location.hash.slice(1)):read()||example('inicio')
function Panel({children,cls=''}){return <section className={'box '+cls}>{children}</section>}
function Modal({name,close,children}){const ref=useRef(null);useEffect(()=>{ref.current.showModal()},[]);return <dialog ref={ref} onCancel={e=>{e.preventDefault();close()}} aria-label={name}><div className="row between"><h2>{name}</h2><button className="icon" aria-label="Cerrar" onClick={close}><X/></button></div>{children}</dialog>}
function Scene(){return <svg className="land" viewBox="0 0 400 140" aria-hidden="true" preserveAspectRatio="xMidYMid slice">
<rect width="400" height="140" fill="#eef7f1"/><circle cx="309" cy="46" r="23" fill="#f7dda0"/><path d="M0 77Q52 22 143 72T309 62T414 69V160H0" fill="#c9e4d0"/><path d="M0 86Q119 28 249 94L400 70V156H0" fill="#aad3b7"/><path d="M0 109 Q85 61 217 98Q332 132 417 85 V150H0Z" fill="#76af8b"/><path d="M126 143Q242 64 400 87V147" fill="#50946d"/>
<g fill="#367654">{[65,80,96,281,352,367].map((x,i)=><g key={x} transform={'translate('+x+' '+(i===3?83:91)+')'}><ellipse cy="-17" ry={16+i%3*6} rx="6.4"/><path d="M-1 -15H1V6H-1Z"/></g>)}</g>
<path d="M163 83V62L179 51H220L237 65V87Z" fill="#fffef7"/><path d="M157 64L177 48H221L241 64H197L177 53L164 64Z" fill="#266547"/><path fill="#417956" d="M171 83V69H183V83M199 69H206V76H199M218 69H225V76H218"/><path d="M0 84Q124 65 247 99L298 143H0Z" fill="#78b18b"/><path d="M142 142Q280 70 400 87V151" fill="#50946d"/><g fill="none" stroke="#cbe5c4" strokeWidth="2" opacity=".65"><path d="M0 105Q99 75 201 93M0 121Q91 83 186 98M20 143Q98 92 172 103M63 144Q129 101 157 108"/><path d="M211 142Q258 100 386 90M276 145Q296 113 408 92M328 146Q346 115 400 108"/></g></svg>}
function App(){
 const [d,set]=useState(first.d),[saved,cache]=useState(first.d.guardado?first.d:null),[page,move]=useState(first.page),[role,as]=useState(first.role)
 const [modal,show]=useState(''),[err,error]=useState({}),[evidence,proof]=useState(''),[notice,say]=useState(''),[pending,queue]=useState(null),[target,pick]=useState(null),[drag,over]=useState(false)
 const mgr=role==='Encargado',created=!!saved,step=page==='inicio'?0:stages.map(s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')).indexOf(page),dirty=JSON.stringify(d)!==JSON.stringify(saved||init),locked=d.estado!=='Borrador',photos=used(d),missing=todo(d),only=page==='borradores',wait=d.fotos.filter(f=>['wait','ask'].includes(f.state))
 function persist(x,p=page,r=role){try{sessionStorage.setItem('maquetaIR1',JSON.stringify({d:x,page:p,role:r}))}catch{}}
 function focus(id){setTimeout(()=>{const el=document.getElementById(id);el?.focus({preventScroll:true});el?.scrollIntoView({block:'center'})},70)}
 function setD(obj){set(old=>({...old,...obj,...(old.permiso?{permiso:false,sol:false}:{})}));error({});say('')}
 function go(p,msg='',id){move(p);show('');error({});say(msg);window.scrollTo(0,0);if(id)focus(id)}
 function close(){show('');proof('');pick(null)}
 function load(s){let ex=example(s);set(ex.d);cache(ex.d.guardado?ex.d:null);as(ex.role);go(ex.page);persist(ex.d,ex.page,ex.role);if(location.hash)history.replaceState(null,'',location.href.split('#')[0])}
 useEffect(()=>{const h=()=>load(location.hash.slice(1));window.addEventListener('hashchange',h);return()=>window.removeEventListener('hashchange',h)},[])
 useEffect(()=>{const guard=e=>{if(dirty){e.preventDefault();e.returnValue=''}};window.addEventListener('beforeunload',guard);return()=>window.removeEventListener('beforeunload',guard)},[dirty])
 function verify(){const es={}
  if(!created){
   if(!/^[A-Z0-9]+(-[A-Z0-9]+)*$/.test(d.ref)||d.ref.length>40)es.ref='Escribí una referencia como CA-014, sin espacios.'
   if(d.tipo==='Lote'&&d.parte){if(!d.loteo)es.loteo='Elegí un loteo.';if(d.loteo==='otro'&&!d.nuevo.trim())es.nuevo='Ingresá el nombre del loteo.';if(!d.num.trim())es.num='Indicá el número de lote.'}
  }
  for(const k of ['sup','terreno','precio'])if((k!=='precio'||d.modo==='Informado')&&(k==='precio'||d[k])&&(!(num(d[k])>0)||!Number.isFinite(num(d[k]))||k==='precio'&&d[k].split(',')[1]?.length>2))es[k]=k==='precio'?'Ingresá un importe positivo con hasta dos decimales.':'Usá un número positivo, por ejemplo 36,1.'
  if(Object.keys(es).length){error(es);focus(Object.keys(es)[0]);return false}return true}
 function commit(x=d,p=page,msg='Borrador guardado en esta pestaña.',r=role){
  if(!verify())return
  const obj={...x,guardado:new Date().toLocaleTimeString('es-AR',{hour:'2-digit',minute:'2-digit'})}
  if(location.hash)history.replaceState(null,'',location.href.split('#')[0]);set(obj);cache(obj);persist(obj,p,r);as(r);close();go(p,msg)
 }
 function leave(p,id){if(!created&&p!=='borradores')return;if(dirty){queue({p,id});show('exit')}else go(p,'',id)}
 function changeRole(r){as(r);close();say('Vista de '+r.toLowerCase()+'. Las acciones de esta maqueta son simuladas.')}
 function alterTipo(t,keep=false){setD({tipo:t,sup:keep?fmt(num(d.sup)*(t==='Campo'?.0001:10000)):'',terreno:'',base:'total',precio:'',modo:'Pendiente',parte:false,loteo:'',num:'',nuevo:''});close()}
 function choose(t){if(t===d.tipo)return;if(d.sup||d.precio||d.terreno||d.parte){pick(t);show('type')}else alterTipo(t)}
 function field(k,label,tag='Opcional',placeholder='',note='',more={}){
 return <div className={'f '+(err[k]?'invalid':'')}><label htmlFor={k}>{label} <span>{tag}</span></label><input id={k} aria-required={tag===req} value={d[k]} placeholder={placeholder} onChange={e=>setD({[k]:k==='ref'?e.target.value.toUpperCase():e.target.value,...(k==='sup'?{confirmada:false}:{})})} aria-invalid={!!err[k]} aria-describedby={err[k]||note?k+'-hint':undefined} {...more}/>{(err[k]||note)&&<small role={err[k]?'alert':undefined} id={k+'-hint'}>{err[k]||note}</small>}</div>}
 function seg(k,opts){return <div className="seg">{opts.map(v=><button key={v} aria-pressed={d[k]===v} onClick={()=>setD({[k]:v})}>{v}</button>)}</div>}
 const req='Obligatorio para guardar',send='Obligatorio para enviar',opt='Opcional'
 const act=(text,fn,icon=<ArrowRight/>,extra='')=><button className={'btn primary '+extra} onClick={fn}>{text}{icon}</button>
 const heading=(title,sub)=><div className="intro"><h2>{title}</h2><p>{sub}</p></div>
 const note=(txt,icon=<Info/>,kind='')=><div className={'callout '+kind}>{icon}<span>{txt}</span></div>
 function bottom(back,primary){return <div className="bottom">{back?<button className="btn" onClick={()=>leave(back)}><ChevronLeft/>Atrás</button>:<button className="btn" onClick={()=>commit(d,'borradores','Guardamos tu borrador. Podés retomarlo cuando quieras.')}>Guardar y salir</button>}{primary}</div>}


 function start(){return <>{heading('Identificá la propiedad','Con estos tres datos ya podés guardar un borrador.')}
 {field('ref','Referencia',req,'Ej. CA-014','Hasta 40 caracteres. Usá letras, números o guiones.',{maxLength:40,autoComplete:'off'})}
 <fieldset><legend>Tipo de propiedad <span>{req}</span></legend><div className="tiles">{[[Trees,'Campo'],[LandPlot,'Lote'],[House,'Casa']].map(([Ic,t])=><button key={t} aria-pressed={t===d.tipo} onClick={()=>choose(t)}><Ic/>{t}{t===d.tipo&&<CheckCircle2/>}</button>)}</div>
 <details open={!inPilot(d)}><summary>Otros tipos · Solo borrador</summary><div className="seg">{['Departamento','Local'].map(t=><button key={t} aria-pressed={t===d.tipo} onClick={()=>choose(t)}>{t}</button>)}</div></details></fieldset>
 {d.tipo==='Lote'&&<><label className="check"><input type="checkbox" checked={d.parte} onChange={e=>setD({parte:e.target.checked})}/>Forma parte de un loteo</label>{d.parte&&<div className="two"><div className={'f '+(err.loteo?'invalid':'')}><label htmlFor="loteo">Loteo <span>{req}</span></label><select id="loteo" value={d.loteo} onChange={e=>setD({loteo:e.target.value})}><option value="">Elegí el loteo</option><option>Las Acacias</option><option>El Molino</option><option value="otro">Crear loteo</option></select>{err.loteo&&<small>{err.loteo}</small>}</div>{field('num','Número',req,'Ej. 7')}{d.loteo==='otro'&&field('nuevo','Nombre del loteo',req)}</div>}</>}
 <fieldset><legend>Operación <span>{req}</span></legend>{seg('op',['Venta','Alquiler'])}</fieldset>
 {note('Al guardar, la referencia, el tipo y la operación quedan fijos. Revisalos antes de seguir.',<LockKeyhole/>)}
 {bottom(null,act('Crear borrador y seguir',()=>commit(d,'datos','Borrador '+d.ref+' guardado. Solo lo ve tu equipo.')))}</>}
 function detailsPage(){return <>{heading('Datos de la propiedad','Podés guardar aunque todavía falten datos para enviar.')}
 <div className="two">{field('nombre','Nombre',send,'Ej. Campo Los Aromos')}{field('zona','Paraje o zona',send,'Ej. Las Acacias, Tandil')}</div>
 {inPilot(d)?<div className="two">{field('sup',(d.tipo==='Casa'?'Superficie cubierta':'Superficie ofrecida')+' ('+units(d.tipo)+')',send,d.tipo==='Campo'?'Ej. 36,1':'Ej. 120',d.tipo==='Lote'&&saved?.confirmada?'Al cambiarla hay que confirmar la fracción otra vez.':'',{inputMode:'decimal'})}{d.tipo==='Casa'?field('terreno','Terreno (m²)',opt,'Ej. 300','',{inputMode:'decimal'}):<div className="calc"><LandPlot/><div>Equivale a<strong>{num(d.sup)>0?fmt(num(d.sup)*(d.tipo==='Campo'?10000:.0001))+(d.tipo==='Campo'?' m²':' ha'):'Sin medida'}</strong></div></div>}</div>:note('El piloto solo publica campos, casas y lotes. Este tipo admite un borrador interno.',<Info/>,'warn')}
 <fieldset id="modo" tabIndex="-1"><legend>Precio <span>{send}</span></legend>{seg('modo',['Pendiente','A consultar','Informado'])}
 {d.modo==='Informado'?<><div className="numbers"><div className="f"><label htmlFor="moneda">Moneda <span>Obligatoria</span></label><select id="moneda" value={d.moneda} onChange={e=>setD({moneda:e.target.value})}><option>USD</option><option>ARS</option></select></div>
 {field('precio','Importe',req,'Ej. 2500','',{inputMode:'decimal'})}
 <div className="f"><label htmlFor="base">Unidad de precio <span>Obligatoria</span></label><select id="base" value={d.base} onChange={e=>setD({base:e.target.value})} disabled={d.tipo==='Casa'}><option value="total">Total</option>{d.tipo!=='Casa'&&<option value="ha">Por hectárea</option>}</select></div></div>
 {amount(d)&&<div className="total"><CheckCircle2/> {fmt(num(d.sup)*(d.tipo==='Campo'?1:0.0001))} ha × {d.moneda} {fmt(num(d.precio))} <b>{amount(d)} en total</b></div>}</>:<small>{d.modo==='Pendiente'?'Guardá ahora. Para enviar, elegí «A consultar» o informá un precio.':'La ficha pública mostrará «A consultar».'}</small>}</fieldset>
 <details className="extra"><summary>Más detalles <span>Opcional</span><ChevronDown/></summary><div className="two">{field('uso','Uso actual')}{field('agua','Agua')}{field('acceso','Acceso')}{field('mejoras','Mejoras')}{field('financiacion','Financiación')}</div><label className="f">Descripción pública <span>Opcional</span><textarea value={d.detalles} onChange={e=>setD({detalles:e.target.value})}/></label></details>
 {bottom('borradores',act('Guardar y continuar',()=>commit(d,'ubicacion')))}</>}
 function place(){return <>{heading('Ubicación de la propiedad','Elegí qué ubicación querés que vean los interesados.')}
 {d.tipo==='Lote'&&<div className="wbox"><h3>Fracción del lote · Obligatoria para enviar</h3>{mgr?<label className="check"><input type="checkbox" disabled={!(num(d.sup)>0)} checked={d.confirmada} onChange={e=>setD({confirmada:e.target.checked})}/>Confirmo la fracción de {d.sup||'—'} m² que se ofrece.</label>:<p>{d.confirmada?'El encargado confirmó la fracción.':'El encargado debe confirmar la fracción para poder enviar.'}</p>}<small>Podés confirmarla sin dibujar el contorno.</small></div>}
 <div className="location"><MapPin/><div><small>Paraje o zona · Obligatorio para enviar</small><strong>{d.zona||'Sin completar'}</strong></div><button className="link" onClick={()=>leave('datos','zona')}>Editar</button></div>
 <fieldset><legend>Mapa público <span>Opcional</span></legend>
 <div className="seg"><button aria-pressed={!d.ubic} onClick={()=>setD({ubic:false})}>Solo el paraje</button><button aria-pressed={d.ubic} onClick={()=>setD({ubic:true})}>Zona aproximada</button></div></fieldset>
 {d.ubic&&<div className="map" role="img" aria-label="Zona aproximada de ejemplo"><div className="area"><MapPin/></div><span>Mapa de ejemplo</span></div>}
 {note(d.ubic?'El visitante verá una zona aproximada, sin indicaciones para llegar.':'El visitante verá solo el nombre del paraje. Podés seguir sin mapa.',<Eye/>)}
 <details className="extra"><summary><LockKeyhole/>Datos privados del equipo <ChevronDown/></summary><p>El punto exacto y la entrada son opcionales y quedan fuera de la ficha pública. El mapa mostrado es ilustrativo.</p></details>
 {bottom('datos',act(d.ubic||d.confirmada?'Guardar y continuar':'Seguir sin mapa',()=>commit(d,'fotos')))}</>}
 function editFoto(id,patch){setD({fotos:d.fotos.map(f=>f.id===id?{...f,...patch}:f)})}
 function evidenceModal(f,action){proof('');pick(f);show(action)}
 function upload(files,replace=null){if(!files.length)return
 const more=Array.from(files).map((file,i)=>{const msg=!['image/png','image/jpeg'].includes(file.type)?'Formato no admitido. Elegí JPG o PNG.':file.size>10485760?'Supera los 10 MB. Elegí una copia más liviana.':''
 return {id:Date.now()+'-'+i,name:file.name,src:msg?'':URL.createObjectURL(file),local:true,state:msg?'fail':'wait',msg,use:false}})
 setD({fotos:[...d.fotos.filter(f=>f.id!==replace),...more]})
 }
 function picker(label,id){return <label className="link pick">{label}<input aria-label={label} type="file" accept="image/jpeg,image/png" multiple={!id} onChange={e=>{upload(e.target.files,id);e.target.value=''}}/></label>}
 function photosPage(){let others=d.fotos.filter(f=>!f.use||f.state!=='ok');return <>{heading('Fotos de la propiedad','Solo se muestran archivos de '+d.ref+'. Podés seguir sin fotos.')}
 <div className={'drop '+(drag?'isover':'')} onDragOver={e=>{e.preventDefault();over(true)}} onDragLeave={()=>over(false)} onDrop={e=>{e.preventDefault();over(false);upload(e.dataTransfer.files)}}><UploadCloud/><div><strong>{picker('Elegí fotos')}<span className="wide"> o arrastralas acá</span></strong><small>JPG o PNG · Hasta 10 MB por foto</small></div><button className="btn sm" onClick={()=>{let a=jpgs.filter(j=>!d.fotos.some(f=>f.id===j.id));if(!a.length){say('Las dos fotos de ejemplo ya están cargadas.');return}setD({fotos:[...d.fotos,...a.map(f=>({...f,use:false,state:'wait'}))]})}}>Usar ejemplo</button></div>
 <div className="sectiontitle"><h3>En la ficha</h3><small>{photos.length} de 30 elegidas</small></div>
 {photos.length===0?<p className="empty">Todavía no elegiste una portada. Agregá una foto autorizada para empezar.</p>:photos.map((f,i)=><div key={f.id} className="photo"><img src={f.src} alt={f.name}/><div className="desc"><b>{f.name}</b>{!i?<span className="tag"><Star/>Portada</span>:<button className="link" onClick={()=>setD({fotos:[f,...d.fotos.filter(x=>x!==f)]})}>Hacer portada</button>}<small>{saved?.fotos?.filter(x=>x.use)[i]?.id===f.id?'Guardada':'Falta guardar'}</small></div><div className="photoact">{i>0&&<button className="link" onClick={()=>{const fs=[...photos];[fs[i-1],fs[i]]=[fs[i],fs[i-1]];setD({fotos:[...fs,...others]})}}>Subir posición</button>}<button className="link" aria-label={'Quitar '+f.name+' de esta ficha'} onClick={()=>editFoto(f.id,{use:false})}>Quitar de la ficha</button>{mgr&&<button className="link red" onClick={()=>evidenceModal(f,'revoke')}>Revocar permiso</button>}</div></div>)}
 {others.length>0&&<><div className="sectiontitle"><h3>Sin agregar</h3><small>{others.length} {others.length===1?'archivo':'archivos'}</small></div>{others.map(f=><div key={f.id} className="photo">{f.src?<img src={f.src} alt={f.name}/>:<AlertCircle className="red"/>}<div className="desc"><b>{f.name}</b><span className={'tag '+(f.state==='ok'?'':f.state==='fail'||f.state==='rev'?'red':'ochre')}>{({wait:'Falta permiso',ask:'Permiso solicitado',ok:'Autorizada',rev:'Permiso revocado',fail:'Error de carga'})[f.state]}</span><small>{f.msg||({wait:'El encargado debe autorizarla.',ask:'En espera del encargado.',ok:'Lista para agregar.',rev:'Ya no se puede usar.'})[f.state]}</small></div>
 <div className="photoact">{f.state==='ok'?<><button className="btn sm" disabled={photos.length>=30} onClick={()=>editFoto(f.id,{use:true})}>Agregar a la ficha</button>{mgr&&<button className="link red" onClick={()=>evidenceModal(f,'revoke')}>Revocar permiso</button>}</>:f.state==='fail'?picker('Reintentar',f.id):f.state!=='rev'&&(mgr?<button className="btn sm" onClick={()=>evidenceModal(f,'auth')}>Autorizar</button>:f.state==='wait'?<button className="btn sm" onClick={()=>editFoto(f.id,{state:'ask'})}>Pedir permiso</button>:<button className="link" onClick={()=>changeRole('Encargado')}>Ver como encargado</button>)}</div></div>)}</>}
 {wait.length>0&&<small>Una foto subida se agrega a la ficha después de autorizarla y elegirla.</small>}
 {bottom('ubicacion',act(dirty||photos.length?'Guardar y revisar':'Seguir sin fotos',()=>commit(d,'revision',photos.length?'Selección guardada. Revisá la portada.':'Borrador guardado sin fotos.')))}</>}


 function review(){
 const items=[['Datos de la propiedad',d.tipo+' en '+d.op.toLowerCase()+' · '+(d.sup?d.sup+' '+units(d.tipo):'Sin superficie')+' · '+cost(d),'datos'],['Ubicación',d.zona?d.zona+(d.ubic?' · Zona aproximada':' · Sin mapa'):'Sin paraje','ubicacion'],['Fotos',photos.length?photos.length+' en la ficha · Portada elegida':'Sin fotos · Opcional','fotos'],['Permiso de difusión',d.permiso?'Registrado por el encargado':d.sol?'Esperando al encargado':'Falta el permiso del propietario','']]
 const hold=missing.length>0
 return <>{heading(locked?d.estado==='Publicada'?'Ficha publicada':'Ficha en revisión':'Revisá la ficha',locked?d.estado==='Publicada'?'Publicación simulada. Los datos de la maqueta siguen en este dispositivo.':'El encargado puede aprobarla o devolverla para hacer cambios.':'Comprobá los datos y los permisos antes de enviar.')}
 {hold&&<div className="wbox"><h3>Para poder enviar</h3>{missing.map(([t,id])=><button className="fix" key={id} onClick={()=>id==='lote'?leave('ubicacion'):id==='list'?leave('borradores'):leave('datos',id)}><AlertCircle/>{t}<span>{id==='lote'?'Ir a Ubicación':id==='list'?'Volver':'Completar'} <ChevronRight/></span></button>)}</div>}
 {items.map(([t,desc,p],i)=><div className="item" key={t}>{(i===3?!d.permiso:i===0?missing.some(m=>!['zona','lote'].includes(m[1])):i===1?(!d.zona||missing.some(m=>m[1]==='lote')):false)?<Clock3 className="ochre"/>:<CheckCircle2/>}<div><b>{t}</b><small>{desc}</small></div>{p&&!locked&&<button className="link" onClick={()=>go(p)}>{i===2?'Ver fotos':'Editar'}</button>}</div>)}
 {!hold&&!locked&&!d.permiso&&note(mgr?'Registrá la autorización del propietario para esta versión antes de enviarla.':d.sol?'El borrador sigue guardado. Podés volver cuando el encargado registre el permiso.':'Pedí el permiso al encargado. La ficha queda en borrador hasta que lo registre.',<ShieldCheck/>,'warn')}
 {wait.length>0&&!locked&&<small>Quedan {wait.length} fotos sin permiso. No se incluirán en la ficha.</small>}
 {locked?<div className="bottom">{d.estado==='En revisión'&&mgr?<><button className="btn" onClick={()=>evidenceModal(null,'back')}>Devolver</button>{act('Aprobar publicación',()=>show('approve'),<Check/>)}</>:<button className="btn" onClick={()=>go('borradores')}>Volver a Propiedades</button>}</div>:bottom('fotos',hold?act('Resolver pendiente',()=>{let id=missing[0][1];if(id==='lote')go('ubicacion');else if(id==='list')go('borradores');else go('datos','',id)}):d.permiso?act('Enviar a revisión',()=>commit({...d,estado:'En revisión'},'revision','Envío simulado. La ficha todavía no es pública.'),<Send/>):mgr?act('Registrar permiso',()=>evidenceModal(null,'permission'),<ShieldCheck/>):d.sol?act('Ver como encargado',()=>changeRole('Encargado'),<UserRound/>):act('Pedir permiso',()=>commit({...d,sol:true},'revision','Pedido simulado. El borrador sigue editable.'),<Send/>))}</>}
 function preview(){return <aside><Panel cls="preview"><div className="previewhead"><Eye/>Vista previa<span className="badge">{d.ref||'Sin código'}</span></div>
 {photos.length?<img className="cover" src={photos[0].src} alt="Portada de la ficha"/>:<Scene/>}
 <div className="body"><div className="property">{title(d)}</div>
 <div className="detail"><MapPin/>{d.zona||'Paraje por completar'}</div>
 <div className="specs"><span>{d.tipo}</span><span>{d.op}</span>{num(d.sup)>0&&<span>{d.sup} {units(d.tipo)}{d.tipo==='Casa'?' cubiertos':''}</span>}</div>
 <div className="price">{amount(d)||cost(d)}{amount(d)&&<small>{cost(d)}</small>}</div>{d.detalles&&<p>{d.detalles}</p>}</div></Panel>
 {!locked&&<Panel cls="checklist"><h3>{created?'Antes de enviar':'Cómo continuar'}</h3>{created?<>{[[!missing.length,'Datos obligatorios'],[!!d.permiso,'Permiso de difusión'],[photos.length>0,'Fotos · Opcionales']].map(([on,t],i)=><button key={t} className="task" onClick={()=>leave(i===2?'fotos':i||!missing.length?'revision':missing[0][1]==='lote'?'ubicacion':'datos',i?'':missing[0]?.[1])}>{on?<CheckCircle2/>:<Circle/>}{t}<ChevronRight/></button>)}</>:<p>Guardá el borrador para habilitar los demás pasos. Después podés completar los datos a tu ritmo.</p>}<div className="privacy"><LockKeyhole/>Visible solo para tu equipo</div></Panel>}</aside>}
 function list(){return <Panel cls="editor"><div className="row between"><h2>Mis propiedades</h2><button className="btn primary" onClick={()=>show('new')}><Plus/>Nueva propiedad</button></div>{saved?<div className="entry">{photos.length?<img src={photos[0].src} alt="Portada"/>:<Scene/>}<div><div className="row"><b>{title(d)}</b><span className="badge">{d.estado}</span></div><small>{d.ref} · {d.tipo} en {d.op.toLowerCase()} · Guardado {d.guardado}</small><p>{locked?d.estado:missing.length?'Pendiente · '+missing.map(x=>x[0]).join(', '):!d.permiso?'Pendiente · Permiso de difusión':'Lista para enviar'}</p></div>{act(!locked?'Continuar':'Ver ficha',()=>go(locked||!missing.length?'revision':missing[0][1]==='lote'?'ubicacion':'datos'))}</div>:<p>Todavía no hay borradores en esta sesión.</p>}</Panel>}
 let modalInfo={auth:'Autorizar foto',revoke:'Revocar permiso',permission:'Permiso de difusión',back:'Devolver a borrador'}
 function pop(){
 if(!modal)return null
 const dialog=(name,el)=><Modal key={modal} name={name} close={close}>{el}</Modal>
 if(modal==='menu')return dialog('Explorá las pantallas',<><p>Elegí un ejemplo. Al cambiar de escenario se reemplazan los datos de prueba de esta pestaña.</p><div className="choices">{Object.entries(scenarios).map(([id,n],i)=><button key={id} onClick={()=>load(id)}><span>{i+1}</span>{n}<ChevronRight/></button>)}</div><button className="link" onClick={()=>show('credits')}>Créditos y alcance</button></>)
 if(modal==='user')return dialog('Cambiar perfil de prueba',<><p>Los cambios y los permisos se simulan en esta pestaña.</p><div className="choices">{['Vendedora','Encargado'].map(r=><button key={r} onClick={()=>changeRole(r)}>{r}{r===role&&<Check/>}</button>)}</div></>)
 if(modal==='credits')return dialog('Acerca de la maqueta',<><p>Propuesta de diseño · Revisión 1. No hay conexión al sistema real. Usá solo datos ficticios. Las imágenes que elijas quedan en memoria hasta que recargues. El mapa es ilustrativo.</p><p>Fotos de prueba de Wikimedia Commons, tomadas de la portada del proyecto.</p><p>Caballos en un campo de Tandil · Horacio_Fernandez · CC BY 3.0.</p><p>Casa de campo en Tandil · ezarate · CC BY-SA 4.0.</p><small>Tipografía Figtree · Iconos Lucide. Créditos completos en el anexo.</small></>)
 if(modal==='new')return dialog('Empezar otra ficha',<><p>Esta maqueta guarda una sola ficha de ejemplo por pestaña. Se reemplazará la actual.</p>{act('Empezar de nuevo',()=>load('inicio'))}</>)
 if(modal==='exit')return dialog('¿Guardamos los cambios?',<><p>Si salís sin guardar, se perderán los cambios de esta pantalla.</p><div className="stack">{act('Guardar y seguir',()=>{close();commit(d,pending.p);if(pending.id)focus(pending.id)})}<button className="btn" onClick={close}>Seguir editando</button><button className="link red" onClick={()=>{set(saved||init);go(pending.p)}}>Descartar cambios</button></div></>)
 if(modal==='type')return dialog('Revisá las unidades',<><p>Vas a cambiar de {d.tipo} a {target}. Se quitarán las medidas, el precio y el loteo que ya no correspondan.</p><div className="stack">{num(d.sup)>0&&[d.tipo,target].every(t=>['Lote','Campo'].includes(t))&&act('Convertir a '+fmt(num(d.sup)*(target==='Campo'?.0001:10000))+' '+units(target),()=>alterTipo(target,true))}<button className="btn" onClick={()=>alterTipo(target)}>Cambiar y volver a ingresar los datos</button><button className="link" onClick={close}>Cancelar</button></div></>)
 if(modal==='approve')return dialog('¿Aprobar esta versión?',<><p>{d.ref} · {title(d)}. La aprobación es una simulación. No se publica ningún dato real.</p>{act('Simular aprobación',()=>commit({...d,estado:'Publicada'},'revision','Publicación simulada.'),<Check/>)}</>)
 if(modalInfo[modal])return dialog(modalInfo[modal],<><p>{d.ref} · {title(d)}</p>{target&&<div className="photo"><img src={target.src} alt={target.name}/><b>{target.name}</b></div>}
 <p>{modal==='revoke'?'La revocación afecta a todas las versiones que usan esta foto.':modal==='back'?'Explicá qué tiene que corregir el equipo.':'Dejá una constancia ficticia para esta '+(target?'foto.':'versión de la ficha.')}</p>
 <label className="f">{['revoke','back'].includes(modal)?'Motivo':'Constancia del permiso'} <span>Obligatorio</span><textarea autoFocus value={evidence} onChange={e=>proof(e.target.value)} placeholder="Escribí un ejemplo, sin datos reales" maxLength={500}/></label>
 <div className="bottom"><button className="btn" onClick={close}>Cancelar</button><button className="btn primary" disabled={!evidence.trim()} onClick={()=>{if(target){editFoto(target.id,{state:modal==='auth'?'ok':'rev',use:false});close()}else if(modal==='back'){commit({...d,permiso:false,sol:false,estado:'Borrador'},'datos','Ficha devuelta. '+evidence)}else commit({...d,permiso:true,sol:false},'revision','Permiso registrado para esta versión de prueba.')}}>Confirmar</button></div></>)
 }
 const labels=['datos','ubicacion','fotos','revision']
 return <>{createPortal(<><span className="demo">Maqueta</span><button className="navbutton" onClick={()=>show('menu')}><LayoutGrid/>Ver pantallas</button><button className="persona" aria-label={'Cambiar perfil. '+role} onClick={()=>show('user')}><span>{mgr?'JM':'VM'}</span><b>{role}</b><ChevronDown/></button></>,document.getElementById('nav'))}
 <main className={'wrap '+(only?'portfolio':'')}>
 {!only&&<><div className="row topline"><button className="link grey" onClick={()=>leave('borradores')}><ArrowLeft/>Propiedades</button>{created&&!locked&&<button className="link exit" onClick={()=>commit(d,'borradores','Guardamos tu borrador.')}><Save/>Guardar y salir</button>}</div>
 <div className="row heading"><h1>{created?title(d):'Nueva propiedad'}</h1><span className={'badge '+(locked?'ok':'')}>{created?d.estado:'Sin guardar'}</span>{created&&<span className="status" aria-live="polite">{dirty?<><FilePenLine/>Cambios sin guardar</>:<><SaveAll/>Guardado {d.guardado}</>}</span>}</div>
 {dirty&&saved?.permiso&&note('Al guardar estos cambios tendrás que renovar el permiso de difusión.',<ShieldCheck/>,'warn')}<nav aria-label="Pasos de carga">{stages.map((x,i)=>{let done=created&&[!missing.some(m=>m[1]!=='lote'),!!d.zona.trim()&&(d.tipo==='Lote'?d.confirmada:d.ubic||step>1),photos.length>0&& !dirty,locked][i]
 return <button key={x} className={step===i?'active':done?'done':''} aria-current={step===i?'step':undefined} disabled={(!created&&i>0)||locked&&i!==3} onClick={()=>{if(step!==i)leave(labels[i])}}><span>{done&&step!==i?<Check/>:i+1}</span>{x}</button>})}</nav></>}
 {notice&&<div className="notice" role="status"><CheckCircle2/>{notice}<button className="icon" aria-label="Cerrar aviso" onClick={()=>say('')}><X/></button></div>}
 {only?list():<div className="grid"><Panel cls="editor">{page==='inicio'?start():page==='datos'?detailsPage():page==='ubicacion'?place():page==='fotos'?photosPage():review()}</Panel>{preview()}</div>}
 <footer><span>Maqueta de InmoRural · Datos de prueba</span><button className="link grey" onClick={()=>show('credits')}>Acerca de la maqueta</button></footer></main>{pop()}</>
}
createRoot(document.getElementById('app')).render(<App/>)
