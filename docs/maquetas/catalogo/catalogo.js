const q=s=>document.querySelector(s), app=q('#app'), modal=q('#modal')
const datos=[
['Campo Los Aromos','Tandil','Campo','Venta',36.1,90250,'CA-014',0,['campo','casa'],true],
['Casa Las Acacias','Tandil','Casa','Venta',124,150000,'CS-011',1,['casa'],false],
['Chacra El Molino','Azul','Campo','Venta',19.8,0,'CA-014',1,[],false],
['La Esperanza','Tandil','Campo','Venta',20,80000,'CA-020',0,['campo'],true],
['Lote La Loma','Balcarce','Lote','Venta',950,33500,'LO-107',0,[],false],
['El Ombú','Tandil','Campo','Alquiler',40,0,'CA-040',1,[],false],
['La Rinconada','Ayacucho','Campo','Venta',140,410000,'CA-140',0,['campo'],false],
['Campo El Ceibo','Azul','Campo','Venta',30,120000,'CA-030',0,Array.from({length:30},(_,i)=>i%2?'casa':'campo'),true]
].map(([titulo,zona,tipo,op,sup,monto,ref,ag,imgs,geo],id)=>({titulo,zona,tipo,op,sup,monto,ref,ag,imgs,geo,id}))
const agencias=['Campos del Sur','Inmobiliaria Las Lomas']
const iconos={buscar:'M20 20l-5-5 M17 10a7 7 0 1 1-14 0a7 7 0 1 1 14 0',lugar:'M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 0 1 16 0 M15 10a3 3 0 1 1-6 0a3 3 0 1 1 6 0',mapa:'M3 5l6-2 6 2 6-2v16l-6 2-6-2-6 2z M9 3v16M15 5v16',filtro:'M3 6h5m4 0h9 M3 17h10m4 0h4M12 6a2 2 0 1 1-4 0a2 2 0 1 1 4 0M17 17a2 2 0 1 1-4 0a2 2 0 1 1 4 0',flecha:'M4 12h16m-6-6 6 6-6 6',volver:'M20 12H4m6 6-6-6 6-6',foto:'M3 4h18v16H3z M3 17l5-6 5 5 3-4 5 6 M15 8h.01',chat:'M4 16a9 9 0 1 1 4 4l-5 1z M8 10h8 M8 14h5',cerrar:'M5 5l14 14M19 5 5 19',lista:'M4 6h16M4 12h16M4 18h16',ampliar:'M4 9V4h5m6 0h5v5m0 6v5h-5m-6 0H4v-5',reloj:'M21 12a9 9 0 1 1-18 0a9 9 0 1 1 18 0M12 7v5l3 2',check:'M5 12l5 5 10-11'}
function ic(key){return `<svg width="19" height="19" viewBox="0 0 24 24" stroke="currentColor" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${iconos[key]}"/></svg>`}
const escapeHTML=s=>String(s??'').replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#39;')
const fmt=n=>new Intl.NumberFormat('es-AR').format(n), precio=d=>d.monto?'USD '+fmt(d.monto):'A consultar', area=d=>fmt(d.sup)+(d.tipo==='Campo'?' ha':d.tipo==='Casa'?' m² cubiertos':' m²')
const ref=d=>d.ref+' / '+agencias[d.ag],word=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase()
const foto=(n,alt)=>`<img src="recursos/${n}.jpg" alt="${alt}">`
const empty=()=>({tipo:'',zona:'',op:'',min:'',max:'',precio:'',ag:'',desde:'',unidad:'',moneda:'USD',porha:'',mas:''})
let s=empty(),prev='#resultados',modoprev='lista',indice=0,origen=null,seleccion=0,vista='inicio'
const go=h=>{if(location.hash==='#'+h)render();else location.hash=h}
const opciones=(a,sel)=>a.map(([v,t])=>`<option value="${v}" ${String(v)===String(sel)?'selected':''}>${t}</option>`).join('')
function campo(name,title,opts,def){return `<label>${title}<select name="${name}">${opciones(opts,def??s[name])}</select></label>`}
const tipos=[['','Todos los tipos'],['Campo','Campos'],['Casa','Casas'],['Lote','Lotes']]
const oper=[['','Venta y alquiler'],['Venta','Venta'],['Alquiler','Alquiler']]
const blankPhoto=`<div class="sinFoto">${ic('foto')}Sin fotos publicadas</div>`
function card(d,small=false){return `<a class="prop ${small?'small':''}" href="#detalle-${d.id}">
${d.imgs.length?`<div class="thumb">${foto(d.imgs[0],'')}${d.imgs.length>1?`<span>${ic('foto')} ${d.imgs.length}</span>`:''}</div>`:blankPhoto}
<div class="info"><div class="meta">${d.tipo} en ${d.op.toLowerCase()}<span>${area(d)}</span></div><h3>${d.titulo}</h3>
<p class="ubic">${ic('lugar')} ${d.zona}, Buenos Aires</p><div class="importe">${precio(d)}${d.id===0?'<small>USD 2.500 / ha</small>':''}</div>
<div class="autor">${agencias[d.ag]} <span>${d.ref}</span></div></div></a>`}
function portada(){
return `<section class="hero"><div class="ancho"><h1>Encontrá tu próxima<br>propiedad rural</h1><p>Campos, casas y lotes en venta y alquiler.</p>
<form id="buscar"><label>Zona<input name="zona" placeholder="Localidad o paraje" maxlength="80"></label>
${campo('op','Operación',oper)}${campo('tipo','Propiedad',tipos)}
<div id="rango"></div><button class="btn primary">${ic('buscar')}Buscar</button></form></div></section>
<div class="ancho"><div class="row section"><h2>En venta ahora</h2><a href="#venta" class="txt">Ver todas en venta ${ic('flecha')}</a></div>
<div class="cards">${[0,1,4].map(i=>card(datos[i])).join('')}</div><p class="hint">Cada publicación pasa por la revisión de la inmobiliaria.</p></div>`}
function rango(){
 const t=q('#buscar [name=tipo]').value,ha=t==='Campo',c=t==='Casa'
 q('#rango').innerHTML=campo('rango',ha?'Superficie en ha':c?'Cubierta en m²':t?'Superficie en m²':'Superficie',t?[['','Cualquiera'],...(ha?[['0,20','Hasta 20 ha'],['20,40','Más de 20 a 40 ha'],['40,','Más de 40 ha']]:c?[['0,80','Hasta 80 m²'],['80,150','Más de 80 a 150 m²'],['150,','Más de 150 m²']]:[['0,500','Hasta 500 m²'],['500,1000','Más de 500 a 1.000 m²'],['1000,','Más de 1.000 m²']])]:[['','Elegí un tipo']])
 q('#rango select').disabled=!t
}
function unidades(s){return s.tipo==='Casa'?'m² cubiertos':s.tipo==='Lote'?'m²':'ha'}
function cumple(d){
return (!s.tipo||s.tipo===d.tipo)&&(!s.op||s.op===d.op)&&(!s.zona||word(d.zona).includes(word(s.zona.trim())))&&(s.ag===''||d.ag===Number(s.ag))&&(!s.min||(s.mas?d.sup>+s.min:d.sup>=+s.min))&&(!s.max||d.sup<=+s.max)&&(!s.precio||(d.monto>0&&s.moneda==='USD'&&d.monto<=+s.precio))&&(!s.porha||(d.tipo==='Campo'&&d.monto>0&&s.moneda==='USD'&&d.id===0&&2500<=+s.porha))
}
function chips(){const pares=[['zona',s.zona],['op',s.op],['tipo',s.tipo],['sup',s.min||s.max?(s.min?(s.mas?'Más de ':'Desde ')+fmt(+s.min)+' ':'')+(s.max?'hasta '+fmt(+s.max)+' ':'')+unidades(s):''],['precio',s.precio?'Hasta '+s.moneda+' '+fmt(+s.precio):''],['porha',s.porha?'Hasta '+s.moneda+' '+fmt(+s.porha)+'/ha':'']]
return pares.filter(x=>x[1]).map(([k,t])=>`<button class="chip" data-quitar="${k}" aria-label="Quitar ${escapeHTML(t)}">${escapeHTML(t)} ${ic('cerrar')}</button>`).join('')}
const back=(dest,title)=>`<a class="txt volver" href="${escapeHTML(dest)}">${ic('volver')} ${title}</a>`
function resultados(modo){
 const ds=datos.filter(cumple),cg=chips(),ag=s.ag!=='',mapa=modo==='mapa',geo=ds.filter(d=>d.geo)
 const ttl=ag?'Propiedades de '+agencias[s.ag]:'Propiedades rurales'
 return `<div class="ancho vista">${back('#inicio','Inicio')}
 ${ag?`<div class="agencia"><b>${s.ag==0?'CS':'IL'}</b><div><small>Inmobiliaria</small><h1>${ttl}</h1></div></div>`:`<h1>${ttl}</h1>`}
 <div class="row tools"><button class="btn" data-action="filtrar">${ic('filtro')}Filtros</button><span class="count" role="status">${ds.length} ${ds.length===1?'propiedad':'propiedades'} en esta página</span>
 <button class="btn" data-action="${mapa?'lista':'mapa'}">${ic(mapa?'lista':'mapa')} ${mapa?'Ver lista':'Ver mapa'}</button></div>
 ${cg?`<div class="chips">${cg}<button class="txt" data-action="limpiar">Limpiar filtros</button></div>`:''}
 ${!ds.length?`<section class="aviso">${ic('buscar')}<h2>No encontramos propiedades con estos filtros</h2><p>${s.zona?'Probá sin la zona para conservar los otros criterios.':s.precio||s.porha?'Al poner un precio máximo, se excluyen las propiedades a consultar.':'Quitá un criterio para ampliar la búsqueda.'}</p><button class="btn primary" ${s.zona?'data-quitar="zona"':'data-action="filtrar"'}>${s.zona?'Quitar zona':'Cambiar filtros'}</button></section>`:
 mapa?`<div class="split"><section><div class="mapa"><div class="leyenda">Esquema ilustrativo</div>${geo.map((d,i)=>`<button data-pin="${d.id}" class="pin ${i===0?'active':''}" style="left:${24+i*24}%;top:${29+i*15}%" aria-pressed="${!i}">${d.ref}</button>`).join('')}<div id="zona">${geo.length?pinInfo(geo[0]):'Sin zonas para mostrar'}</div></div>
 <p class="hint">Solo se muestran zonas aproximadas de esta página. ${ds.length-geo.length} sin punto público. El mapa no indica cómo llegar.</p><a class="txt" href="#sinmapa">Simular falla del mapa</a></section><div class="rail">${ds.map(d=>card(d,true)).join('')}</div></div>`:
 `${modo==='sinmapa'?'<p class="notice">El mapa no está disponible. Los resultados siguen acá. <button class="txt" data-action="mapa">Reintentar</button></p>':''}<div class="cards">${ds.map(d=>card(d)).join('')}</div>`}
 </div>`
}
function pinInfo(d){return `<span><b>${d.titulo}</b><br>${area(d)} &nbsp; ${precio(d)}</span><a class="btn primary" href="#detalle-${d.id}">Ver ficha</a>`}

function detalle(d){
 const n=d.imgs.length,action=d.id===1?'Consultar por correo':d.id===2?'Ver contacto':'Consultar por WhatsApp'
 return `<div class="ancho vista">${back(prev,prev==='#inicio'?'Volver al inicio':'Volver a la búsqueda')}<div class="row heading"><div><h1>${d.titulo}</h1><p class="ubic">${ic('lugar')}${d.zona}, Buenos Aires <span>Ref. ${d.ref}</span></p></div><button class="btn" data-action="compartir">Compartir y QR</button></div>
 <div class="detalle"><div class="fotos">${n?`<button class="grande" data-foto="0" aria-label="Ampliar fotos">${foto(d.imgs[0],d.titulo+', portada')}<span>${ic('ampliar')} Ver ${n===1?'foto':n+' fotos'}</span></button>`:blankPhoto}</div>
 <section class="comercial" aria-label="Precio y contacto"><div class="meta">${d.tipo} en ${d.op.toLowerCase()}<span>${area(d)}</span></div>
 <h2>${precio(d)}</h2>${d.id===0?'<p>USD 2.500 por hectárea</p>':''}
 <div class="stock">${ic('check')} Disponible</div>
 <a class="inmo" href="#inmobiliaria-${d.ag}"><b>${d.ag?'IL':'CS'}</b><span><small>Publica</small>${agencias[d.ag]}</span>${ic('flecha')}</a>
 <button class="btn primary block" data-action="consulta">${ic('chat')}${action}</button><small class="hint">${d.id===2?'Consultá los datos de la inmobiliaria.':'El mensaje incluye la referencia y el enlace.'}</small></section>
 <section class="descripcion"><h2>Sobre la propiedad</h2><p>${d.tipo==='Campo'?'Campo con acceso por camino rural, molino y alambrado perimetral.':d.tipo==='Casa'?'Casa con jardín y 830 m² de terreno.':'Terreno con acceso por camino rural.'}</p>${d.geo?'<h2>Ubicación aproximada</h2><p>La zona orienta la búsqueda. Pedile a la inmobiliaria las indicaciones para llegar.</p>':''}
 <a href="#inmobiliaria-${d.ag}" class="txt">Más de ${agencias[d.ag]} ${ic('flecha')}</a></section></div></div>`
}
function popup(head,html,big=false){
 if(!modal.open)origen=document.activeElement
 modal.className=big?'visor':''
 modal.innerHTML=`<div class="row"><h2 id="tituloModal">${head}</h2><button class="icon" aria-label="Cerrar" data-action="cerrar">${ic('cerrar')}</button></div>${html}`
 if(!modal.open)modal.showModal()
}
function input(n,label){return `<label>${label}<input name="${n}" type="number" min="0" step="any" inputmode="decimal" value="${escapeHTML(s[n])}" placeholder="Sin límite"></label>`}
function filtrar(){
 popup('Filtros',`<form id="editar"><label>Zona<input name="zona" maxlength="80" value="${escapeHTML(s.zona)}" placeholder="Localidad o paraje"></label>
 <div class="dos">${campo('op','Operación',oper)}${campo('tipo','Propiedad',tipos)}</div>
 <fieldset><legend id="medida">Superficie en ${unidades(s)}</legend>
 <div class="dos">${campo('mas','Límite inferior',[['','Desde'],['1','Más de']])}${input('min','Mínimo')}</div>${input('max','Hasta, inclusive')}<p class="hint" id="ayuda"></p></fieldset>
 <div class="dos">${campo('moneda','Moneda',[['USD','USD'],['ARS','ARS']])}${input('precio','Precio total máximo')}</div>
 ${input('porha','Precio máximo por hectárea')}<small class="hint">Con un máximo, se excluyen las propiedades a consultar.</small>
 <p role="alert" id="error"></p><div class="row pieform"><button class="txt" type="button" data-action="limpiar">Limpiar filtros</button><button type="submit" class="btn primary">Ver resultados</button></div></form>`)
 const form=q('#editar')
 function ajustar(cambio){
 const tipo=form.elements.tipo.value
 q('#medida').textContent=tipo?'Superficie en '+unidades({tipo}):'Superficie'
 for(let n of ['min','max','mas','porha']){
 const x=form.elements[n]
 if(cambio)x.value=''
 x.disabled=!tipo||(n==='porha'&&tipo!=='Campo')
 if(n==='porha')x.parentElement.hidden=x.disabled
 }
 q('#ayuda').textContent=!tipo?'Elegí el tipo para usar la unidad correcta.':cambio?'Completá de nuevo los límites para esta unidad.':''
 }
 ajustar(false);form.elements.tipo.onchange=()=>ajustar(true)
}
function galeria(i){
 const d=datos[seleccion],n=d.imgs.length;indice=(i+n)%n
 popup(d.titulo,`<figure>${foto(d.imgs[indice],d.imgs[indice]==='campo'?'Vista del campo de ejemplo':'Casa de campo de ejemplo')}</figure>
 <div class="row"><button class="icon" aria-label="Anterior" data-action="anterior" ${n===1?'disabled':''}>${ic('volver')}</button><b aria-live="polite">Foto ${indice+1} de ${n}</b><button class="icon" aria-label="Siguiente" data-action="siguiente" ${n===1?'disabled':''}>${ic('flecha')}</button></div>`,true)
}
function consulta(){
 const d=datos[seleccion]
 popup(d.id===2?'Contacto de la agencia':'Revisá tu consulta',`<p class="hint">${ref(d)}</p><div class="mensaje">${d.id===2?'Equipo de ventas':`Hola, quiero consultar por ${d.titulo} (ref. ${d.ref}). ¿Sigue disponible?<br><br>inmorural.invalid/${d.ag?'lomas':'sur'}/${d.ref.toLowerCase()}`}</div><p>Simulación. La maqueta no abre aplicaciones ni envía mensajes.</p><button class="btn primary block" data-action="cerrar">Volver a la ficha</button>`)
}
function aviso(v){
 const [titulo,p]=v==='retirada'?['Esta propiedad ya no está publicada','Podés seguir explorando las propiedades disponibles.']:v==='reservada'?['Esta propiedad está reservada','La referencia CA-014 ya no está disponible para una nueva consulta.']:v==='caida'?['No pudimos cargar las propiedades','Tu búsqueda se conserva. Probá de nuevo en unos instantes.']:['Todavía no hay propiedades publicadas','Podés explorar las publicaciones de otras inmobiliarias.']
 return `<div class="ancho vista"><section class="aviso">${ic(v==='reservada'?'reloj':'buscar')}<h1>${titulo}</h1><p>${p}</p><button class="btn primary" data-action="${v==='caida'?'lista':'nuevo'}">${v==='caida'?'Reintentar':'Explorar propiedades'}</button></section></div>`
}
function render(){
 if(modal.open)modal.close()
 q('header').classList.remove('abierto');q('#menu').setAttribute('aria-expanded','false')
 const h=location.hash.slice(1)||'inicio';vista=h
 if(h==='inicio'){s=empty();prev='#inicio';app.innerHTML=portada();rango()}
 else if(h.startsWith('detalle-')||['ficha','galeria','consulta','muchas','correo','sinfotos'].includes(h)){
 if(!h.startsWith('detalle-'))prev='#resultados';seleccion=Number(h.split('-')[1]||({muchas:7,correo:1,sinfotos:2}[h]||0))
 if(!datos[seleccion])seleccion=0
 app.innerHTML=detalle(datos[seleccion])
 if(h==='galeria')galeria(0)
 if(h==='consulta')consulta()
 }else if(['reservada','retirada','caida','sinofertas'].includes(h))app.innerHTML=aviso(h)
 else{
 if(h==='resultados')s=empty()
 if(h==='campos'||h==='casas'||h==='lotes')s={...empty(),tipo:({campos:'Campo',casas:'Casa',lotes:'Lote'})[h]}
 if(h==='venta')s={...empty(),op:'Venta'}
 if(h==='vacia')s={...empty(),zona:'Miramar',op:'Venta',tipo:'Campo'}
 if(h==='agencia'||h.startsWith('inmobiliaria-'))s={...empty(),ag:h.endsWith('-1')?'1':'0'}
 if(h==='mapa'||h==='sinmapa')s=empty();if(h==='filtros')s={...empty(),tipo:'Campo',op:'Venta',min:'20',mas:'1',max:'40',precio:'120000'}
 if(h.startsWith('buscar?')||h.startsWith('mapa?')){s=empty();const a=new URLSearchParams(h.split('?')[1]);for(let k of Object.keys(s))if(a.has(k))s[k]=a.get(k).slice(0,80);if(!['0','1',''].includes(s.ag))s.ag='';if(!['Campo','Casa','Lote',''].includes(s.tipo))s.tipo=''}
 modoprev=h.split('?')[0]
 prev=hash(modoprev==='mapa'?'mapa':'buscar')
 app.innerHTML=resultados(modoprev)
 if(h==='filtros')filtrar()
 }
 document.title=(app.querySelector('h1')?.textContent||'Catálogo')+' — InmoRural'
 if(!modal.open)app.focus({preventScroll:true})
 window.scrollTo(0,0)
}
function hash(base){return '#'+base+'?'+new URLSearchParams(Object.entries(s).filter(([k,v])=>v!==''&&k!=='desde')).toString()}
function list(m=false){go(hash(m?'mapa':'buscar').slice(1))}
document.addEventListener('submit',e=>{
 e.preventDefault();const f=e.target,v=Object.fromEntries(new FormData(f))
 if(f.id==='buscar'){
  const [min,max]=(v.rango||',').split(',')
  s={...empty(),tipo:v.tipo,zona:v.zona.trim(),op:v.op,min:min==='0'?'':min,max,mas:min&&min!=='0'?'1':''}
 }else{
 if(v.min&&v.max&&(+v.min>+v.max||(+v.min===+v.max&&v.mas))){q('#error').textContent='Revisá los límites. El máximo debe admitir la superficie mínima.';f.elements.min.focus();return}
 s={...empty(),...v,ag:s.ag};modal.close()
 }
 list(f.id==='editar'&&modoprev==='mapa')
})
document.addEventListener('change',e=>{if(e.target.matches('#buscar [name=tipo]'))rango()})
document.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b)return
 if(b.id==='menu'){b.setAttribute('aria-expanded',q('header').classList.toggle('abierto'));return}
 const {action,quitar,foto,pin}=b.dataset
 if(quitar){
 if(quitar==='sup'||quitar==='tipo'){s.min=s.max=s.mas='';if(quitar==='tipo'){s.tipo='';s.porha=''}}
 else s[quitar]=''
 list(modoprev==='mapa');return}
 if(pin!==undefined){q('#zona').innerHTML=pinInfo(datos[pin]);document.querySelectorAll('[data-pin]').forEach(x=>{x.classList.toggle('active',x===b);x.setAttribute('aria-pressed',x===b)});return}
 if(foto!==undefined){galeria(0);return}
 switch(action){
 case 'limpiar':s={...empty(),ag:s.ag};list(modoprev==='mapa');break
 case 'filtrar':filtrar();break
 case 'mapa':list(true);break
 case 'lista':list();break
 case 'nuevo':go('resultados');break
 case 'cerrar':modal.close();break
 case 'consulta':consulta();break
 case 'siguiente':case 'anterior':galeria(indice+(action==='siguiente'?1:-1));modal.querySelector('[data-action='+action+']').focus();break
 case 'compartir':popup('Compartir y QR',`<p>${ref(datos[seleccion])}</p><p>En la ficha actual podés copiar el enlace, mostrar el código QR o imprimir. En esta maqueta esas acciones se muestran solo como referencia.</p><button class="btn" data-action="cerrar">Volver</button>`);break
 }
})
modal.addEventListener('close',()=>{if(origen&&origen.isConnected)origen.focus({preventScroll:true})})
document.addEventListener('keydown',e=>{if(modal.open&&modal.classList.contains('visor')&&['ArrowRight','ArrowLeft'].includes(e.key))galeria(indice+(e.key==='ArrowRight'?1:-1))})
window.addEventListener('hashchange',render);render()
