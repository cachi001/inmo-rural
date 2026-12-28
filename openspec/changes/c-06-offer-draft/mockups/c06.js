/* C-06: cartera, detalle y editor de datos. Lo demás de la maqueta de C-04 queda igual. */
(()=>{
const BORRADORES=[
 {ref:'LA-014',nombre:'Campo La Aurora',tipo:'Campo',paraje:'Paraje La Porteña',sup:'36,1 ha',precio:'USD 282.000',pie:'USD 7.800 por ha',op:'Venta'},
 {ref:'LA-016',nombre:'Fracción San Ceferino',tipo:'Campo',paraje:'Paraje San Ceferino',sup:'13 ha',precio:'Sin precio',pie:'',op:'Venta'},
 {ref:'LA-018',nombre:'Casa del Monte',tipo:'Casa',paraje:'Camino La Porteña',sup:'140 m² cubiertos',precio:'USD 95.000',pie:'',op:'Venta'}];
const chip='<span class="st off">Borrador</span>';
const sinFoto='<div class="thumb sinfoto" aria-label="Sin fotos"></div>';
const css=document.createElement('style');
css.textContent='.sinfoto{background:var(--soft);border:1px solid var(--line)}.seg{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:14px}.seg label{border:1px solid var(--line2);border-radius:8px;padding:8px 12px;min-height:40px;font-size:14px;cursor:pointer;display:flex;align-items:center;gap:6px}.seg label:has(input:checked){background:#181818;border-color:#181818;color:#fff}.seg label{position:relative}.seg input{position:absolute;opacity:0;width:1px;height:1px;min-height:0;padding:0}.leido{font-size:13px;color:var(--muted);margin:-8px 0 14px}.leido b{color:var(--ink)}.alerta{border:1px solid var(--red);border-radius:12px;padding:16px 18px;margin-bottom:14px}.alerta h2{font-size:16px;color:var(--red);margin-bottom:6px}.alerta table{margin:10px 0}.ancho{grid-column:1/-1}';
document.head.append(css);
const css2=document.createElement('style');css2.textContent=`
/* Revisión 2: celular pensado para el pulgar y avisos con fondo. */
.alerta{border:1px solid #efc4bf!important;background:#fdf3f2;border-radius:14px;padding:18px!important}
.alerta h2{color:#8c1d17!important}.alerta p{color:#4a2a28}
.alerta table{background:#fff;border-color:#efd5d2;margin:14px 0!important}
.alerta th{background:#faf0ef}
/* Más de una acción: un botón con desplegable. */
.acciones{position:relative;display:inline-block}
.acciones summary{list-style:none;cursor:pointer}.acciones summary::-webkit-details-marker{display:none}
.acciones .desp{position:absolute;left:0;top:calc(100% + 6px);z-index:30;min-width:290px;background:#fff;border:1px solid var(--line2);border-radius:12px;padding:6px;box-shadow:0 12px 32px rgb(0 0 0/.14)}
.acciones .desp button{display:block;width:100%;text-align:left;background:none;border:0;border-radius:8px;padding:10px 12px;cursor:pointer;font:inherit;color:var(--ink)}
.acciones .desp button:hover{background:var(--soft)}
.acciones .desp b{display:block;font-size:14px}.acciones .desp small{color:var(--muted);font-size:12px}
@media(max-width:899px){
 .acciones{display:block}.acciones summary{width:100%}.acciones .desp{position:static;min-width:0;margin-top:8px;box-shadow:none}
 .side a.it{display:none!important}
 .side .sw{flex:1;min-width:0;margin:0!important}
 .side{flex-wrap:nowrap!important;gap:8px;position:sticky!important;top:0;z-index:25}
 .nav-m{display:block!important;position:relative;order:5}
 .nav-m summary{list-style:none;cursor:pointer;width:44px;height:44px;display:grid;place-items:center;border:1px solid var(--line2);border-radius:10px;font-size:20px}
 .nav-m summary::-webkit-details-marker{display:none}
 .nav-m div{position:absolute;right:0;top:50px;width:250px;background:#fff;border:1px solid var(--line2);border-radius:12px;padding:6px;box-shadow:0 12px 32px rgb(0 0 0/.16)}
 .nav-m div a.it{display:flex!important;margin:0!important;padding:12px}
 .main{padding-bottom:104px!important}
 .pest{scrollbar-width:none}.pest::-webkit-scrollbar{display:none}
 .head{margin-bottom:14px!important}
 .head .row:has(.btn){position:fixed;left:0;right:0;bottom:0;z-index:20;background:#fff;border-top:1px solid var(--line);padding:12px 16px calc(12px + env(safe-area-inset-bottom));margin:0}
 .head .row .btn{width:100%}
 .steps{display:grid!important;grid-template-columns:repeat(4,1fr);gap:0!important}
 .steps a{flex-direction:column;gap:4px!important;padding:8px 2px!important;font-size:12px!important;justify-content:center}
 .bar{display:grid!important;grid-template-columns:1fr}
 .bar input,.bar select{width:100%!important;max-width:none!important}
 main table:not(.alerta table){background:transparent!important;border:0!important}
 main table:not(.alerta table) tbody tr[data-ir]{display:grid!important;grid-template-columns:64px 1fr auto;gap:4px 12px;align-items:start;background:#fff;border:1px solid var(--line)!important;border-radius:14px;padding:14px!important;margin-bottom:10px}
 main table:not(.alerta table) tbody tr[data-ir] td{display:block;width:auto!important;padding:0!important;border:0!important}
 tr[data-ir] td:nth-child(1){grid-row:1/span 3}
 tr[data-ir] td:nth-child(2){grid-column:2/-1}
 tr[data-ir] td:nth-child(3){grid-column:2/-1;color:var(--muted);font-size:13px}
 tr[data-ir] td:nth-child(4){grid-column:2;font-weight:700;font-size:16px;align-self:center}
 tr[data-ir] td:nth-child(5){grid-column:3;grid-row:auto;align-self:center}
 tr[data-ir] td:nth-child(6){display:none!important}
 .alerta table{display:block;background:transparent!important;border:0!important}
 .alerta thead{display:none}
 .alerta tbody{display:block}
 .alerta tr{display:grid!important;grid-template-columns:1fr 1fr;background:#fff;border:1px solid #efd5d2!important;border-radius:10px;padding:12px!important;margin-bottom:8px;gap:6px 12px}
 .alerta td{display:block;width:auto!important;padding:0!important;border:0!important}
 .alerta td:first-child{grid-column:1/-1;font-weight:700}
 .alerta td[data-l]::before{content:attr(data-l);display:block;font-size:12px;color:var(--muted);margin-bottom:2px}
}`;document.head.append(css2);
const css3=document.createElement('style');css3.textContent=`
/* Revisión 3: sin pasos, sin tarjetas blancas y sin rosa. */
.steps{display:none!important}
.main .box{background:transparent!important;border:0!important;border-radius:0!important;padding:0!important}
.main .box+.box{margin-top:24px;padding-top:24px!important;border-top:1px solid var(--line2)!important}
.main .cols>.box+*,.main .cols>*+.box{border-left:1px solid var(--line2)!important;padding-left:24px!important}
.alerta{background:#fff!important;border:1px solid var(--line2)!important;border-radius:12px}
.alerta h2{color:var(--ink)!important;display:flex;gap:10px;align-items:flex-start}
.alerta h2::before{content:"!";flex:none;display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#ffb545;color:#2b1a00;font-size:13px}
.alerta p{color:var(--muted)!important}
.alerta table{border:0!important;border-radius:0!important}.alerta th{background:transparent!important;color:var(--muted)}
@media(min-width:900px){.main .cols>*{margin-top:0!important;padding-top:0!important;border-top:0!important}}
@media(max-width:899px){
 .main .cols>*{border-left:0!important;padding-left:0!important}
 .main .cols>*+*{margin-top:24px;padding-top:24px!important;border-top:1px solid var(--line2)!important}
 main table:not(.alerta table) tbody tr[data-ir]{background:transparent!important;border:0!important;border-bottom:1px solid var(--line2)!important;border-radius:0!important;padding:14px 0!important;margin:0}
 tr[data-ir] .sinfoto{background:#e4e9e3}
 .alerta tr{border:0!important;border-top:1px solid var(--line)!important;border-radius:0!important;padding:12px 0!important;margin:0!important;background:transparent!important}
}`;document.head.append(css3);
const fila=p=>`<tr data-ir="propiedad/${p.ref}"><td style="width:90px">${sinFoto}</td><td><b>${p.nombre}</b><div class="muted small">${p.ref} · ${p.paraje}</div></td><td>${p.sup}</td><td>${p.precio}</td><td>${chip}</td><td><div class="fila-acc"><a class="btn sec sm" href="#propiedad/${p.ref}">Ver detalle</a></div></td></tr>`;
const pest=n=>`<div class="pest" role="group" aria-label="Estado">${[['Todas',n],['Disponibles',0],['Reservadas',0],['Vendidas',0],['Ocultas',0],['En revisión',0],['Borradores',n]].map(([t,c],i)=>`<button type="button" aria-pressed="${i===0}">${t} <b>${c}</b></button>`).join('')}</div>`;
const barra='<form class="bar" onsubmit="return false"><input placeholder="Buscar por nombre o referencia" aria-label="Buscar"><select aria-label="Tipo"><option>Todos los tipos</option><option>Campos</option><option>Lotes</option><option>Casas</option><option>Departamentos</option><option>Locales</option></select></form>';
const nueva='<a class="btn" href="#editor/nueva">+ Nueva propiedad</a>';
const cartera=()=>app('propiedades',null,'Propiedades',BORRADORES.length+' en total',nueva,`${pest(BORRADORES.length)}${barra}<table><thead><tr><th></th><th>Propiedad</th><th>Superficie</th><th>Precio</th><th>Estado</th><th></th></tr></thead><tbody>${BORRADORES.map(fila).join('')}</tbody></table>`);
const vacia=()=>app('propiedades',null,'Propiedades','0 en total','',`<div class="empty"><h3>Todavía no cargaste propiedades</h3><p class="muted">Se guardan como borrador y nadie las ve hasta que se aprueben.</p><p style="margin-top:14px">${nueva}</p></div>`);
const lista=d=>`<dl class="specs">${d.map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl>`;
const detalle=()=>app('propiedades',['propiedades','Volver a Propiedades'],'Campo La Aurora '+chip,'LA-014 · Paraje La Porteña','<a class="btn" href="#editor/LA-014">Editar</a>',`<div class="box"><h2>Datos</h2>${lista([['Operación','Venta'],['Tipo','Campo'],['Superficie','36,1 ha'],['Precio por hectárea','USD 7.800'],['Precio total','USD 281.580'],['Financiación','No informada'],['Uso actual','Agrícola'],['Acceso','Camino rural'],['Agua','Molino y tanque'],['Mejoras','Alambrado perimetral']])}<p style="margin-top:14px">Campo agrícola sobre camino rural, con cortina de árboles al noreste y vista a las sierras.</p></div>`);
const pasos=()=>`<nav class="steps" aria-label="Pasos de carga">${['Datos','Ubicación','Fotos','Revisión'].map((x,i)=>`<a ${i===0?'aria-current="step" href="#editor/LA-014"':'aria-disabled="true" title="Todavía no está disponible" style="opacity:.45"'}><i>${i+1}</i>${x}</a>`).join('')}</nav>`;
const c=(l,v,ex='')=>campo(l,v,ex);
const sel=(l,op,v)=>`<div class="field"><label>${l}</label><select>${op.map(o=>`<option ${o===v?'selected':''}>${o}</option>`).join('')}</select></div>`;
const radio=(n,op,v)=>`<div class="seg" role="radiogroup">${op.map(o=>`<label><input type="radio" name="${n}" ${o===v?'checked':''}>${o}</label>`).join('')}</div>`;
const editor=modo=>{
 const nueva=modo==='nueva',casa=modo==='casa',error=modo==='error',choque=modo==='conflicto';
 const v=x=>nueva?'':x;
 const medidas=casa?`${c('Superficie cubierta (m²)','140')}${c('Superficie del terreno (m², opcional)','600')}`:`${c('Superficie ofrecida (ha)',v('36,1'),'inputmode="decimal"')}<div></div>`;
 const modoPrecio=nueva?'Pendiente':'Informado';
 const precio=`<h2>Precio</h2>${radio('modo',['Pendiente','A consultar','Informado'],modoPrecio)}${modoPrecio==='Informado'?`${sel('Moneda',['USD','ARS'],'USD')}<div class="field"><label>Importe</label><input inputmode="decimal" value="${error?'7,800.00':casa?'95.000':'7.800'}" ${error?'class="bad" aria-invalid="true"':''}>${error?'<p class="err" role="alert">No se entiende «7,800.00». Escribilo como 7.800 o 7.800,00.</p>':''}</div>${casa?'<p class="leido">Se lee <b>USD 95.000,00</b>, precio total.</p>':radio('base',['Precio total','Por hectárea'],'Por hectárea')}${error||casa?'':'<p class="leido">Se lee <b>USD 7.800,00 por hectárea</b>.<br>Total por 36,1 ha: <b>USD 281.580,00</b></p>'}`:modoPrecio==='Pendiente'?'<p class="muted small">Sin precio todavía. Se puede guardar igual.</p>':'<p class="muted small">Se muestra «A consultar».</p>'}<div class="field"><label>Financiación</label><input placeholder="Solo si la hay"></div>`;
 const aviso=choque?`<div class="alerta" role="alert"><h2>Otra persona guardó cambios mientras editabas</h2><p>Lo que escribiste sigue acá. Compará antes de guardar.</p><table><thead><tr><th>Campo</th><th>Guardado ahora</th><th>Lo tuyo</th></tr></thead><tbody><tr><td>Importe</td><td data-l="Guardado ahora">USD 8.000 por ha</td><td data-l="Lo tuyo">USD 7.800 por ha</td></tr><tr><td>Agua</td><td data-l="Guardado ahora">Perforación</td><td data-l="Lo tuyo">Molino y tanque</td></tr></tbody></table><details class="acciones"><summary class="btn">Elegir qué guardar <span aria-hidden="true">▾</span></summary><div class="desp"><button type="button"><b>Guardar lo mío</b><small>Reemplaza lo que guardó la otra persona</small></button><button type="button"><b>Quedarme con lo guardado</b><small>Descarta mis cambios</small></button></div></details></div>`:'';
 return app('propiedades',nueva?['propiedades','Volver a Propiedades']:['propiedad/LA-014','Volver a Campo La Aurora'],nueva?'Nueva propiedad':'Editar datos',nueva?'Se guarda como borrador':casa?'Casa del Monte':'Campo La Aurora',choque?'':'<button type="button" class="btn">Guardar borrador</button>',
 `${pasos()}${aviso}<div class="cols"><form class="box"><div class="grid2">${c('Nombre',v(casa?'Casa del Monte':'Campo La Aurora'))}${c('Referencia',v(casa?'LA-018':'LA-014'),nueva?'':'disabled')}${sel('Tipo',['Campo','Lote','Casa','Departamento','Local'],casa?'Casa':'Campo')}${sel('Operación',['Venta','Alquiler'],'Venta')}${c('Paraje',v(casa?'Camino La Porteña':'Paraje La Porteña'))}<div></div>${medidas}${c('Uso actual',v(casa?'Vivienda':'Agrícola'))}${c('Acceso',v('Camino rural'))}${c('Agua',v(casa?'Perforación':'Molino y tanque'))}${c('Mejoras',v(casa?'Galería y quincho':'Alambrado perimetral'))}</div><div class="field"><label>Descripción pública</label><textarea>${v(casa?'Casa de tres ambientes con monte.':'Campo agrícola sobre camino rural, con cortina de árboles al noreste.')}</textarea></div></form><div class="box">${precio}</div></div>`);
};
S.propiedades=cartera;S['cartera-vacia']=vacia;S.propiedad=detalle;S.editor=r=>editor(r==='nueva'?'nueva':r==='casa'?'casa':r==='error'?'error':r==='conflicto'?'conflicto':'campo');
Object.keys(GRUPOS).forEach(k=>delete GRUPOS[k]);
GRUPOS['C-06']={propiedades:'Cartera','cartera-vacia':'Cartera vacía','propiedad/LA-014':'Detalle','editor/nueva':'Nueva propiedad','editor/LA-014':'Editar campo','editor/casa':'Editar casa','editor/error':'Importe mal escrito','editor/conflicto':'Cambios de otra persona'};
if(!location.hash)location.hash='propiedades';else pintar();
})();

// En el celular las secciones van en un solo botón con desplegable, no en filas de botones.
const menuMovil=()=>{const side=document.querySelector('nav.side');if(!side||side.querySelector('.nav-m'))return;
  const d=document.createElement('details');d.className='nav-m';d.style.display='none';
  d.innerHTML='<summary aria-label="Abrir el menú">&#9776;</summary><div></div>';
  side.querySelectorAll(':scope > a.it').forEach(a=>d.lastElementChild.append(a.cloneNode(true)));side.append(d)};
new MutationObserver(menuMovil).observe(document.body,{childList:true,subtree:true});menuMovil();
