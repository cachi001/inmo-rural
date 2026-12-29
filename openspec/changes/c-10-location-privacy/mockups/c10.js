/* C-10: ubicación privada, zona pública y entrada. Se apoya en C-04, C-06 y C-08. Datos inventados. */
(()=>{
const css=document.createElement('style');css.textContent=`
.ubi{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:14px;align-items:start}
.ubi>*{min-width:0}
.mapa-u{position:relative;height:560px;border-radius:12px;overflow:hidden;border:1px solid var(--line);background:#e9ece8}
.mapa-u .lienzo{position:absolute;inset:0}
.mapa-u .guia{position:absolute;left:12px;top:12px;right:60px;z-index:2;pointer-events:none}
.mapa-u .guia span{display:inline-block;background:#181818;color:#fff;border-radius:8px;padding:8px 12px;font-size:13px}
.mapa-u .credito{position:absolute;right:0;bottom:0;z-index:2;background:rgb(255 255 255/.88);padding:3px 8px;font-size:11px;color:#3f3f3f}
.pin{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;border:3px solid #fff;box-shadow:0 2px 8px rgb(0 0 0/.4);color:#fff;font-weight:700;font-size:13px}
.pin.privado{background:#181818}.pin.publico{background:#0d6b40}.pin.entrada{background:#ffb545;color:#2b1a00}
.puntos{border:0;margin:0;padding:0}.puntos legend{font-size:16px;font-weight:700;margin-bottom:4px;padding:0}
.punto-f{border-top:1px solid var(--line);padding:12px 0}.punto-f:first-of-type{border-top:0}
.punto-f>label:first-child{display:grid;grid-template-columns:30px 1fr auto;gap:12px;align-items:center;cursor:pointer;min-height:44px;font-weight:400;margin:0}
.punto-f>label:first-child input{position:absolute;opacity:0;width:1px;height:1px;min-height:0;padding:0}
.punto-f .pin{box-shadow:none;border:0}
.punto-f b{display:block;font-size:14px}.punto-f small{color:var(--muted);font-size:13px}
.punto-f:has(>label:first-child input:checked){background:var(--soft);margin:0 -10px;padding:12px 10px;border-radius:10px;border-top-color:transparent}
.punto-f:has(>label:first-child input:focus-visible){outline:2px solid #181818}
.punto-f .confirma{display:flex;gap:10px;align-items:center;font-weight:400;font-size:14px;margin:8px 0 0 42px;min-height:44px}
.punto-f .confirma input{flex:none}
.coord{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0 0}
.coord label{font-size:13px}
.coord .enl{grid-column:1/-1;justify-self:start}
.enl{background:none;border:0;padding:0;min-height:44px;color:var(--ink);text-decoration:underline;font:inherit;font-size:13px;cursor:pointer}
.err-u{display:flex;gap:8px;color:#8c1d17;font-size:14px;margin:4px 0 0;padding:10px 0}
.visita{display:flex;gap:12px;align-items:center}.visita p{margin:0;font-size:14px}
.sin-mapa{position:absolute;inset:0;display:grid;place-items:center;text-align:center;padding:24px}
.mini{height:220px;margin-top:12px}
.secc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));background:#fff;border:1px solid #c6cec7;border-radius:12px;margin-bottom:14px;overflow:hidden}
.secc a{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;min-height:48px;padding:10px 4px 7px;font-size:13px;font-weight:600;color:#56605a;border-bottom:3px solid transparent;text-decoration:none}
.secc a[aria-current]{color:#181818;border-bottom-color:#15803d;background:#f0f6f1}.secc a[aria-disabled]{color:#6b756d}.secc small{font-size:11px;font-weight:500}
.solo{font-size:12px;color:var(--muted);white-space:nowrap}
@media(max-width:899px){
 .ubi{display:flex;flex-direction:column;align-items:stretch}
 .mapa-u{height:320px}.mapa-u.mini{height:200px}
 .cols.rev{display:flex;flex-direction:column;align-items:stretch}.cols.rev>div:last-child{order:-1}
}`;document.head.append(css);

PERFILES[1].inmo=PERFILES[0].inmo;
const C=P[0].centro,mover=(dx,dy)=>[+(C[0]+dx/(111320*Math.cos(C[1]*Math.PI/180))).toFixed(5),+(C[1]+dy/111320).toFixed(5)];
const COMPLETA={privado:mover(0,0),publico:mover(-1900,1500),entrada:mover(520,-380)};
const NOMBRE={privado:['Punto privado','A','Dónde está el campo. Solo lo ve el equipo'],publico:['Zona para el público','B','Lo único que ve el visitante'],entrada:['Entrada','C','La tranquera. Solo la ve el equipo']};
const st=(c,t)=>`<span class="st ${c}">${t}</span>`;
const aviso=(t,p,ok)=>`<div class="aviso ${ok?'ok':''}"><div><b>${t}</b><p>${p}</p></div></div>`;
const num=v=>v.toLocaleString('es-AR',{minimumFractionDigits:5});
let E={};
const lejos=()=>{if(!E.p.publico)return null;const l=['privado','entrada'].filter(k=>E.p[k]).map(k=>[k,metros(E.p[k],E.p.publico)]).sort((a,b)=>a[1]-b[1])[0];return l&&l[1]<1000?l:null};

const pasosU=(k,ed='ubicacion/cargada')=>`<nav class="secc" aria-label="Secciones de la propiedad">${[['Datos','editor/LA-014'],['Ubicación',ed],['Fotos',''],['Revisión','revision/ubicacion']].map(([x,h],i)=>`<a ${i===k?'aria-current="step"':''} ${h?`href="#${h}"`:'aria-disabled="true"'}>${x}${h?'':'<small>Pronto</small>'}</a>`).join('')}</nav>`;
const fila=k=>{const [n,l,d]=NOMBRE[k],q=E.p[k],act=E.activo===k;return`<div class="punto-f"><label><input type="radio" name="marcar" value="${k}" ${act?'checked':''} ${E.fijo?'disabled':''}><span class="pin ${k}" aria-hidden="true">${l}</span><span><b>${n}</b><small>${d}</small></span>${q?st('ok','Marcado'):st('off','Sin marcar')}</label>${act&&!E.fijo?`<div class="coord"><label>Latitud<input inputmode="decimal" data-c="1" value="${q?num(q[1]):''}" placeholder="-37,32000"></label><label>Longitud<input inputmode="decimal" data-c="0" value="${q?num(q[0]):''}" placeholder="-59,13000"></label>${q?'<button type="button" class="enl" data-sacar>Quitar este punto</button>':''}</div>`:''}${k==='publico'&&lejos()?`<p class="err-u" role="alert">Está a ${n0(Math.round(lejos()[1]))} m ${lejos()[0]==='privado'?'del punto privado':'de la entrada'}. Marcala a 1 km o más, fuera del círculo.</p>`:''}${k==='entrada'&&q&&!E.vendedor?`<label class="confirma"><input type="checkbox" ${E.conf?'checked':''} ${E.fijo?'disabled':''}><span>Verifiqué que se entra por acá</span></label>`:''}${k==='entrada'&&q&&E.vendedor?'<p class="muted small" style="margin:8px 0 0 42px">Sin confirmar. La confirma la encargada.</p>':''}</div>`};
const precision=()=>`<div class="field" style="margin:14px 0 0"><label for="prec">Cómo se describe la zona</label><select id="prec" ${E.fijo?'disabled':''}>${['Cercanía','Paraje','Zona','Partido'].map(x=>`<option ${x===E.prec?'selected':''}>${x}</option>`).join('')}</select></div>`;
const visitante=()=>`<div class="box"><h2>Qué ve el visitante</h2>${E.p.publico?`<div class="visita"><span class="pin publico" aria-hidden="true">B</span><p><b>Paraje La Porteña</b><br><span class="muted">Ubicación aproximada, por ${E.prec.toLowerCase()}. Sin indicaciones para llegar.</span></p></div>`:'<p class="small">Solo el nombre: <b>Paraje La Porteña</b>.</p><p class="muted small" style="margin-top:6px">Se puede publicar así, sin marcar una zona.</p>'}</div>`;
const lienzo=(cls='',guia='')=>`<div class="mapa-u ${cls}">${E.sinMapa?'<div class="sin-mapa"><div><b>El mapa no está disponible</b><p class="muted small" style="margin:6px 0 14px">Podés escribir las coordenadas de cada punto y guardar igual.</p><button type="button" class="btn sec">Probar de nuevo</button></div></div>':`<div class="lienzo" data-ubica></div>${guia?`<div class="guia"><span>${guia}</span></div>`:''}<div class="credito">Instituto Geográfico Nacional · OpenStreetMap</div>`}</div>`;
const guia=()=>E.fijo?'':`Tocá el mapa para ${E.p[E.activo]?'mover':'marcar'}: ${NOMBRE[E.activo][0].toLowerCase()}`;
const panel=()=>`<div class="box"><fieldset class="puntos"><legend>Puntos</legend><p class="muted small" style="margin-bottom:8px">${E.fijo?'Así quedaron guardados.':E.sinMapa?'Elegí uno y escribí sus coordenadas.':'Elegí uno y marcalo en el mapa.'}</p>${Object.keys(NOMBRE).map(fila).join('')}</fieldset>${precision()}</div>${visitante()}`;
const acc=()=>E.fijo||E.choque?'':`<button type="button" class="btn" data-ok="Ubicación guardada" ${lejos()?'disabled style="opacity:.5"':''}>Guardar ubicación</button>`;
const CHOQUE=`<div class="alerta" role="alert"><h2>Otra persona guardó cambios mientras editabas</h2><p>Lo que marcaste sigue acá. Compará antes de guardar.</p><table><thead><tr><th>Punto</th><th>Guardado ahora</th><th>Lo tuyo</th></tr></thead><tbody><tr><td>Zona para el público</td><td data-l="Guardado ahora">Sin marcar</td><td data-l="Lo tuyo">Marcada</td></tr><tr><td>Entrada</td><td data-l="Guardado ahora">A 210 m de la tuya</td><td data-l="Lo tuyo">Marcada</td></tr></tbody></table><details class="acciones"><summary class="btn">Elegir qué guardar <span aria-hidden="true">▾</span></summary><div class="desp"><button type="button"><b>Guardar lo mío</b><small>Reemplaza lo que guardó la otra persona</small></button><button type="button"><b>Quedarme con lo guardado</b><small>Descarta mis cambios</small></button></div></details></div>`;
const ubic=(e,arriba='')=>{E={activo:'privado',prec:'Paraje',p:{},...e};E.p={...E.p};usar(E.vendedor?1:0);return app('propiedades',['propiedad/LA-014','Volver a Campo La Aurora'],'Ubicación','Campo La Aurora',acc(),`${pasosU(1)}${arriba}${E.choque?CHOQUE:''}<div class="ubi">${lienzo('',guia())}<div id="panel-u">${panel()}</div></div>`)};

const U={
 cargada:()=>ubic({p:COMPLETA,conf:true,activo:'publico'}),
 vacia:()=>ubic({}),
 cerca:()=>ubic({p:{...COMPLETA,publico:mover(420,350)},activo:'publico'}),
 'sin-mapa':()=>ubic({p:{privado:COMPLETA.privado},sinMapa:true,activo:'publico'}),
 conflicto:()=>ubic({p:COMPLETA,choque:true,activo:'publico'}),
 copiada:()=>ubic({p:COMPLETA,activo:'entrada'},aviso('Copiada de la versión publicada','Volvé a confirmar la entrada si sigue siendo la misma. Lo publicado no cambia hasta que se apruebe.',true)),
 congelada:()=>ubic({p:COMPLETA,conf:true,fijo:true},aviso('Está en revisión','No se puede cambiar hasta que se apruebe o se devuelva.')),
 vendedor:()=>ubic({p:COMPLETA,vendedor:true,activo:'entrada'}),
};
const listo=(t,c='ok',e='Listo')=>`<li><span>${t}</span>${st(c,e)}</li>`;
const revisionU=(p)=>{E={p,prec:'Paraje',fijo:true,activo:'publico',mini:true};usar(0);const con=!!p.publico;return app('propiedades',['propiedad/LA-014','Volver a Campo La Aurora'],'Revisión','Campo La Aurora · enviada por Martín Ojeda','<details class="acciones"><summary class="btn">Decidir <span aria-hidden="true">▾</span></summary><div class="desp"><button type="button"><b>Aprobar y publicar</b><small>Queda publicada con estos datos</small></button><button type="button"><b>Devolver</b><small>Vuelve a borrador con tu motivo</small></button></div></details>',`<div class="cols rev"><div><div class="box"><h2>Ubicación que ve el visitante</h2>${con?`<p class="small"><b>Paraje La Porteña</b> · aproximada, por paraje</p>${lienzo('mini')}<p class="muted small" style="margin-top:10px">El punto privado y la entrada no se publican. <a href="#ubicacion/congelada">Ver todos los puntos</a></p>`:'<p class="small">Solo el nombre: <b>Paraje La Porteña</b>.</p><p class="muted small" style="margin-top:6px">No se marcó una zona en el mapa. Se puede publicar así.</p>'}</div><div class="box"><h2>Datos a publicar</h2><dl class="specs">${[['Operación','Venta'],['Tipo','Campo'],['Superficie','36,1 ha'],['Precio por hectárea','USD 7.800']].map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl></div></div><div><div class="box"><h2>Antes de publicar</h2><ul class="chk">${listo('Superficie ofrecida')}${listo('Precio')}${listo('Nombre y paraje')}${con?listo('Zona en el mapa'):listo('Zona en el mapa (opcional)','off','Sin marcar')}${listo('Permiso del propietario','ok','Dado')}</ul></div></div></div>`)};

/* ---------- mapa: base del IGN ---------- */
const IGN={type:'raster',tileSize:256,scheme:'tms',minzoom:3,maxzoom:18,tiles:['https://wms.ign.gob.ar/geoserver/gwc/service/tms/1.0.0/capabaseargenmap@EPSG%3A3857@png/{z}/{x}/{y}.png']};
let m,pines=[];
const circulo=c=>({type:'Feature',properties:{},geometry:{type:'Polygon',coordinates:[Array.from({length:65},(_,i)=>{const a=i/64*2*Math.PI;return[c[0]+Math.cos(a)*1000/(111320*Math.cos(c[1]*Math.PI/180)),c[1]+Math.sin(a)*1000/111320]})]}});
const dibujar=()=>{if(!m)return;pines.forEach(x=>x.remove());pines=[];Object.keys(NOMBRE).filter(k=>E.p[k]&&(!E.mini||k==='publico')).forEach(k=>{const n=document.createElement('div');n.className='pin '+k;n.textContent=NOMBRE[k][1];n.setAttribute('aria-label',NOMBRE[k][0]);pines.push(new maplibregl.Marker({element:n}).setLngLat(E.p[k]).addTo(m))});m.getSource('limite')?.setData({type:'FeatureCollection',features:E.mini?[]:['privado','entrada'].filter(k=>E.p[k]).map(k=>circulo(E.p[k]))})};
const refrescar=()=>{document.getElementById('panel-u').innerHTML=panel();const r=document.querySelector('.head .row');r.innerHTML=acc();const g=document.querySelector('.guia span');if(g)g.textContent=guia();dibujar()};
const montar=()=>{m=null;const el=document.querySelector('[data-ubica]');if(!el)return;const n=new maplibregl.Map({container:el,center:E.mini?E.p.publico:C,zoom:E.mini?11:12,attributionControl:false,fadeDuration:0,style:{version:8,sources:{ign:IGN},layers:[{id:'ign',type:'raster',source:'ign'}]}});mapas.push(n);n.scrollZoom.disable();n.addControl(new maplibregl.NavigationControl({showCompass:false}),'top-right');
 n.on('load',()=>{m=n;n.addSource('limite',{type:'geojson',data:{type:'FeatureCollection',features:[]}});n.addLayer({id:'limite-f',type:'fill',source:'limite',paint:{'fill-color':'#8c1d17','fill-opacity':.08}});n.addLayer({id:'limite-b',type:'line',source:'limite',paint:{'line-color':'#8c1d17','line-width':1.5,'line-dasharray':[3,2]}});dibujar();const v=Object.values(E.p);if(!E.mini&&v.length>1){const b=new maplibregl.LngLatBounds();v.forEach(q=>b.extend(q));n.fitBounds(b,{padding:innerWidth<900?{top:95,bottom:45,left:35,right:55}:{top:80,bottom:50,left:60,right:60},duration:0,maxZoom:13})}n.once('idle',()=>{el.dataset.listo=1})});
 n.on('click',e=>{if(E.fijo)return;E.p[E.activo]=[+e.lngLat.lng.toFixed(5),+e.lngLat.lat.toFixed(5)];if(E.activo==='entrada')E.conf=false;refrescar()})};
addEventListener('change',e=>{const t=e.target;if(t.name==='marcar'){E.activo=t.value;refrescar();document.querySelector(`[name=marcar][value=${t.value}]`).focus()}else if(t.id==='prec'){E.prec=t.value;refrescar()}else if(t.dataset.c){const v=parseFloat(t.value.replace(',','.'));if(isFinite(v)){const q=[...(E.p[E.activo]||C)];q[+t.dataset.c]=v;E.p[E.activo]=q;refrescar()}}});
addEventListener('click',e=>{if(e.target.closest('[data-sacar]')){delete E.p[E.activo];refrescar()}});

S.ubicacion=r=>(U[r]||U.cargada)();
S.revision=r=>revisionU(r==='sin-ubicacion'?{}:COMPLETA);
const editorAntes=S.editor;S.editor=r=>editorAntes(r).replace(/<nav class="steps"[\s\S]*?<\/nav>/,pasosU(0));
Object.keys(GRUPOS).forEach(k=>delete GRUPOS[k]);
GRUPOS['Encargada']={'ubicacion/vacia':'Sin marcar','ubicacion/cargada':'Completa','ubicacion/cerca':'Zona demasiado cerca','ubicacion/sin-mapa':'Mapa no disponible','ubicacion/conflicto':'Cambios de otra persona','ubicacion/copiada':'Editar una publicada','ubicacion/congelada':'En revisión','revision/ubicacion':'Revisión con zona','revision/sin-ubicacion':'Revisión sin zona'};
GRUPOS['Vendedor y colaborador']={'ubicacion/vendedor':'Proponer la ubicación'};
addEventListener('hashchange',montar);
const todas=Object.values(GRUPOS).flatMap(Object.keys),ir=todas.includes(window.INICIAL)?window.INICIAL:'ubicacion/cargada';
if(location.hash.slice(1)===ir){pintar();montar()}else location.hash=ir;
})();
