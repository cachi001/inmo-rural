/* C-13: ocultar, mostrar, proteger la ubicación, retirar y descartar. Se apoya en C-12. Datos inventados. */
(()=>{
const css=document.createElement('style');css.textContent=`
.acciones .desp button[disabled]{opacity:.6;cursor:not-allowed}
.acciones .desp hr{border:0;border-top:1px solid var(--line);margin:4px 0}
.lista-v{margin:12px 0 0 18px;font-size:14px}.lista-v li{margin-top:4px}
.err-v{border-left:3px solid var(--red);padding:2px 0 2px 12px;font-size:14px;margin-top:12px}
.hoja .btn.bad,.hoja .btn.bad:hover{background:var(--red)!important;border-color:var(--red)!important;color:#fff!important}
`;document.head.append(css);

const LU='Lucía Ferreyra',MA='Martín Ojeda',HOY='29/12/2026 15:10';
const st=(c,t)=>`<span class="st ${c}">${t}</span>`;
const OK=st('ok','Disponible'),OC=st('off','Oculta'),RET=st('off','Retirada'),BOR=st('off','Borrador'),RES=st('res','Reservada'),VEN=st('ven','Vendida');
const kv=l=>l.map(([a,b])=>`<div class="kv"><span>${a}</span><b>${b}</b></div>`).join('');
const datos=(precio='USD 7.800',total='USD 281.580')=>`<div class="box"><h2>Datos</h2><dl class="specs">${[['Operación','Venta'],['Tipo','Campo'],['Superficie','36,1 ha'],['Precio por hectárea',precio],['Precio total',total],['Uso actual','Agrícola'],['Acceso','Camino rural'],['Agua','Molino y tanque']].map(([a,b])=>`<div><dt>${a}</dt><dd>${b}</dd></div>`).join('')}</dl></div>`;
const pub=(estado,ubic='Aproximada: paraje')=>`<div class="box"><h2>Publicación</h2>${kv([['En el sitio',estado],['Ubicación',ubic]])}</div>`;
const APR=['Aprobada',LU,'20/12/2026 09:15'];
const hist=l=>`<div class="box"><h2>Historial</h2><ul class="hist">${l.map(([a,q,f,m])=>`<li><b>${a}</b><small>${q} · ${f}</small>${m?`<q>${m}</q>`:''}</li>`).join('')}</ul></div>`;
const aviso=(t,p,ok)=>`<div class="aviso ${ok?'ok':''}"><div><b>${t}</b><p>${p}</p></div></div>`;
const toast=t=>`<div class="toast-ok" role="status">${t}</div>`;
const desp=(ops,abierto)=>`<details class="acciones" ${abierto?'open':''}><summary class="btn">Acciones <span aria-hidden="true">▾</span></summary><div class="desp">${ops.map(o=>o==='-'?'<hr>':`<button type="button" ${o[2]?`data-ir-a="${o[2]}"`:'disabled'}><b class="${o[3]||''}">${o[0]}</b><small>${o[1]}</small></button>`).join('')}</div></details>`;
const det=({chip,acc='',arriba='',lado,cuerpo=datos()})=>app('propiedades',['propiedades','Volver a Propiedades'],`Campo La Aurora ${chip}`,'LA-014 · Paraje La Porteña',acc,`${arriba}<div class="cols"><div>${cuerpo}</div><div>${lado}</div></div>`);
const hoja=({titulo,texto,cuerpo='',volver,boton,ir,mal,apagado})=>`<div class="hoja" role="dialog" aria-modal="true" aria-labelledby="th"><div class="hoja-in"><h2 id="th">${titulo}</h2><p class="muted small">${texto}</p>${cuerpo}<div class="row"><a class="btn sec" href="#${volver}">Cancelar</a>${apagado?`<button type="button" class="btn" disabled style="opacity:.5">${boton}</button>`:`<a class="btn ${mal?'bad':''}" href="#${ir}">${boton}</a>`}</div></div></div>`;
const motivo=v=>`<div class="field"><label>Motivo</label><textarea maxlength="500">${v}</textarea><p class="ayuda-c">Queda en el historial y lo ve todo el equipo.</p></div>`;
const nota=t=>`<p class="nota">${t}</p>`;
const error=t=>`<p class="err-v" role="alert">${t}</p>`;
const COPIADO=nota('Lo que ya se envió por WhatsApp o se publicó en otros sitios no se borra. Solo deja de abrir el enlace.');

const EDITAR=['Editar','Cambiar los datos y enviarlos a revisión','propiedad/disponible'];
const OCULTAR=['Ocultar','Deja de verse en el sitio. Se puede volver a mostrar','visibilidad/ocultar'];
const PROTEGER=['Proteger la ubicación','La oculta hasta aprobar otra ubicación','visibilidad/proteger'];
const RETIRAR=['Retirar','Para siempre. No se puede deshacer','visibilidad/retirar','peligro'];
const MOSTRAR=['Mostrar de nuevo','Vuelve a verse en el sitio','visibilidad/mostrar'];
const SIN_RETIRAR=['Retirar','Primero liberá la reserva',''];
const H_OC=[['Ocultada',LU,HOY,'El propietario pidió pausar la venta.'],APR];
const H_PR=[['Ubicación protegida',LU,HOY,'El propietario pidió que no se vea la tranquera.'],APR];

const disponible=(extra='',abierto)=>{usar(0);return det({chip:OK,acc:desp([['Reservar','Deja de ofrecerse','propiedad/disponible'],['Registrar la venta','Si ya se vendió y no estaba reservada','propiedad/disponible'],EDITAR,'-',OCULTAR,PROTEGER,RETIRAR],abierto),lado:pub('Se ve')+hist([APR])})+extra};
const oculta=(extra='',abierto)=>{usar(0);return det({chip:OC,arriba:aviso('No se ve en el sitio','El enlace no abre y no se puede preparar una respuesta. Todavía la podés editar.'),acc:desp([MOSTRAR,EDITAR,'-',PROTEGER,RETIRAR],abierto),lado:pub('No se ve')+hist(H_OC)})+extra};
const retirada=(extra='')=>{usar(0);return det({chip:RET,arriba:aviso('Está retirada','No vuelve al sitio. Si se vende otra vez, usá «Volver a ofrecer» con otra referencia.'),acc:'<a class="btn" href="#propiedad/retirada">Volver a ofrecer</a>',lado:pub('Retirada')+hist([['Retirada',LU,HOY,'El propietario desistió de vender.'],APR])})+extra};
const borrador=(extra='',abierto)=>{usar(0);return det({chip:BOR,acc:desp([['Editar','Cambiar los datos del borrador','propiedad/borrador'],['Revisar','Ver qué falta, dar el permiso y enviar','propiedad/borrador'],'-',['Descartar','Para siempre. Nunca se publicó','visibilidad/descartar','peligro']],abierto),cuerpo:datos('Pendiente','Pendiente'),lado:pub('Todavía no')})+extra};

const P={
 disponible:()=>disponible('',true),
 oculta:()=>oculta('',true),
 'recien-ocultada':()=>oculta(toast('Ocultada')),
 mostrada:()=>{usar(0);return det({chip:OK,acc:desp([EDITAR,'-',OCULTAR,PROTEGER,RETIRAR]),lado:pub('Se ve')+hist([['Mostrada de nuevo',LU,'30/12/2026 09:00','El propietario retomó la venta.'],...H_OC])})+toast('Se ve de nuevo')},
 protegida:()=>{usar(0);return det({chip:OC,arriba:aviso('La ubicación está protegida','No se ve en el sitio. Para volver a mostrarla: editala, poné una ubicación aproximada, aprobala y después elegí «Mostrar de nuevo».'),acc:desp([['Editar','Poner una ubicación aproximada','propiedad/protegida'],'-',['Mostrar de nuevo','Falta aprobar otra ubicación',''],RETIRAR]),lado:pub('No se ve','Protegida')+hist(H_PR)})},
 lista:()=>{usar(0);return det({chip:OC,arriba:aviso('Ya la podés mostrar','Se aprobó con una ubicación aproximada. Sigue oculta y protegida hasta que la muestres.',true),acc:desp([MOSTRAR,EDITAR,'-',PROTEGER,RETIRAR]),lado:pub('No se ve')+hist([['Aprobada',LU,'30/12/2026 09:40'],...H_PR])})},
 vencida:()=>{usar(0);return det({chip:st('off','No se ve'),arriba:aviso('Venció el permiso de la ubicación exacta','No se ve en el sitio ni se puede preparar una respuesta. Editala con una ubicación aproximada, aprobala y mostrala.'),acc:desp([['Editar','Poner una ubicación aproximada','propiedad/vencida'],'-',OCULTAR,PROTEGER,RETIRAR]),lado:pub('No se ve','Exacta, permiso vencido')+hist([APR])})},
 'reservada-oculta':()=>{usar(0);return det({chip:RES,arriba:aviso('También está oculta','No se ve en el sitio. La reserva sigue y no la vuelve a mostrar.'),acc:desp([MOSTRAR,['Registrar la venta','Termina la reserva y cierra la propiedad','propiedad/reservada-oculta'],['Liberar la reserva','La propiedad sigue oculta','propiedad/reservada-oculta','peligro'],'-',PROTEGER,SIN_RETIRAR],true),lado:`<div class="box"><h2>Reserva</h2>${kv([['Reservó',MA],['Desde','28/12/2026 11:40']])}</div>`+pub('No se ve')})},
 vendida:()=>{usar(0);return det({chip:VEN,acc:desp([['Volver a ofrecer','Crea un borrador con otra referencia','propiedad/vendida'],'-',['Ocultar','El enlace deja de decir que se vendió','visibilidad/ocultar-vendida'],RETIRAR],true),lado:`<div class="box"><h2>Venta</h2>${kv([['Fecha','29/12/2026'],['Registró',LU]])}</div>`+pub('Dice «Vendida»')})},
 retirada:()=>retirada(),
 'recien-retirada':()=>retirada(toast('Retirada')),
 borrador:()=>borrador('',true),
 descartada:()=>{usar(0);return det({chip:RET,arriba:aviso('Se descartó','Nunca se publicó. La referencia LA-014 no se puede volver a usar.'),cuerpo:datos('Pendiente','Pendiente'),lado:pub('Retirada')+hist([['Retirada',LU,HOY,'Se cargó dos veces.']])})+toast('Borrador descartado')},
 'vendedor-oculta':()=>{usar(1);return det({chip:OC,arriba:aviso('No la ofrezcas: está oculta','No se ve en el sitio. Solo el encargado puede volver a mostrarla.'),acc:'<a class="btn" href="#propiedad/vendedor-oculta">Editar</a>',lado:pub('No se ve')+hist(H_OC)})},
 'vendida-oculta':()=>{usar(0);return det({chip:VEN,arriba:aviso('También está oculta','El enlace no abre. Como ya se vendió, no se puede volver a mostrar.'),acc:desp([['Volver a ofrecer','Crea un borrador con otra referencia','propiedad/vendida-oculta'],'-',RETIRAR],true),lado:`<div class="box"><h2>Venta</h2>${kv([['Fecha','29/12/2026'],['Registró',LU]])}</div>`+pub('No se ve')})},
 'vendedor-vencida':()=>{usar(1);return det({chip:st('off','No se ve'),arriba:aviso('No la ofrezcas: no se ve en el sitio','Venció el permiso de la ubicación exacta. Avisale al encargado.'),acc:'<a class="btn" href="#propiedad/vendedor-vencida">Editar</a>',lado:pub('No se ve','Exacta, permiso vencido')+hist([APR])})},
 'sin-comprobar':()=>{usar(0);return det({chip:OK,arriba:aviso('No pudimos comprobar si se ve en el sitio','Antes de ofrecerla, probá de nuevo en unos minutos.'),acc:desp([EDITAR,'-',OCULTAR,PROTEGER,RETIRAR]),lado:pub('Sin comprobar','Exacta')+hist([APR])})},
 'vendedor-retirada':()=>{usar(1);return det({chip:RET,arriba:aviso('No la ofrezcas: está retirada','No vuelve al sitio.'),lado:pub('Retirada')+hist([['Retirada',LU,HOY,'El propietario desistió de vender.'],APR])})},
};
const MT={titulo:'Mostrar Campo La Aurora',texto:'Vuelve a verse en el sitio con los mismos datos y el mismo enlace. Las respuestas preparadas antes no se recuperan.',volver:'propiedad/oculta',boton:'Mostrar',ir:'propiedad/mostrada'};
const confirma=t=>`<label class="confirma"><input type="checkbox" checked><span>${t}</span></label>`;
const V={
 ocultar:()=>disponible(hoja({titulo:'Ocultar Campo La Aurora',texto:'El enlace deja de abrir apenas confirmes. La podés volver a mostrar cuando quieras.',cuerpo:motivo('El propietario pidió pausar la venta.')+COPIADO,volver:'propiedad/disponible',boton:'Ocultar',ir:'propiedad/recien-ocultada'})),
 'ocultar-vendida':()=>P.vendida()+hoja({titulo:'Ocultar Campo La Aurora',texto:'El enlace deja de abrir. Como ya se vendió, después no se puede volver a mostrar.',cuerpo:motivo('El comprador pidió que no figure.'),volver:'propiedad/vendida',boton:'Ocultar',ir:'propiedad/vendida-oculta'}),
 proteger:()=>disponible(hoja({titulo:'Proteger la ubicación',texto:'Usalo si la ubicación publicada muestra más de lo que el propietario acepta.',cuerpo:'<ul class="lista-v"><li>El enlace deja de abrir apenas confirmes.</li><li>No se puede volver a mostrar hasta aprobar una versión con ubicación aproximada.</li></ul>'+motivo('El propietario pidió que no se vea la tranquera.')+COPIADO,volver:'propiedad/disponible',boton:'Proteger',ir:'propiedad/protegida',mal:true})),
 mostrar:()=>oculta(hoja({...MT,cuerpo:motivo('El propietario retomó la venta.')})),
 'mostrar-falta':()=>oculta(hoja({...MT,cuerpo:motivo('El propietario retomó la venta.')+error('<b>No se puede mostrar todavía.</b> Falta el permiso del propietario para publicar. Editala, cargalo y volvé a aprobarla. Sigue oculta.'),apagado:true})),
 'mostrar-caido':()=>oculta(hoja({...MT,cuerpo:motivo('El propietario retomó la venta.')+error('<b>No pudimos comprobar los datos.</b> Sigue oculta. Probá de nuevo en unos minutos.'),boton:'Probar de nuevo'})),
 retirar:()=>disponible(hoja({titulo:'Retirar Campo La Aurora',texto:'El enlace pasa a decir que ya no está publicada. No se puede deshacer.',cuerpo:motivo('El propietario desistió de vender.')+confirma('Entiendo que no la voy a poder volver a mostrar.')+nota('Si solo querés pausarla, usá «Ocultar».'),volver:'propiedad/disponible',boton:'Retirar',ir:'propiedad/recien-retirada',mal:true})),
 descartar:()=>borrador(hoja({titulo:'Descartar el borrador',texto:'Nunca se publicó. No se puede deshacer y la referencia LA-014 no se puede volver a usar.',cuerpo:motivo('Se cargó dos veces.'),volver:'propiedad/borrador',boton:'Descartar',ir:'propiedad/descartada',mal:true})),
 conflicto:()=>{usar(0);return det({chip:RES,arriba:aviso('La propiedad cambió mientras la mirabas','No se retiró. Martín Ojeda la reservó recién: para retirarla, primero liberá la reserva.'),acc:desp([['Liberar la reserva','Vuelve a estar disponible','visibilidad/conflicto','peligro'],'-',OCULTAR,PROTEGER,SIN_RETIRAR]),lado:`<div class="box"><h2>Reserva</h2>${kv([['Reservó',MA],['Desde',HOY]])}</div>`+pub('Dice «Reservada»')})},
};
const de=(m,base)=>r=>(m[r]||m[base])();
S.propiedad=de(P,'disponible');S.visibilidad=de(V,'ocultar');
Object.keys(GRUPOS).forEach(k=>delete GRUPOS[k]);
GRUPOS['Encargado · Ocultar y mostrar']={'propiedad/disponible':'Acciones de una publicada','visibilidad/ocultar':'Ocultar','propiedad/oculta':'Oculta','visibilidad/mostrar':'Mostrar de nuevo','visibilidad/mostrar-falta':'Mostrar, falta un permiso','visibilidad/mostrar-caido':'Mostrar, sin servicio','propiedad/mostrada':'Recién mostrada'};
GRUPOS['Encargado · Ubicación']={'visibilidad/proteger':'Proteger','propiedad/protegida':'Protegida','propiedad/lista':'Lista para mostrar','propiedad/vencida':'Permiso vencido','propiedad/sin-comprobar':'Exacta, sin servicio'};
GRUPOS['Encargado · Retirar']={'visibilidad/retirar':'Retirar','propiedad/retirada':'Retirada','visibilidad/conflicto':'La reservaron antes','propiedad/borrador':'Acciones de un borrador','visibilidad/descartar':'Descartar','propiedad/descartada':'Descartada'};
GRUPOS['Encargado · Reservada o vendida']={'propiedad/reservada-oculta':'Reservada y oculta','propiedad/vendida':'Acciones de una vendida','visibilidad/ocultar-vendida':'Ocultar una vendida','propiedad/vendida-oculta':'Vendida y oculta'};
GRUPOS['Vendedor']={'propiedad/vendedor-oculta':'Oculta','propiedad/vendedor-vencida':'Permiso vencido','propiedad/vendedor-retirada':'Retirada'};
const todas=Object.values(GRUPOS).flatMap(Object.keys),pedida=window.PEDIDA;
const ir=todas.includes(pedida)?pedida:'propiedad/disponible';
if(location.hash.slice(1)===ir)pintar();else location.hash=ir;
})();
