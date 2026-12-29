/* C-12: reservar, liberar, cerrar, importe privado y reofertar. Se apoya en C-04, C-06 y C-08. Datos inventados. */
(()=>{
const css=document.createElement('style');css.textContent=`
.side a.it[href="#disponibilidad"]{display:none!important}
@media(min-width:900px){.hoja[role=dialog]{justify-content:center;grid-template-columns:100%}.head .acciones .desp{left:auto;right:0}}
.hoja .hoja-in{max-height:calc(100dvh - 32px);overflow-y:auto}
.hoja .field{margin-top:12px;margin-bottom:0}
.hoja .ayuda-c{color:var(--muted);font-size:13px;margin-top:4px}
.st.ven{background:#2f3a34;border-color:#2f3a34;color:#fff}
.confirma{display:flex!important;gap:10px;align-items:flex-start;font-weight:400;font-size:14px;margin-top:14px}
.confirma input{flex:none;margin-top:2px}
.nota{border-left:3px solid #ffb545;padding:2px 0 2px 12px;font-size:14px;margin-top:12px}
.importe{font-size:22px;font-weight:700;letter-spacing:-.01em}
.tarjeta-c .btn{margin-top:12px}
.acciones .desp button b.peligro{color:var(--red)}
body:has(.hoja[role=dialog]) .menu{display:none}
@media(max-width:899px){
 .menu{bottom:84px}
 .cols.com{display:flex;flex-direction:column;align-items:stretch}.cols.com>div:last-child{order:-1}
 .confirma{min-height:44px}
}`;document.head.append(css);

const st=(c,t)=>`<span class="st ${c}">${t}</span>`;
const datos=(op='Venta')=>`<div class="box"><h2>Datos</h2><dl class="specs">${[['Operación',op],['Tipo','Campo'],['Superficie','36,1 ha'],...(op==='Venta'?[['Precio por hectárea','USD 7.800'],['Precio total','USD 281.580']]:[['Precio','A consultar']]),['Uso actual','Agrícola'],['Acceso','Camino rural'],['Agua','Molino y tanque']].map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl></div>`;
const kv=l=>l.map(([a,b])=>`<div class="kv"><span>${a}</span><b>${b}</b></div>`).join('');
const hist=l=>`<div class="box"><h2>Historial comercial</h2>${l.length?`<ul class="hist">${l.map(([a,q,f,m])=>`<li><b>${a}</b><small>${q} · ${f}</small>${m?`<q>${m}</q>`:''}</li>`).join('')}</ul>`:'<p class="muted small">Todavía no tuvo reservas ni cierres.</p>'}</div>`;
const desp=ops=>`<details class="acciones"><summary class="btn">Acciones <span aria-hidden="true">▾</span></summary><div class="desp">${ops.map(([t,s,h,c])=>`<button type="button" data-ir-a="${h}"><b class="${c||''}">${t}</b><small>${s}</small></button>`).join('')}</div></details>`;
const aviso=(t,p,ok)=>`<div class="aviso ${ok?'ok':''}"><div><b>${t}</b><p>${p}</p></div></div>`;
const toast=t=>`<div class="toast-ok" role="status">${t}</div>`;
const det=({chip,acc,arriba='',lado,op,nombre='Campo La Aurora',ref='LA-014'})=>app('propiedades',['propiedades','Volver a Propiedades'],`${nombre} ${chip}`,`${ref} · Paraje La Porteña`,acc,`${arriba}<div class="cols ${lado.startsWith('<div class="box"><h2>Historial')?'':'com'}"><div>${datos(op)}</div><div>${lado}</div></div>`);
const hoja=({titulo,texto,cuerpo='',volver,boton,ir,mal,apagado})=>`<div class="hoja" role="dialog" aria-modal="true" aria-labelledby="th"><div class="hoja-in"><h2 id="th">${titulo}</h2><p class="muted small">${texto}</p>${cuerpo}<div class="row"><a class="btn sec" href="#${volver}">Cancelar</a>${apagado?`<button type="button" class="btn" disabled style="opacity:.5">${boton}</button>`:`<a class="btn ${mal?'bad':''}" href="#${ir}">${boton}</a>`}</div></div></div>`;
const area=(l,v)=>`<div class="field"><label>${l}</label><textarea>${v}</textarea></div>`;
const entrada=(l,v,ayuda='',ex='',err='')=>`<div class="field"><label>${l}</label><input value="${v}" ${ex} ${err?'class="bad" aria-invalid="true"':''}>${err?`<p class="err" role="alert">${err}</p>`:''}${ayuda?`<p class="ayuda-c">${ayuda}</p>`:''}</div>`;

const LU='Lucía Ferreyra',MA='Martín Ojeda';
const H_PUB=[];
const H_RES=[['Reservada',MA,'28/12/2026 11:40']];
const H_VEN=[['Vendida',LU,'29/12/2026 10:05'],...H_RES];
const cajaReserva=(quien=MA)=>`<div class="box"><h2>Reserva</h2>${kv([['Reservó',quien],['Desde','28/12/2026 11:40']])}<p class="muted small" style="margin-top:10px">No vence sola: sigue hasta que la encargada la libere o registre la venta.</p></div>`;
const cajaVenta=(tipo,resto=[])=>`<div class="box"><h2>${tipo==='Venta'?'Venta':'Alquiler'}</h2>${kv([['Fecha','29/12/2026'],['Registró',LU],...resto])}</div>`;
const importe=v=>`<div class="box tarjeta-c"><h2>Importe de la venta</h2>${v}<p class="muted small" style="margin-top:6px">Privado: solo lo ve la encargada.</p>`;
const pendiente=importe('<p class="importe">Pendiente</p>')+'<a class="btn sec full" href="#importe/cargar">Cargar importe</a></div>';
const cargado=importe('<p class="importe">USD 275.000,00</p>')+`<a class="btn sec full" href="#importe/corregir">Corregir importe</a><ul class="hist" style="margin-top:12px"><li><b>USD 275.000,00</b><small>${LU} · 30/12/2026 09:12</small><q>Se corrigió según la escritura.</q></li><li><b>USD 270.000,00</b><small>${LU} · 29/12/2026 10:05</small><q>Cargado al registrar la venta.</q></li></ul></div>`;

const EDITAR=['Editar','Cambiar los datos y enviarlos a revisión','propiedad/disponible'];
const accDisponible=R=>desp([['Reservar','Deja de ofrecerse','reservar/confirmar'+(R?'':'-vendedor')],...(R?[['Registrar la venta','Si ya se vendió y no estaba reservada','cerrar/directa']]:[]),EDITAR]);
const accReservada=desp([['Registrar la venta','Termina la reserva y cierra la propiedad','cerrar/venta'],['Liberar la reserva','Vuelve a estar disponible','liberar/motivo','peligro'],['Editar','Sigue reservada mientras se corrige','propiedad/reservada']]);
const reofertar='<a class="btn" href="#reofertar/datos">Volver a ofrecer</a>';

const fDisponible=(R=true,extra='',arriba='')=>{usar(R?0:1);return det({chip:st('ok','Disponible'),acc:accDisponible(R),arriba,lado:hist(H_PUB)})+extra};
const fReservada=(extra='',arriba='')=>{usar(0);return det({chip:st('res','Reservada'),acc:accReservada,arriba,lado:cajaReserva()+hist(H_RES)})+extra};
const fVendida=(caja,extra='')=>{usar(0);return det({chip:st('ven','Vendida'),acc:reofertar,lado:cajaVenta('Venta')+caja+hist(H_VEN)})+extra};
const fAlquiler=(extra='')=>{usar(0);return det({chip:st('ok','Disponible'),op:'Alquiler',nombre:'Campo Los Ceibos',ref:'LA-021',acc:desp([['Reservar','Deja de ofrecerse','reservar/confirmar'],['Registrar el alquiler','Si ya se alquiló y no estaba reservada','cerrar/alquiler'],EDITAR]),lado:hist([])})+extra};

const fecha=entrada('Fecha de la venta','2026-12-29','','type="date" max="2026-12-29"');
const imp=entrada('Importe en USD (opcional)','270.000','Privado: solo lo ve la encargada. Podés cargarlo después.','inputmode="decimal"');
const respaldo=t=>`<label class="confirma"><input type="checkbox" checked><span>${t}</span></label>`;

const PROP={
 disponible:()=>fDisponible(),
 reservada:()=>fReservada(),
 'recien-reservada':()=>fReservada(toast('Reservada')),
 liberada:()=>{usar(0);return det({chip:st('ok','Disponible'),acc:accDisponible(true),lado:hist([['Reserva liberada',LU,'29/12/2026 09:30','El interesado desistió.'],...H_RES])})+toast('Reserva liberada')},
 vendida:()=>fVendida(pendiente),
 'vendida-importe':()=>fVendida(cargado),
 alquilada:()=>{usar(0);return det({chip:st('ven','Alquilada'),op:'Alquiler',nombre:'Campo Los Ceibos',ref:'LA-021',acc:reofertar,lado:cajaVenta('Alquiler')+hist([['Alquilada',LU,'29/12/2026 10:05']])})+toast('Alquiler registrado')},
 reofertada:()=>{usar(0);return det({chip:st('off','Borrador'),ref:'LA-014-B',acc:desp([['Editar','Poné el precio y revisá los datos','propiedad/reofertada'],['Revisar','Ver qué falta, dar el permiso y enviar','propiedad/reofertada']]),arriba:aviso('Copiada de LA-014','Falta el precio y el permiso del propietario. Nadie la ve hasta que se apruebe.',true),lado:`<div class="box"><h2>Origen</h2>${kv([['Referencia anterior','LA-014'],['Cómo terminó','Vendida']])}</div>`+hist([])}).replace('USD 7.800','Pendiente').replace('USD 281.580','Pendiente')+toast('Borrador creado')},
 vendedor:()=>fDisponible(false),
 'vendedor-reservada':()=>{usar(1);return det({chip:st('res','Reservada'),acc:'<a class="btn" href="#propiedad/vendedor-reservada">Editar</a>',arriba:aviso('Está reservada: no la ofrezcas','Solo la encargada puede liberar la reserva o registrar la venta.'),lado:cajaReserva()+hist(H_RES)})},
 'vendedor-vendida':()=>{usar(1);return det({chip:st('ven','Vendida'),acc:'',lado:cajaVenta('Venta')+hist(H_VEN)})},
};
const RESERVAR={
 confirmar:()=>fDisponible(true,hoja({titulo:'Reservar Campo La Aurora',texto:'Deja de ofrecerse apenas confirmes. La reserva no vence sola.',cuerpo:'<p class="nota">El sistema no registra señas ni pagos.</p>',volver:'propiedad/disponible',boton:'Reservar',ir:'propiedad/recien-reservada'})),
 'confirmar-vendedor':()=>fDisponible(false,hoja({titulo:'Reservar Campo La Aurora',texto:'Deja de ofrecerse apenas confirmes. Después, solo la encargada puede liberarla.',cuerpo:'<p class="nota">El sistema no registra señas ni pagos.</p>',volver:'propiedad/vendedor',boton:'Reservar',ir:'propiedad/vendedor-reservada'})),
 conflicto:()=>{usar(1);return det({chip:st('res','Reservada'),acc:'',arriba:aviso('Otra persona la reservó antes','Tu reserva no se hizo. Así quedó la propiedad.'),lado:cajaReserva('Ana Quiroga')+hist([['Reservada','Ana Quiroga','28/12/2026 11:40']])})},
};
const LIBERAR={
 motivo:()=>fReservada(hoja({titulo:'Liberar la reserva',texto:'La propiedad vuelve a estar disponible y se puede ofrecer. El motivo queda en el historial.',cuerpo:area('Motivo','El interesado desistió.'),volver:'propiedad/reservada',boton:'Liberar',ir:'propiedad/liberada',mal:true})),
 oculta:()=>{usar(0);return det({chip:st('res','Reservada'),acc:accReservada,arriba:aviso('También está oculta','No se ve en el sitio. Liberar la reserva o registrar la venta no la vuelve a mostrar.'),lado:cajaReserva()+hist(H_RES)})+hoja({titulo:'Liberar la reserva',texto:'La reserva termina, pero la propiedad sigue oculta. El motivo queda en el historial.',cuerpo:area('Motivo','El interesado desistió.'),volver:'propiedad/reservada',boton:'Liberar',ir:'propiedad/liberada',mal:true})},
};
const CERRAR={
 venta:()=>fReservada(hoja({titulo:'Registrar la venta',texto:'Termina la reserva y cierra la propiedad. No se puede deshacer.',cuerpo:fecha+imp,volver:'propiedad/reservada',boton:'Registrar venta',ir:'propiedad/vendida'})),
 directa:()=>fDisponible(true,hoja({titulo:'Registrar la venta',texto:'No estaba reservada: se cierra directamente. No se puede deshacer.',cuerpo:fecha+imp+respaldo('Tengo el respaldo de esta venta fuera del sistema.'),volver:'propiedad/disponible',boton:'Registrar venta',ir:'propiedad/vendida'})),
 pendiente:()=>fReservada(hoja({titulo:'Registrar la venta',texto:'Termina la reserva y cierra la propiedad. No se puede deshacer.',cuerpo:'<p class="nota"><b>Hay cambios sin aprobar.</b> Si registrás la venta, quedan guardados pero ya no se pueden publicar.</p>'+fecha+imp,volver:'propiedad/reservada',boton:'Registrar venta',ir:'propiedad/vendida'})),
 error:()=>fReservada(hoja({titulo:'Registrar la venta',texto:'Termina la reserva y cierra la propiedad. No se puede deshacer.',cuerpo:entrada('Fecha de la venta','2027-01-15','','type="date"','La fecha no puede ser futura.')+entrada('Importe en USD (opcional)','0','','inputmode="decimal"','Tiene que ser mayor que cero. Si no lo sabés, dejalo vacío.'),volver:'propiedad/reservada',boton:'Registrar venta',apagado:true})),
 alquiler:()=>fAlquiler(hoja({titulo:'Registrar el alquiler',texto:'No estaba reservada: se cierra directamente. No se puede deshacer.',cuerpo:entrada('Fecha del alquiler','2026-12-29','','type="date" max="2026-12-29"')+respaldo('Tengo el respaldo de este alquiler fuera del sistema.'),volver:'cerrar/alquiler-antes',boton:'Registrar alquiler',ir:'propiedad/alquilada'})),
 'alquiler-antes':()=>fAlquiler(),
};
const IMPORTE={
 cargar:()=>fVendida(pendiente,hoja({titulo:'Cargar el importe',texto:'Privado: solo lo ve la encargada. No cambia el precio publicado.',cuerpo:entrada('Importe en USD','270.000','','inputmode="decimal"')+area('Motivo','Importe del boleto.'),volver:'propiedad/vendida',boton:'Guardar',ir:'propiedad/vendida-importe'})),
 corregir:()=>fVendida(cargado,hoja({titulo:'Corregir el importe',texto:'El anterior queda en el historial.',cuerpo:entrada('Importe en USD','275.000','','inputmode="decimal"')+area('Motivo','Se corrigió según la escritura.'),volver:'propiedad/vendida-importe',boton:'Guardar',ir:'propiedad/vendida-importe'})),
};
const nuevaOferta=(ref,err)=>fVendida(pendiente,hoja({titulo:'Volver a ofrecer',texto:'Crea un borrador con otra referencia y los datos de la última versión aprobada. LA-014 queda como está.',cuerpo:entrada('Referencia nueva',ref,'','',err)+`<div class="field"><label>Operación</label><div class="seg" role="radiogroup" style="margin:0"><label><input type="radio" name="opn" checked>Venta</label><label><input type="radio" name="opn">Alquiler</label></div></div><p class="nota">El precio y el permiso del propietario no se copian.</p>`,volver:'propiedad/vendida',boton:'Crear borrador',ir:'propiedad/reofertada',apagado:!!err}));
const REOFERTAR={datos:()=>nuevaOferta('LA-014-B'),repetida:()=>nuevaOferta('LA-016','Ya existe una propiedad con esa referencia.')};

// Revisión de una reservada: se puede aprobar y sigue reservada.
const revisionReservada=()=>{usar(0);const ok=['Superficie ofrecida','Precio','Nombre y paraje','Permiso del propietario'];return app('propiedades',['propiedad/reservada','Volver a Campo La Aurora'],'Revisión','Campo La Aurora · enviada por '+MA,`<details class="acciones"><summary class="btn">Decidir <span aria-hidden="true">▾</span></summary><div class="desp"><button type="button" data-ir-a="propiedad/reservada"><b>Aprobar y publicar</b><small>Se actualizan los datos y sigue reservada</small></button><button type="button" data-ir-a="propiedad/reservada"><b>Devolver</b><small>Vuelve a borrador con tu motivo</small></button></div></details>`,`${aviso('Está reservada','Podés aprobar los cambios. No se vuelve a ofrecer hasta que liberes la reserva.')}<div class="cols rev"><div>${datos()}</div><div><div class="box"><h2>Antes de publicar</h2><ul class="chk">${ok.map(t=>`<li><span>${t}</span>${st('ok','Listo')}</li>`).join('')}</ul></div></div></div>`)};

// Cartera: las pestañas Reservadas y Vendidas ya existen (C-06).
const FILAS=[['disponible','Campo La Aurora','LA-014 · Paraje La Porteña','36,1 ha','USD 7.800 por ha',st('ok','Disponible')],['reservada','Fracción San Ceferino','LA-016 · Paraje San Ceferino','13 ha','USD 8.200 por ha',st('res','Reservada')],['vendida','Casa del Monte','LA-018 · Camino La Porteña','140 m² cubiertos','USD 95.000',st('ven','Vendida')],['alquilada','Campo Los Ceibos','LA-021 · Paraje La Porteña','36,1 ha','A consultar',st('ven','Alquilada')]];
const cartera=f=>{usar(0);const v=f==='reservadas'?FILAS.slice(1,2):f==='vendidas'?FILAS.slice(2):FILAS;const p=[['Todas',4,'propiedades'],['Disponibles',1,''],['Reservadas',1,'propiedades/reservadas'],['Vendidas',2,'propiedades/vendidas'],['Ocultas',0,''],['En revisión',0,''],['Borradores',0,'']];const on=f==='reservadas'?2:f==='vendidas'?3:0;
 return app('propiedades',null,'Propiedades','4 en total','<a class="btn" href="#propiedades">+ Nueva propiedad</a>',`<div class="pest" role="group" aria-label="Estado">${p.map(([t,c,h],i)=>`<button type="button" aria-pressed="${i===on}" ${h?`data-ir-a="${h}"`:''}>${t} <b>${c}</b></button>`).join('')}</div><table><thead><tr><th></th><th>Propiedad</th><th>Superficie</th><th>Precio</th><th>Estado</th><th></th></tr></thead><tbody>${v.map(([r,n,s,h,pr,e])=>`<tr data-ir="propiedad/${r}"><td style="width:90px"><div class="thumb sinfoto" aria-label="Sin fotos"></div></td><td><b>${n}</b><div class="muted small">${s}</div></td><td>${h}</td><td>${pr}</td><td>${e}</td><td><a class="btn sec sm" href="#propiedad/${r}">Ver detalle</a></td></tr>`).join('')}</tbody></table>`)};

const de=(m,base)=>r=>(m[r]||m[base])();
S.propiedades=cartera;S.propiedad=de(PROP,'disponible');S.reservar=de(RESERVAR,'confirmar');S.liberar=de(LIBERAR,'motivo');S.cerrar=de(CERRAR,'venta');S.importe=de(IMPORTE,'cargar');S.reofertar=de(REOFERTAR,'datos');S.revision=revisionReservada;
Object.keys(GRUPOS).forEach(k=>delete GRUPOS[k]);
GRUPOS['Encargada · Reserva']={'propiedades':'Cartera','propiedad/disponible':'Disponible','reservar/confirmar':'Reservar','propiedad/reservada':'Reservada','liberar/motivo':'Liberar','liberar/oculta':'Liberar una oculta','propiedad/liberada':'Recién liberada','revision/reservada':'Aprobar cambios de una reservada'};
GRUPOS['Encargada · Cierre']={'cerrar/venta':'Venta con reserva','cerrar/directa':'Venta sin reserva','cerrar/pendiente':'Venta con cambios sin aprobar','cerrar/error':'Datos incorrectos','cerrar/alquiler':'Alquiler','propiedad/vendida':'Vendida, importe pendiente','propiedad/alquilada':'Alquilada','importe/cargar':'Cargar importe','importe/corregir':'Corregir importe','propiedad/vendida-importe':'Vendida, con importe'};
GRUPOS['Encargada · Reoferta']={'reofertar/datos':'Volver a ofrecer','reofertar/repetida':'Referencia repetida','propiedad/reofertada':'Borrador nuevo'};
GRUPOS['Vendedor']={'propiedad/vendedor':'Disponible','reservar/confirmar-vendedor':'Reservar','propiedad/vendedor-reservada':'Reservada','reservar/conflicto':'Otra persona la reservó','propiedad/vendedor-vendida':'Vendida'};
const todas=Object.values(GRUPOS).flatMap(Object.keys);
const ir=todas.includes(window.INICIAL)?window.INICIAL:'propiedad/disponible';
if(location.hash.slice(1)===ir)pintar();else location.hash=ir;
})();
