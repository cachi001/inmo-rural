/* C-08: por aprobar, revisión, permiso del propietario e historial. Se apoya en C-04 y C-06. Datos inventados. */
(()=>{
const css=document.createElement('style');css.textContent=`
.chk{list-style:none;margin:0;padding:0}
.chk li{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:11px 0;border-top:1px solid var(--line);font-size:14px}
.chk li:first-child{border-top:0}
.chk .st.no{background:#fdf3f2;border-color:#efc4bf;color:#8c1d17}
.aviso{display:flex;gap:12px;align-items:flex-start;border:1px solid var(--line2);background:#fff;border-radius:12px;padding:14px 16px;margin-bottom:14px}
.aviso::before{content:"!";flex:none;display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#ffb545;color:#2b1a00;font-size:13px;font-weight:700}
.aviso.ok::before{content:"✓";background:var(--mint);color:#0f4d2a}
.aviso b{display:block;margin-bottom:2px}.aviso p{margin:0;color:var(--muted);font-size:14px}
.hist{list-style:none;margin:0;padding:0}
.hist li{padding:10px 0;border-top:1px solid var(--line);font-size:14px}.hist li:first-child{border-top:0}
.hist small{display:block;color:var(--muted)}
.hist q{display:block;margin-top:4px;color:var(--ink);font-style:italic}
.fila-r{display:grid;grid-template-columns:1fr auto auto;gap:6px 16px;align-items:center;padding:14px 16px;border-top:1px solid var(--line);text-decoration:none;color:inherit}
.fila-r:first-child{border-top:0}.fila-r:hover{background:var(--soft)}
.fila-r b{display:block}.fila-r small{color:var(--muted)}
.lista-r{background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}
.permiso .seg{margin-bottom:12px}
.hoja{position:fixed;inset:0;z-index:60;display:grid;place-items:center;background:rgb(0 0 0/.35)}
.hoja .hoja-in{background:#fff;border-radius:14px;padding:20px;width:min(460px,calc(100% - 32px))}
.hoja h2{font-size:18px;margin-bottom:6px}.hoja .row{justify-content:flex-end;margin-top:14px}
.acciones .desp button[disabled]{opacity:.5;cursor:not-allowed}
.toast-ok{position:fixed;left:50%;bottom:24px;translate:-50% 0;z-index:70;background:#181818;color:#fff;border-radius:10px;padding:12px 18px;font-size:14px}
@media(max-width:899px){
 .fila-r{grid-template-columns:1fr auto}.fila-r .muted{grid-column:1/-1}
 .hoja{display:flex;align-items:flex-end}.hoja .hoja-in{width:100%!important;flex:1}.hoja .hoja-in{width:100%;border-radius:16px 16px 0 0;padding:20px 16px calc(20px + env(safe-area-inset-bottom))}
 .hoja .hoja-in::before{content:"";display:block;width:40px;height:4px;border-radius:2px;background:var(--line2);margin:-8px auto 14px}
 .hoja .row .btn{flex:1}
 .toast-ok{bottom:96px}
 .head .row:has(.acciones){display:block}.head .row .acciones,.head .row .acciones summary{width:100%}
 .head .row .acciones .desp{position:absolute;left:16px;right:16px;bottom:calc(100% + 8px);top:auto;box-shadow:0 -8px 24px rgb(0 0 0/.14)}
 .cols.rev{display:flex;flex-direction:column;align-items:stretch}.cols.rev>div:last-child{order:-1}
 .aviso .btn.sm{min-height:44px}
}`;document.head.append(css);

// El vendedor trabaja en la misma inmobiliaria que la encargada.
PERFILES[1].inmo=PERFILES[0].inmo;
const datos=()=>`<dl class="specs">${[['Operación','Venta'],['Tipo','Campo'],['Superficie','36,1 ha'],['Precio por hectárea','USD 7.800'],['Precio total','USD 281.580'],['Financiación','No informada'],['Uso actual','Agrícola'],['Acceso','Camino rural'],['Agua','Molino y tanque'],['Mejoras','Alambrado perimetral']].map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl><p style="margin-top:14px">Campo agrícola sobre camino rural, con cortina de árboles al noreste.</p>`;
const st=(c,t)=>`<span class="st ${c}">${t}</span>`;
const lista=items=>`<ul class="chk">${items.map(([t,c,e])=>`<li><span>${t}</span>${st(c,e)}</li>`).join('')}</ul>`;
const completo=[['Superficie ofrecida','ok','Lista'],['Precio','ok','Listo'],['Nombre y paraje','ok','Listos']];
const conFaltantes=[['Superficie ofrecida','no','Falta'],['Precio','no','Pendiente'],['Nombre y paraje','ok','Listos']];
const hist=ev=>`<h2>Historial</h2>${ev.length?`<ul class="hist">${ev.map(([a,q,f,m])=>`<li><b>${a}</b><small>${q} · ${f}</small>${m?`<q>${m}</q>`:''}</li>`).join('')}</ul>`:'<p class="muted small">Todavía no se envió a revisión.</p>'}`;
const desp=(titulo,ops)=>`<details class="acciones"><summary class="btn">${titulo} <span aria-hidden="true">▾</span></summary><div class="desp">${ops.map(([t,s,h,dis])=>`<button type="button" ${h?`data-ir-a="${h}"`:''} ${dis?'disabled':''}><b>${t}</b><small>${s}</small></button>`).join('')}</div></details>`;
const permisoForm=()=>`<div class="box permiso"><h2>Permiso del propietario</h2><p class="muted small" style="margin-bottom:12px">Sin permiso no se puede publicar. Si después se cambian los datos, hay que confirmarlo de nuevo.</p><div class="seg" role="radiogroup" aria-label="Decisión"><label><input type="radio" name="dec" checked>Autoriza publicar</label><label><input type="radio" name="dec">No autoriza</label></div><div class="field"><label>Constancia</label><input value="Folio 17 firmado por el propietario"></div><div class="field"><label>Fecha en que se confirmó</label><input type="date" value="2026-12-27"></div><button type="button" class="btn sec full" data-ok="Permiso guardado">Guardar permiso</button></div>`;
const permisoDado=()=>`<div class="box"><h2>Permiso del propietario</h2>${lista([['Autoriza publicar','ok','Sí']])}<p class="muted small">Folio 17 firmado por el propietario · 27/12/2026</p></div>`;
const pantalla=(sub,acc,principal,costado)=>app('propiedades',['propiedad/LA-014','Volver a Campo La Aurora'],'Revisión',sub,acc,`<div class="cols rev"><div>${principal}<div class="box"><h2>Datos a publicar</h2>${datos()}</div></div><div>${costado}</div></div>`);

const EVENTOS_ENVIADA=[['Enviada a revisión','Martín Ojeda','28/12/2026 10:42']];

const S8={
 // Encargada: lo que le mandaron a revisar.
 'por-aprobar':()=>{usar(0);return app('por-aprobar',null,'Por aprobar','3 enviadas a revisión','',`<div class="lista-r">${[['Campo La Aurora','LA-014 · Paraje La Porteña','Martín Ojeda · hoy 10:42','ok','Lista para aprobar'],['Casa del Monte','LA-018 · Camino La Porteña','Martín Ojeda · ayer 18:05','rev','Falta el permiso'],['Fracción San Ceferino','LA-016 · Paraje San Ceferino','Ana Quiroga · 26/12 09:15','ok','Lista para aprobar']].map(([n,r,q,c,e])=>`<a class="fila-r" href="#revision/${c==='rev'?'sin-permiso':'LA-014'}"><span><b>${n}</b><small>${r}</small></span>${st(c,e)}<span class="muted small">${q}</span></a>`).join('')}</div>`)},
 'por-aprobar-vacia':()=>{usar(0);return app('por-aprobar',null,'Por aprobar','Nada pendiente','',`<div class="empty"><h3>No hay nada para aprobar</h3><p class="muted">Cuando alguien envíe una propiedad a revisión, aparece acá.</p></div>`)},
 // Detalle: el acceso a la revisión.
 'propiedad':()=>{usar(0);return app('propiedades',['propiedades','Volver a Propiedades'],'Campo La Aurora '+st('rev','En revisión'),'LA-014 · Paraje La Porteña','<a class="btn" href="#revision/LA-014">Revisar</a>',`<div class="cols"><div class="box"><h2>Datos</h2>${datos()}</div><div class="box"><h2>Publicación</h2><div class="kv"><span>Estado</span><b>En revisión</b></div><div class="kv"><span>Enviada por</span><b>Martín Ojeda</b></div><div class="kv"><span>Publicada</span><b>Todavía no</b></div></div></div>`)},
 // Encargada, enviada con permiso: decide.
 'revision':()=>{usar(0);return pantalla('Campo La Aurora · enviada por Martín Ojeda',desp('Decidir',[['Aprobar y publicar','Queda publicada con estos datos','revision/aprobada'],['Devolver','Vuelve a borrador con tu motivo','revision/devolver']]),'',`<div class="box"><h2>Antes de publicar</h2>${lista([...completo,['Permiso del propietario','ok','Dado']])}</div>${permisoDado()}<div class="box">${hist(EVENTOS_ENVIADA)}</div>`)},
 'revision/devolver':()=>S8.revision()+`<div class="hoja" role="dialog" aria-modal="true" aria-labelledby="dev"><div class="hoja-in"><h2 id="dev">Devolver a borrador</h2><p class="muted small">Martín va a ver tu motivo. Lo publicado no cambia.</p><div class="field" style="margin-top:12px"><label>Motivo</label><textarea>Falta la mensura: confirmá las hectáreas con el plano.</textarea></div><div class="row"><a class="btn sec" href="#revision/LA-014">Cancelar</a><a class="btn bad" href="#revision/devuelta">Devolver</a></div></div></div>`,
 // Encargada, enviada sin permiso: no puede aprobar.
 'revision/sin-permiso':()=>{usar(0);return pantalla('Campo La Aurora · enviada por Martín Ojeda',desp('Decidir',[['Aprobar y publicar','Falta el permiso del propietario','',true],['Devolver','Vuelve a borrador: ahí das el permiso','revision/devolver']]),`<div class="aviso"><div><b>Falta el permiso del propietario</b><p>Se envió sin permiso, y ya no se puede agregar. Devolvela y dalo en el borrador; después se vuelve a enviar.</p></div></div>`,`<div class="box"><h2>Antes de publicar</h2>${lista([...completo,['Permiso del propietario','no','Falta']])}</div><div class="box">${hist(EVENTOS_ENVIADA)}</div>`)},
 // Encargada, sobre un borrador: da el permiso o toma el borrador.
 'revision/borrador':()=>{usar(0);return pantalla('Campo La Aurora · borrador de Martín Ojeda',desp('Acciones',[['Enviar a revisión','Después la aprobás vos','revision/LA-014'],['Tomar el borrador','Cerrás el de Martín y seguís con una copia a tu nombre','revision/tomar']]),'',`<div class="box"><h2>Antes de publicar</h2>${lista([...completo,['Permiso del propietario','no','Falta']])}</div>${permisoForm()}<div class="box">${hist([])}</div>`)},
 'revision/tomar':()=>S8['revision/borrador']()+`<div class="hoja" role="dialog" aria-modal="true" aria-labelledby="tom"><div class="hoja-in"><h2 id="tom">Tomar el borrador</h2><p class="muted small">El de Martín queda guardado y cerrado. Seguís con una copia a tu nombre; el permiso hay que darlo de nuevo.</p><div class="field" style="margin-top:12px"><label>Motivo</label><textarea>Martín está de licencia.</textarea></div><div class="row"><a class="btn sec" href="#revision/borrador">Cancelar</a><a class="btn" href="#revision/borrador">Tomar el borrador</a></div></div></div>`,
 // Vendedor, borrador completo pero sin permiso: avisa antes de enviar.
 'revision/vendedor':()=>{usar(1);return pantalla('Campo La Aurora · borrador','<a class="btn" href="#revision/enviada">Enviar a revisión</a>',`<div class="aviso"><div><b>Falta el permiso del propietario</b><p>Lo da la encargada sobre este borrador. Si la enviás sin permiso, no se va a poder aprobar: pedíselo antes.</p></div></div>`,`<div class="box"><h2>Antes de publicar</h2>${lista([...completo,['Permiso del propietario','no','Falta']])}</div><div class="box">${hist([])}</div>`)},
 // Vendedor, con faltantes: no se puede enviar.
 'revision/faltantes':()=>{usar(1);return pantalla('Fracción San Ceferino · borrador','<button type="button" class="btn" disabled title="Completá lo que falta">Enviar a revisión</button>',`<div class="aviso"><div><b>Faltan datos para enviar</b><p>Completá la superficie ofrecida y el precio, o elegí «A consultar».</p><p style="margin-top:8px"><a class="btn sec" href="#editor/LA-014">Completar datos</a></p></div></div>`,`<div class="box"><h2>Antes de publicar</h2>${lista([...conFaltantes,['Permiso del propietario','ok','Dado']])}</div><div class="box">${hist([])}</div>`)},
 // Vendedor, ya enviada: congelada.
 'revision/enviada':()=>{usar(1);return pantalla('Campo La Aurora · enviada a revisión','<span class="muted small">La aprueba la encargada</span>',`<div class="aviso ok"><div><b>Enviada a revisión</b><p>Mientras la revisan no se puede editar. Si la devuelven, vas a ver el motivo acá.</p></div></div>`,`<div class="box"><h2>Antes de publicar</h2>${lista([...completo,['Permiso del propietario','ok','Dado']])}</div><div class="box">${hist(EVENTOS_ENVIADA)}</div>`)},
 // Vendedor, devuelta: el motivo a la vista.
 'revision/devuelta':()=>{usar(1);return pantalla('Campo La Aurora · devuelta','<a class="btn" href="#editor/LA-014">Corregir datos</a>',`<div class="aviso"><div><b>La devolvió Lucía Ferreyra</b><p>«Falta la mensura: confirmá las hectáreas con el plano.»</p></div></div>`,`<div class="box"><h2>Antes de publicar</h2>${lista([...completo,['Permiso del propietario','no','Falta']])}</div><div class="box">${hist([['Devuelta','Lucía Ferreyra','28/12/2026 11:20','Falta la mensura: confirmá las hectáreas con el plano.'],...EVENTOS_ENVIADA])}</div>`)},
 // Encargada, recién aprobada.
 'revision/aprobada':()=>{usar(0);return app('propiedades',['propiedades','Volver a Propiedades'],'Campo La Aurora '+st('ok','Publicada'),'LA-014 · Paraje La Porteña','<a class="btn" href="#editor/LA-014">Editar</a>',`<div class="cols"><div class="box"><h2>Datos</h2>${datos()}</div><div><div class="box"><h2>Publicación</h2><div class="kv"><span>Estado</span><b>Publicada</b></div><div class="kv"><span>Aprobada por</span><b>Lucía Ferreyra</b></div><p class="muted small" style="margin-top:10px">Si editás, lo publicado no cambia hasta que apruebes la versión nueva.</p></div><div class="box">${hist([['Publicada','Lucía Ferreyra','28/12/2026 11:05'],...EVENTOS_ENVIADA])}</div></div></div><div class="toast-ok" role="status">Publicada</div>`)},
 // Otra persona decidió antes.
 'revision/conflicto':()=>{usar(0);return pantalla('Campo La Aurora · enviada por Martín Ojeda','<a class="btn" href="#revision/LA-014">Volver a cargar</a>',`<div class="aviso"><div><b>Otra persona cambió esta propiedad</b><p>No se aprobó nada. Volvé a cargar para ver cómo quedó y decidir de nuevo.</p></div></div>`,`<div class="box"><h2>Antes de publicar</h2>${lista([...completo,['Permiso del propietario','ok','Dado']])}</div>`)},
 // Sin la regla RN08 no se decide.
 'revision/sin-servicio':()=>{usar(0);return pantalla('Campo La Aurora · enviada por Martín Ojeda','<a class="btn" href="#revision/LA-014">Reintentar</a>',`<div class="aviso"><div><b>No pudimos comprobar los datos</b><p>No se aprobó nada. Esperá unos segundos y volvé a intentar.</p></div></div>`,`<div class="box"><h2>Antes de publicar</h2><p class="muted small">Sin comprobar.</p></div>`)},
};

S['por-aprobar']=S8['por-aprobar'];S['por-aprobar-vacia']=S8['por-aprobar-vacia'];S.propiedad=S8.propiedad;
S.revision=r=>(S8['revision/'+r]||S8.revision)();
Object.keys(GRUPOS).forEach(k=>delete GRUPOS[k]);
GRUPOS['C-08 · Encargada']={'por-aprobar':'Por aprobar','por-aprobar-vacia':'Por aprobar vacía','propiedad/LA-014':'Detalle en revisión','revision/LA-014':'Revisar y decidir','revision/devolver':'Devolver con motivo','revision/aprobada':'Recién publicada','revision/sin-permiso':'Enviada sin permiso','revision/borrador':'Borrador: dar el permiso','revision/tomar':'Tomar el borrador','revision/conflicto':'Otra persona decidió','revision/sin-servicio':'No se pudo comprobar'};
GRUPOS['C-08 · Vendedor']={'revision/vendedor':'Borrador sin permiso','revision/faltantes':'Faltan datos','revision/enviada':'Enviada','revision/devuelta':'Devuelta'};

// Sección nueva en el menú del encargado, debajo de Propiedades.
const sumarMenu=()=>{const side=document.querySelector('nav.side');if(!side||!esR())return;
 side.querySelectorAll('a.it[href="#propiedades"]').forEach(a=>{if(a.nextElementSibling&&a.nextElementSibling.dataset.c08)return;
  const n=a.cloneNode(true);n.dataset.c08='1';n.href='#por-aprobar';n.lastChild.textContent=' Por aprobar';
  const aca=location.hash.startsWith('#por-aprobar');n.removeAttribute('aria-current');if(aca){n.setAttribute('aria-current','page');a.removeAttribute('aria-current')}n.querySelector('svg').innerHTML='<path d="M9 11l3 3 8-8"/><path d="M20 12v7a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h11"/>';a.after(n)})};
// Nombres y perfiles actuales (M13 y M16) en la tarjeta de la cuenta.
const cuenta=()=>{const u=document.querySelector('nav.side details.user .who');if(!u||u.dataset.c08===String(SES))return;u.dataset.c08=String(SES);u.querySelector('b').textContent=esR()?'Lucía Ferreyra':'Martín Ojeda';u.querySelector('small').textContent=esR()?'Encargada':'Vendedor'};
new MutationObserver(()=>{sumarMenu();cuenta()}).observe(document.body,{childList:true,subtree:true});
// Los botones de los desplegables llevan a la pantalla siguiente de la maqueta.
document.addEventListener('click',e=>{const b=e.target.closest('[data-ir-a]');if(b){location.hash=b.dataset.irA}
 const ok=e.target.closest('[data-ok]');if(ok&&typeof avisar==='function')avisar(ok.dataset.ok)});
const todas=Object.values(GRUPOS).flatMap(Object.keys);if(!todas.includes(location.hash.slice(1)))location.hash='por-aprobar';else pintar();
})();
