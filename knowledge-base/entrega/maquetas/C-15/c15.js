/* C-15: contorno, fracción de un lote y loteo. Se apoya en C-06, C-08 y C-10. Datos inventados. */
(()=>{
const css=document.createElement('style');css.textContent=`
.pin.contorno{background:#1d4ed8;border-radius:9px}
.vert{width:18px;height:18px;border-radius:50%;background:#fff;border:4px solid #1d4ed8;box-shadow:0 1px 5px rgb(0 0 0/.4);cursor:grab}
.vert.primero{width:26px;height:26px;cursor:pointer}
.vert.quieto{display:none}
.dibujo{margin:8px 0 0 42px;font-size:14px}
.herr{position:absolute;left:12px;bottom:34px;z-index:3;display:flex;gap:8px}.herr .btn{min-height:44px;box-shadow:0 2px 10px rgb(0 0 0/.22)}.herr .btn[disabled]{opacity:1;background:#e3e7e2;border-color:#c6cec7;color:#56605a}
.vert.mal{border-color:#b3261e}
.frac .kv{padding:9px 0}
.frac .confirma{display:flex;gap:12px;align-items:flex-start;font-weight:600;font-size:14px;margin:12px 0 0;padding:12px;border:1px solid var(--line2);border-radius:10px;cursor:pointer;min-height:44px}
.frac .confirma:has(input:checked){border-color:#1c6b40;background:#f0f6f1}
.frac .confirma input{flex:none;margin-top:1px}
.frac .confirma small{display:block;color:var(--muted);font-weight:400;font-size:13px}
.frac h2{display:flex;justify-content:space-between;align-items:center;gap:10px}
.btn[disabled]{opacity:.5;cursor:not-allowed}
.sub-l{border:1px solid var(--line);background:var(--soft);border-radius:10px;padding:14px 14px 0;margin-bottom:14px}
.sub-l .seg label{background:#fff}.sub-l .seg label:has(input:checked){background:#181818}
.ayuda{font-size:13px;color:var(--muted);margin:-8px 0 14px}
.enlace-t{text-decoration:underline}
@media(max-width:899px){.dibujo{margin-left:42px}.vert{width:26px;height:26px}.vert.primero{width:34px;height:34px}}
`;document.head.append(css);

const C=P[0].centro,mover=(dx,dy)=>[+(C[0]+dx/(111320*Math.cos(C[1]*Math.PI/180))).toFixed(7),+(C[1]+dy/111320).toFixed(7)];
const PUNTOS={privado:mover(0,0),publico:mover(-1900,1500),entrada:mover(-2,-34)};
const LOTE7=[mover(-26,-31),mover(24,-29),mover(26,31),mover(-24,30)];
const CRUZADO=[LOTE7[0],LOTE7[2],LOTE7[1],LOTE7[3]];
const CAMPO=[mover(-366,-270),mover(287,-313),mover(348,226),mover(52,287),mover(-331,209)];
const NOMBRE={privado:['Punto privado','A','Dónde está el lote. Solo lo ve el equipo'],publico:['Zona para el público','B','Lo único que ve el visitante'],entrada:['Entrada','C','Por dónde se entra. Solo la ve el equipo'],contorno:['Contorno','D','El borde de lo que se vende. Solo lo ve el equipo']};
const st=(c,t)=>`<span class="st ${c}">${t}</span>`;
const aviso=(t,p,ok)=>`<div class="aviso ${ok?'ok':''}"><div><b>${t}</b><p>${p}</p></div></div>`;
const num=v=>v.toLocaleString('es-AR',{minimumFractionDigits:5,maximumFractionDigits:5});
const plano=q=>[(q[0]-C[0])*111320*Math.cos(C[1]*Math.PI/180),(q[1]-C[1])*111320];
const area=v=>{const a=v.map(plano);return Math.abs(a.reduce((s,[x,y],i)=>{const[u,w]=a[(i+1)%a.length];return s+x*w-u*y},0)/2)};
const cruza=v=>{const a=v.map(plano),n=a.length,g=(p,q,r)=>(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]);for(let i=0;i<n;i++)for(let j=i+2;j<n;j++){if(i===0&&j===n-1)continue;const[p,q,r,s]=[a[i],a[i+1],a[j],a[(j+1)%n]];if(g(p,q,r)*g(p,q,s)<0&&g(r,s,p)*g(r,s,q)<0)return true}return false};
const medida=m2=>m2>=20000?`${(m2/1e4).toLocaleString('es-AR',{maximumFractionDigits:1})} ha`:`${n0(Math.round(m2))} m²`;
let E={};
const mal=()=>E.cerrado&&cruza(E.v);
const abierto=()=>E.v.length>0&&!E.cerrado;
const LOTE={ref:'LA-021',nombre:'Lote 7',sub:'Lote 7 · Loteo Los Sauces',sup:'3.000 m²'},CAMPO_={ref:'LA-014',nombre:'Campo La Aurora',sub:'Campo La Aurora',sup:'36,1 ha'};

/* ---------- Ubicación ---------- */
const secc=(k,rev)=>`<nav class="secc" aria-label="Secciones de la propiedad">${[['Datos',E.campo?'editor/campo':'editor/lote'],['Ubicación',E.campo?'ubicacion/campo':'ubicacion/confirmada'],['Fotos',''],['Revisión',rev||'revision/falta-fraccion']].map(([x,h],i)=>`<a ${i===k?'aria-current="step"':''} ${h?`href="#${h}"`:'aria-disabled="true"'}>${x}${h?'':'<small>Pronto</small>'}</a>`).join('')}</nav>`;
const dibujo=()=>{
 if(E.fijo||E.activo!=='contorno')return'';
 if(E.sinMapa)return'<div class="dibujo"><p class="muted small">El contorno se dibuja sobre el mapa. Podés confirmar la fracción sin él.</p></div>';
 if(E.cerrado)return mal()?'':'<div class="dibujo"><p>Arrastrá una esquina para corregirlo.</p></div>';
 return`<div class="dibujo"><p>${E.v.length?`${E.v.length} ${E.v.length===1?'esquina marcada':'esquinas marcadas'}. ${E.v.length<3?'Hacen falta tres o más.':'Cerralo cuando termines.'}`:'Tocá cada esquina, siguiendo el borde.'}</p></div>`};
const herr=()=>E.fijo||E.sinMapa||E.activo!=='contorno'||!E.v.length?'':E.cerrado?'<button type="button" class="btn sec" data-c15="borrar">Borrar contorno</button>':`<button type="button" class="btn" data-c15="cerrar" ${E.v.length<3?'disabled':''}>Cerrar contorno</button><button type="button" class="btn sec" data-c15="deshacer">Deshacer</button>`;
const fila=k=>{const[n,l,d]=NOMBRE[k],act=E.activo===k&&!E.fijo,es=k==='contorno',q=es?E.v.length:E.p[k];
 const estado=es?(mal()?'<span class="st" style="background:#fdf3f2;border-color:#efc4bf;color:#8c1d17">Se cruza</span>':abierto()?st('rev','Sin cerrar'):q?st('ok','Dibujado'):st('off','Opcional')):q?st('ok','Marcado'):st('off','Sin marcar');
 return`<div class="punto-f"><label><input type="radio" name="marcar15" value="${k}" ${act?'checked':''} ${E.fijo?'disabled':''}><span class="pin ${k}" aria-hidden="true">${l}</span><span><b>${n}</b><small>${E.campo&&k==='privado'?'Dónde está el campo. Solo lo ve el equipo':d}</small></span>${estado}</label>${act&&!es&&q?`<div class="coord"><label>Latitud<input value="${num(q[1])}"></label><label>Longitud<input value="${num(q[0])}"></label></div>`:''}${es?dibujo():''}${es&&mal()?'<p class="err-u" role="alert">El borde se cruza consigo mismo. Mové una esquina o borralo y dibujalo de nuevo.</p>':''}${k==='entrada'&&q?(E.vendedor?'<p class="muted small" style="margin:8px 0 0 42px">Sin confirmar. La confirma el encargado.</p>':`<label class="confirma"><input type="checkbox" checked ${E.fijo?'disabled':''}><span>Verifiqué que se entra por acá</span></label>`):''}</div>`};
const fraccion=()=>{const o=E.campo?CAMPO_:LOTE,hay=E.cerrado&&!mal();
 if(E.campo)return hay?`<div class="box frac"><h2>Superficies</h2><div class="kv"><span>Superficie ofrecida</span><b>${o.sup}</b></div><div class="kv"><span>Medida del dibujo</span><b>${medida(area(E.v))}</b></div><p class="muted small" style="margin-top:10px">Se publica la ofrecida. La del dibujo es solo para controlar.</p></div>`:'';
 return`<div class="box frac"><h2>Fracción que se vende ${E.conf?st('ok','Confirmada'):st('rev','Sin confirmar')}</h2><p class="muted small" style="margin:4px 0 6px">Sin confirmarla, el lote no se puede publicar.</p><div class="kv"><span>Lote</span><b>7 · Loteo Los Sauces</b></div><div class="kv"><span>Superficie ofrecida</span><b>${o.sup}</b></div><div class="kv"><span>Medida del dibujo</span><b>${hay?medida(area(E.v)):mal()?'No se puede medir':abierto()?'Sin cerrar':'Sin dibujo'}</b></div>${E.vendedor?`<p class="muted small" style="margin-top:10px">La confirma el encargado. Si cambiás el contorno, la tiene que confirmar de nuevo.</p>`:E.fijo?`<p class="muted small" style="margin-top:10px">Confirmada por Lucía Ferreyra.</p>`:`<label class="confirma"><input type="checkbox" data-conf ${E.conf?'checked':''} ${abierto()||mal()?'disabled':''}><span>Confirmo que se vende esta fracción, de ${o.sup}<small>${abierto()||mal()?'Primero terminá el contorno, o borralo.':hay?'Se publica esa medida, no la del dibujo.':'Se puede confirmar sin dibujar el contorno.'}</small></span></label><p class="muted small" style="margin-top:10px">Si cambia el contorno o la superficie, hay que confirmarla de nuevo.</p>`}</div>`};
const visitante=()=>`<div class="box"><h2>Qué ve el visitante</h2><div class="visita"><span class="pin publico" aria-hidden="true">B</span><p><b>Paraje La Porteña</b><br><span class="muted">Ubicación aproximada, por paraje. El contorno no se publica.</span></p></div></div>`;
const panel=()=>`${fraccion()&&!E.campo?fraccion():''}<div class="box"><fieldset class="puntos"><legend>En el mapa</legend><p class="muted small" style="margin-bottom:8px">${E.fijo?'Así quedó guardado.':'Elegí qué marcar y tocá el mapa.'}</p>${Object.keys(NOMBRE).map(fila).join('')}</fieldset></div>${E.campo?fraccion():''}${visitante()}`;
const guia=()=>E.fijo?'':E.activo!=='contorno'?`Tocá el mapa para mover: ${NOMBRE[E.activo][0].toLowerCase()}`:E.cerrado?'Arrastrá una esquina para corregir el contorno':E.v.length>2?'Seguí marcando, o tocá la primera esquina para cerrar':E.v.length?'Tocá la esquina siguiente':'Tocá la primera esquina del lote';
const acc=()=>E.fijo?'':`<button type="button" class="btn" data-ok="Ubicación guardada" ${abierto()||mal()?'disabled':''}>Guardar ubicación</button>`;
const lienzo=()=>`<div class="mapa-u">${E.sinMapa?'<div class="sin-mapa"><div><b>El mapa no está disponible</b><p class="muted small" style="margin:6px 0 14px">Podés escribir las coordenadas de cada punto, confirmar la fracción y guardar igual.</p><button type="button" class="btn sec">Probar de nuevo</button></div></div>':`<div class="lienzo" data-lote></div>${E.fijo?'':`<div class="guia"><span>${guia()}</span></div>`}<div class="herr">${herr()}</div><div class="credito">Instituto Geográfico Nacional · OpenStreetMap</div>`}</div>`;
const ubic=(e,arriba='')=>{E={activo:'contorno',p:PUNTOS,v:LOTE7,cerrado:true,conf:false,...e};E.v=E.v.map(q=>[...q]);E.p={...E.p};usar(E.vendedor?1:0);const o=E.campo?CAMPO_:LOTE;return app('propiedades',[`propiedad/${E.campo?'campo':'lote'}`,'Volver a '+o.nombre],'Ubicación',o.sub,acc(),`${secc(1,E.campo?'revision/campo':'')}${arriba}<div class="ubi">${lienzo()}<div id="panel-15">${panel()}</div></div>`)};
const U={
 confirmar:()=>ubic({}),
 vacia:()=>ubic({v:[],cerrado:false}),
 dibujando:()=>ubic({v:LOTE7.slice(0,3),cerrado:false}),
 confirmada:()=>ubic({conf:true}),
 'sin-contorno':()=>ubic({v:[],cerrado:false,conf:true,activo:'privado'}),
 cruzado:()=>ubic({v:CRUZADO}),
 cambiada:()=>ubic({},aviso('Hay que confirmar la fracción de nuevo','Martín Ojeda cambió la superficie ofrecida, de 2.800 m² a 3.000 m². Revisala y confirmá.')),
 copiada:()=>ubic({},aviso('Copiada de la versión publicada','Volvé a confirmar la fracción si sigue siendo la misma. Lo publicado no cambia hasta que se apruebe.',true)),
 'sin-mapa':()=>ubic({v:[],cerrado:false,sinMapa:true}),
 congelada:()=>ubic({conf:true,fijo:true},aviso('Está en revisión','No se puede cambiar hasta que se apruebe o se devuelva.')),
 campo:()=>ubic({campo:true,v:CAMPO,p:{...PUNTOS,entrada:mover(-50,-291)}}),
 vendedor:()=>ubic({vendedor:true}),
};

/* ---------- Revisión ---------- */
const lista=items=>`<ul class="chk">${items.map(([t,c,e])=>`<li><span>${t}</span>${st(c,e)}</li>`).join('')}</ul>`;
const specs=d=>`<dl class="specs">${d.map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>`;
const DATOS=[['Operación','Venta'],['Tipo','Lote'],['Loteo','Los Sauces'],['Número de lote','7'],['Superficie','3.000 m²'],['Precio total','USD 45.000'],['Financiación','No informada'],['Acceso','Calle de tierra']];
const checks=(f,p)=>`<div class="box"><h2>Antes de publicar</h2>${lista([['Superficie ofrecida','ok','Lista'],['Fracción confirmada',f?'ok':'no',f?'Lista':'Falta'],['Precio','ok','Listo'],['Nombre y paraje','ok','Listos'],['Zona en el mapa','ok','Lista'],['Permiso del propietario',p?'ok':'no',p?'Dado':'Falta']])}</div>`;
const desp=(t,ops)=>`<details class="acciones"><summary class="btn">${t} <span aria-hidden="true">▾</span></summary><div class="desp">${ops.map(([a,b,dis])=>`<button type="button" ${dis?'disabled':''}><b>${a}</b><small>${b}</small></button>`).join('')}</div></details>`;
const cajaFraccion=conf=>`<div class="box frac"><h2>Fracción que se vende ${conf?st('ok','Confirmada'):st('rev','Sin confirmar')}</h2><div class="kv"><span>Lote</span><b>7 · Loteo Los Sauces</b></div><div class="kv"><span>Superficie ofrecida</span><b>3.000 m²</b></div><div class="kv"><span>Medida del dibujo</span><b>${medida(area(LOTE7))}</b></div><p class="muted small" style="margin-top:10px">El contorno es interno: no se publica. <a class="enlace-t" href="#ubicacion/${conf?'congelada':'confirmar'}">Ver en el mapa</a></p></div>`;
const permisoForm=`<div class="box permiso"><h2>Permiso del propietario</h2><p class="muted small" style="margin-bottom:12px">Sin permiso no se puede publicar. Si después se cambian los datos, el contorno o la fracción, hay que confirmarlo de nuevo.</p><div class="seg" role="radiogroup" aria-label="Decisión"><label><input type="radio" name="dec" checked>Autoriza publicar</label><label><input type="radio" name="dec">No autoriza</label></div><div class="field"><label>Constancia</label><input placeholder="Por ejemplo, folio 17 firmado por el propietario"></div><div class="field"><label>Fecha en que se confirmó</label><input type="date" value="2026-12-29"></div><button type="button" class="btn sec full" data-ok="Permiso guardado">Guardar permiso</button></div>`;
const permisoEspera=`<div class="box"><h2>Permiso del propietario</h2><p class="muted small">Se da después de confirmar la fracción: confirmarla más tarde lo anula.</p></div>`;
const permisoDado=`<div class="box"><h2>Permiso del propietario</h2>${lista([['Autoriza publicar','ok','Sí']])}<p class="muted small">Folio 17 firmado por el propietario · 29/12/2026</p></div>`;
const historial=ev=>`<div class="box"><h2>Historial</h2>${ev?`<ul class="hist"><li><b>Enviada a revisión</b><small>Martín Ojeda · 29/12/2026 10:42</small></li></ul>`:'<p class="muted small">Todavía no se envió a revisión.</p>'}</div>`;
const revision=(perfil,sub,acciones,arriba,conf,costado)=>{usar(perfil);return app('propiedades',['propiedad/lote','Volver a Lote 7'],'Revisión',sub,acciones,`<div class="cols rev"><div>${arriba}${cajaFraccion(conf)}<div class="box"><h2>Datos a publicar</h2>${specs(DATOS)}</div></div><div>${costado}</div></div>`)};
const falta=(t,b)=>`<div class="aviso"><div><b>Falta confirmar la fracción</b><p>${t}</p>${b?'<p style="margin-top:8px"><a class="btn sec" href="#ubicacion/confirmar">Ir a Ubicación</a></p>':''}</div></div>`;
const R={
 'falta-fraccion':()=>revision(0,'Lote 7 · borrador de Martín Ojeda',desp('Acciones',[['Enviar a revisión','Falta confirmar la fracción',true],['Tomar el borrador','Cerrás este borrador y seguís con una copia a tu nombre']]),falta('Confirmá en Ubicación qué se vende y su superficie. Después das el permiso del propietario.',true),false,checks(false,false)+permisoEspera+historial()),
 permiso:()=>revision(0,'Lote 7 · borrador de Martín Ojeda',desp('Acciones',[['Enviar a revisión','Después la aprobás vos'],['Tomar el borrador','Cerrás este borrador y seguís con una copia a tu nombre']]),'',true,checks(true,false)+permisoForm+historial()),
 lista:()=>revision(0,'Lote 7 · enviada por Martín Ojeda',desp('Decidir',[['Aprobar y publicar','Queda publicado solo este lote'],['Devolver','Vuelve a borrador con tu motivo']]),'',true,checks(true,true)+permisoDado+historial(1)),
 vendedor:()=>revision(1,'Lote 7 · borrador','<button type="button" class="btn" disabled>Enviar a revisión</button>',falta('La confirma el encargado en Ubicación. Avisale: sin eso no se puede enviar.'),false,checks(false,false)+historial()),
};

/* ---------- Datos: lote y loteo ---------- */
const sel=(l,op,v,ex='')=>`<div class="field"><label>${l}</label><select ${ex}>${op.map(o=>`<option ${o===v?'selected':''}>${o}</option>`).join('')}</select></div>`;
let L={};
const bloque=()=>{const en=L.en;
 if(L.fijo)return`<div class="sub-l ancho"><div class="grid2">${campo('Loteo','Los Sauces','disabled')}${campo('Número de lote','7','disabled')}</div><p class="ayuda">No se cambian después de cargarlo.</p></div>`;
 return`<div class="sub-l ancho"><div class="seg" role="radiogroup" aria-label="A qué pertenece"><label><input type="radio" name="en" value="no" ${en?'':'checked'}>Lote suelto</label><label><input type="radio" name="en" value="si" ${en?'checked':''}>Parte de un loteo</label></div>${en?`<div class="grid2"><div class="field"><label>Loteo</label><select data-loteo><option ${L.nuevo?'':'selected'}>Los Sauces</option><option>El Molino</option><option value="nuevo" ${L.nuevo?'selected':''}>+ Cargar un loteo nuevo</option></select></div><div class="field"><label>Número de lote</label><input value="${L.repetido?'8':L.nuevo?'1':'7'}" ${L.repetido?'class="bad" aria-invalid="true"':''}>${L.repetido?'<p class="err" role="alert">Ya hay un lote 8 en Los Sauces. Revisá el número.</p>':''}</div>${L.nuevo?`<div class="ancho">${campo('Nombre del loteo','Altos del Arroyo')}<p class="ayuda">Solo agrupa los lotes. No se publica ni lleva cuenta de cuántos quedan.</p></div>`:''}</div>`:'<p class="ayuda" style="margin-top:0">No pertenece a ningún conjunto.</p>'}</div>`};
const editor=e=>{L={en:true,...e};E={};usar(0);const f=L.fijo;return app('propiedades',f?['propiedad/lote','Volver a Lote 7']:['propiedades','Volver a Propiedades'],f?'Editar datos':'Nueva propiedad',f?LOTE.sub:'Se guarda como borrador','<button type="button" class="btn" data-ok="Borrador guardado">Guardar borrador</button>',`${f?secc(0):''}<div class="cols"><form class="box" onsubmit="return false"><div class="grid2">${campo('Nombre',L.nuevo?'Lote 1':L.repetido?'Lote 8':'Lote 7')}${campo('Referencia',L.nuevo?'LA-030':L.repetido?'LA-023':'LA-021',f?'disabled':'')}${sel('Tipo',['Campo','Lote','Casa','Departamento','Local'],'Lote',f?'disabled':'')}${sel('Operación',['Venta','Alquiler'],'Venta',f?'disabled':'')}<div class="ancho" id="bloque-l">${bloque()}</div>${campo('Paraje','Paraje La Porteña')}${campo('Superficie ofrecida (m²)','3.000')}${f?'<p class="ayuda ancho">La fracción está confirmada con 3.000 m². Si cambiás la superficie, hay que confirmarla de nuevo.</p>':''}${campo('Uso actual','Baldío')}${campo('Acceso','Calle de tierra')}</div><div class="field"><label>Descripción pública</label><textarea>Lote sobre calle interna, a metros del camino principal.</textarea></div></form><div class="box"><h2>Precio</h2><div class="seg" role="radiogroup"><label><input type="radio" name="modo">Pendiente</label><label><input type="radio" name="modo">A consultar</label><label><input type="radio" name="modo" checked>Informado</label></div>${sel('Moneda',['USD','ARS'],'USD')}${campo('Importe','45.000')}<div class="seg" role="radiogroup"><label><input type="radio" name="base" checked>Precio total</label><label><input type="radio" name="base">Por hectárea</label></div><p class="leido">Se lee <b>USD 45.000,00</b>, precio total.</p></div></div>`)};
const D={'nuevo-lote':()=>editor({}),'loteo-nuevo':()=>editor({nuevo:true}),repetido:()=>editor({repetido:true}),lote:()=>editor({fijo:true})};

/* ---------- Detalle y cartera ---------- */
const detalle=()=>{usar(0);return app('propiedades',['propiedades','Volver a Propiedades'],'Lote 7 '+st('off','Borrador'),'LA-021 · Loteo Los Sauces, lote 7 · Paraje La Porteña','<a class="btn" href="#editor/lote">Editar</a>',`<div class="cols"><div class="box"><h2>Datos</h2>${specs(DATOS)}</div><div class="box"><h2>Publicación</h2><div class="kv"><span>Estado</span><b>Borrador</b></div><div class="kv"><span>Fracción</span><b>Sin confirmar</b></div><p style="margin-top:12px"><a class="btn sec full" href="#revision/falta-fraccion">Ver revisión</a></p></div></div>`)};
const cartera=()=>{usar(0);const f=[['lote','Lote 7','LA-021 · Loteo Los Sauces, lote 7','3.000 m²','USD 45.000',st('res','Reservada')],['lote','Lote 8','LA-022 · Loteo Los Sauces, lote 8','3.000 m²','USD 45.000',st('ok','Disponible')],['campo','Campo La Aurora','LA-014 · Paraje La Porteña','36,1 ha','USD 282.000',st('ok','Disponible')]];
 return app('propiedades',null,'Propiedades','3 en total','<a class="btn" href="#editor/nuevo-lote">+ Nueva propiedad</a>',`<form class="bar" onsubmit="return false"><input placeholder="Buscar por nombre o referencia" aria-label="Buscar"><select aria-label="Tipo"><option>Todos los tipos</option><option>Campos</option><option>Lotes</option></select></form><table><thead><tr><th></th><th>Propiedad</th><th>Superficie</th><th>Precio</th><th>Estado</th><th></th></tr></thead><tbody>${f.map(([h,n,r,s,p,e])=>`<tr data-ir="propiedad/${h}"><td style="width:90px"><div class="thumb sinfoto" aria-label="Sin fotos"></div></td><td><b>${n}</b><div class="muted small">${r}</div></td><td>${s}</td><td>${p}</td><td>${e}</td><td><div class="fila-acc"><a class="btn sec sm" href="#propiedad/${h}">Ver detalle</a></div></td></tr>`).join('')}</tbody></table>`)};

/* ---------- Mapa ---------- */
const IGN={type:'raster',tileSize:256,scheme:'tms',minzoom:3,maxzoom:18,tiles:['https://wms.ign.gob.ar/geoserver/gwc/service/tms/1.0.0/capabaseargenmap@EPSG%3A3857@png/{z}/{x}/{y}.png']};
let m,marcas=[];
const trazo=()=>{const v=E.v;if(!m)return;const f=[];if(v.length>1)f.push({type:'Feature',properties:{},geometry:E.cerrado?{type:'Polygon',coordinates:[[...v,v[0]]]}:{type:'LineString',coordinates:v}});m.getSource('contorno').setData({type:'FeatureCollection',features:f});const c=mal()?'#b3261e':'#1d4ed8';m.setPaintProperty('contorno-b','line-color',c);m.setPaintProperty('contorno-f','fill-color',c)};
const dibujar=()=>{if(!m)return;marcas.forEach(x=>x.remove());marcas=[];
 ['privado','publico','entrada'].filter(k=>E.p[k]).forEach(k=>{const n=document.createElement('div');n.className='pin '+k;n.textContent=NOMBRE[k][1];n.setAttribute('aria-label',NOMBRE[k][0]);if(E.activo==='contorno'&&!E.fijo)n.style.pointerEvents='none';marcas.push(new maplibregl.Marker({element:n}).setLngLat(E.p[k]).addTo(m))});
 if(E.activo==='contorno'&&!E.fijo)E.v.forEach((q,i)=>{const n=document.createElement('div');n.className='vert'+(i===0&&abierto()&&E.v.length>2?' primero':'')+(mal()?' mal':'');n.setAttribute('aria-label',`Esquina ${i+1}`);const k=new maplibregl.Marker({element:n,draggable:true}).setLngLat(q).addTo(m);k.on('drag',()=>{const l=k.getLngLat();E.v[i]=[l.lng,l.lat];trazo()});k.on('dragend',()=>{E.conf=false;refrescar()});n.addEventListener('click',ev=>{ev.stopPropagation();if(i===0&&abierto()&&E.v.length>2)hacer('cerrar')});marcas.push(k)});
 trazo()};
const refrescar=()=>{document.getElementById('panel-15').innerHTML=panel();document.querySelector('.head .row').innerHTML=acc();const g=document.querySelector('.mapa-u .guia span');if(g)g.textContent=guia();const h=document.querySelector('.herr');if(h)h.innerHTML=herr();dibujar()};
const hacer=q=>{if(q==='cerrar')E.cerrado=true;else if(q==='deshacer')E.v.pop();else if(q==='borrar'){E.v=[];E.cerrado=false}E.conf=false;refrescar()};
const encuadrar=n=>{const b=new maplibregl.LngLatBounds();(E.campo?CAMPO:LOTE7).forEach(q=>b.extend(q));b.extend(E.p.entrada);n.fitBounds(b,{padding:innerWidth<900?{top:95,bottom:100,left:50,right:60}:{top:80,bottom:105,left:80,right:80},duration:0,maxZoom:18.6})};
const montar=()=>{m=null;const el=document.querySelector('[data-lote]');if(!el)return;const n=new maplibregl.Map({container:el,center:C,zoom:17,maxZoom:19,attributionControl:false,fadeDuration:0,doubleClickZoom:false,style:{version:8,sources:{ign:IGN},layers:[{id:'ign',type:'raster',source:'ign'}]}});mapas.push(n);n.scrollZoom.disable();n.addControl(new maplibregl.NavigationControl({showCompass:false}),'top-right');
 n.on('load',()=>{m=n;n.addSource('contorno',{type:'geojson',data:{type:'FeatureCollection',features:[]}});n.addLayer({id:'contorno-f',type:'fill',source:'contorno',filter:['==','$type','Polygon'],paint:{'fill-color':'#1d4ed8','fill-opacity':.16}});n.addLayer({id:'contorno-b',type:'line',source:'contorno',paint:{'line-color':'#1d4ed8','line-width':3}});encuadrar(n);dibujar();n.once('idle',()=>{el.dataset.listo=1})});
 n.on('click',e=>{if(E.fijo)return;const q=[e.lngLat.lng,e.lngLat.lat];if(E.activo!=='contorno')E.p[E.activo]=q;else if(E.cerrado)return;else{E.v.push(q);E.conf=false}refrescar()})};
addEventListener('change',e=>{const t=e.target;if(t.name==='marcar15'){E.activo=t.value;refrescar();document.querySelector(`[name=marcar15][value=${t.value}]`).focus()}else if('conf'in t.dataset){E.conf=t.checked;refrescar();document.querySelector('[data-conf]').focus()}else if(t.name==='en'||'loteo'in t.dataset){if(t.name==='en')L.en=t.value==='si';else L.nuevo=t.value==='nuevo';L.repetido=false;document.getElementById('bloque-l').innerHTML=bloque()}});
addEventListener('click',e=>{const b=e.target.closest('[data-c15]');if(b)hacer(b.dataset.c15)});

// El campo usa las pantallas de C-08 y C-10, con los vínculos de acá.
const campoAntes={editor:S.editor,propiedad:S.propiedad,revision:S.revision};
const deCampo=k=>campoAntes[k](k==='revision'?'ubicacion':'LA-014').replace(/#(ubicacion|editor|propiedad|revision)\/[\w-]+/g,'#$1/campo');
S.ubicacion=r=>(U[r]||U.confirmar)();
S.revision=r=>r==='campo'?deCampo('revision'):(R[r]||R['falta-fraccion'])();
S.editor=r=>r==='campo'?deCampo('editor'):(D[r]||D['nuevo-lote'])();
S.propiedad=r=>r==='campo'?deCampo('propiedad'):detalle();S.propiedades=cartera;
Object.keys(GRUPOS).forEach(k=>delete GRUPOS[k]);
GRUPOS['1 · Cargar un lote']={'editor/nuevo-lote':'Lote de un loteo','editor/loteo-nuevo':'Cargar un loteo nuevo','editor/repetido':'Número repetido','editor/lote':'Editar un lote confirmado',propiedades:'Cartera con lotes','propiedad/lote':'Detalle del lote'};
GRUPOS['2 · Contorno y fracción (encargado)']={'ubicacion/vacia':'Sin dibujar','ubicacion/dibujando':'Dibujando','ubicacion/confirmar':'Dibujado, sin confirmar','ubicacion/confirmada':'Confirmada','ubicacion/sin-contorno':'Confirmada sin dibujo','ubicacion/cruzado':'Contorno que se cruza','ubicacion/cambiada':'Cambió la superficie','ubicacion/copiada':'Editar una publicada','ubicacion/sin-mapa':'Mapa no disponible','ubicacion/congelada':'En revisión','ubicacion/campo':'Contorno de un campo'};
GRUPOS['3 · Revisión (encargado)']={'revision/falta-fraccion':'Falta la fracción','revision/permiso':'Dar el permiso','revision/lista':'Lista para aprobar'};
GRUPOS['Vendedor y colaborador']={'ubicacion/vendedor':'Proponer el contorno','revision/vendedor':'Falta la fracción'};
addEventListener('hashchange',montar);
const todas=Object.values(GRUPOS).flatMap(Object.keys),ir=todas.includes(window.INICIAL)?window.INICIAL:'ubicacion/confirmar';
if(location.hash.slice(1)===ir){pintar();montar()}else location.hash=ir;
window.C15_PANTALLAS=todas;
})();
