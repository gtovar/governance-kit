const state = { token: '', projects: [], portfolio: [], project: null, areas: [], systemModel: null, view: 'conversation', proposalTourStep: 0, busy: false, mode: 'discuss', research: false, contextProjectIds: [], error: '', searchQuery: '', searchResults: null };
const $ = selector => document.querySelector(selector);
const escapeHtml = value => String(value ?? '').replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
const labels = { idea: 'Contexto', evidence: 'Evidencia', decision: 'Decisión', task: 'Trabajo' };
const statusLabels = { open: 'Pendiente', in_progress: 'En curso', done: 'Terminado' };
const relationLabels = { related: 'se relaciona con', supported_by: 'se fundamenta en', implements: 'implementa', verifies: 'verifica' };
const MAX_BACKUP_BYTES = 5_000_000;
const MAX_BACKUP_RECORDS = 1_000;
const MAX_BACKUP_MESSAGES = 2_000;
const MAX_BACKUP_LINKS = 4_000;
function modeNotice() {
  const access = state.mode==='work' ? 'Codex podrá modificar archivos en la carpeta configurada. Al enviar autorizas el trabajo solicitado.' : 'Codex puede consultar archivos accesibles a tu cuenta; no modifica archivos.';
  const shared = state.contextProjectIds.length ? ` También compartirás resúmenes de ${state.contextProjectIds.length} proyecto(s) seleccionado(s), sin sus conversaciones. Si activas la web, el contexto puede influir en las consultas de búsqueda.` : '';
  return access + ' Se envían hasta 80 registros y 30 mensajes recientes; también pueden incluirse hasta 6 mensajes anteriores relacionados por palabras.' + shared + ' Si habilitas la web, Codex puede buscar información relacionada con tu consulta.';
}

async function api(path, options = {}) {
  const response = await fetch(path, { ...options, headers: { 'Content-Type': 'application/json', 'X-Studio-Token': state.token, ...(options.headers || {}) } });
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || 'No se pudo completar la acción.');
  return data;
}
function notify(message) {
  const node = $('#toast'); node.textContent = message; node.className = 'toast';
  clearTimeout(notify.timer); notify.timer = setTimeout(() => { node.className = ''; node.textContent = ''; }, 4500);
}
function download(name, content, type) {
  const url=URL.createObjectURL(new Blob([content], {type}));
  const link=document.createElement('a');link.href=url;link.download=name;link.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
}
function handoffMarkdown(project) {
  const quote = value => String(value || '').split('\n').map(line => `> ${line}`).join('\n');
  const lines = ['# Contexto exportado de Umbral', '',
    'Este documento reúne información aportada por personas o IA. Las respuestas de IA y las evidencias registradas no se consideran verificadas automáticamente.', '',
    '## Proyecto', '', quote(project.name), '', quote(project.description || 'Sin descripción.'), '',
    '## Objetivo de producto', '', quote(project.product_goal || 'Aún no registrado.'), ''];
  lines.push('## Punto de continuidad', '', quote(project.checkpoint || 'Aún no registrado. Confirma el estado y una sola acción siguiente antes de continuar.'), '');
  if(project.checkpoint_updated_at) lines.push(`Última actualización registrada: ${new Date(project.checkpoint_updated_at*1000).toISOString()}.`, '');
  for (const [kind, heading] of [['idea','Contexto'],['decision','Decisiones'],['evidence','Evidencia'],['task','Trabajo']]) {
    lines.push(`## ${heading}`, '');
    const records=project.records.filter(record=>record.kind===kind);
    if(kind==='task') records.sort((a,b)=>(a.position || Number.MAX_SAFE_INTEGER)-(b.position || Number.MAX_SAFE_INTEGER));
    if (!records.length) lines.push('Sin registros.', '');
    for (const record of records) {
      lines.push(`### ${record.title.replace(/[\r\n]/g, ' ')}`, '', quote(record.body || 'Sin detalles.'), '');
      if(record.updated_at) lines.push(`Última actualización registrada: ${new Date(record.updated_at*1000).toISOString()}.`, '');
      if(kind==='task') lines.push(`Estado registrado: ${statusLabels[record.status]}.`, '');
    }
  }
  lines.push('## Vínculos registrados', '');
  if(!project.links.length) lines.push('Sin vínculos.', '');
  for(const link of project.links){
    const source=project.records.find(record=>record.id===link.source_id);
    const target=project.records.find(record=>record.id===link.target_id);
    if(source&&target) lines.push(quote(`${source.title} ${relationLabels[link.relation]} ${target.title}`),
      ...(link.rationale?[quote(`Razón registrada: ${link.rationale}`)]:[]), '');
  }
  const recent=project.messages.slice(-12);
  lines.push('## Conversación reciente', '', 'Se incluyen hasta 12 mensajes recientes; no es el historial completo.', '');
  if(!recent.length) lines.push('Sin mensajes.', '');
  for(const message of recent) lines.push(`### ${message.role==='user'?'Persona':'IA'} · ${new Date(message.created_at*1000).toISOString()}`, '', quote(message.body), '');
  return lines.join('\n');
}
function serializeBackup(project) {
  const records = project.records || [];
  const messages = project.messages || [];
  const links = project.links || [];
  if (records.length > MAX_BACKUP_RECORDS || messages.length > MAX_BACKUP_MESSAGES || links.length > MAX_BACKUP_LINKS) {
    throw new Error('Este proyecto supera los límites del respaldo completo (1,000 registros, 2,000 mensajes o 4,000 vínculos). No se descargó un archivo parcial.');
  }
  const portableProject = {...project, workspace:'', governance:0};
  const output = JSON.stringify({format:'umbral-project',version:1,project:portableProject},null,2);
  if (new TextEncoder().encode(output).byteLength > MAX_BACKUP_BYTES) {
    throw new Error('El respaldo supera el límite de 5 MB. No se descargó un archivo parcial.');
  }
  return output;
}
function portabilityDialog() {
  if(!state.project)return;
  showDialog({title:'Compartir o respaldar',overline:'CONTINUIDAD DEL PROYECTO',submit:'Cerrar',fields:`
    <p class="field-hint">Elige qué necesitas hacer. Los archivos se crean o se leen en tu dispositivo.</p>
    <div class="portable-actions"><button type="button" class="button subtle" id="handoffDownload">Descargar contexto para otro agente</button><small>Markdown con registros, vínculos y hasta 12 mensajes recientes. Revísalo antes de compartirlo.</small>
    <button type="button" class="button subtle" id="backupDownload">Descargar respaldo completo</button><small>JSON con todo el contenido guardado: hasta 5 MB, 1,000 registros, 2,000 mensajes y 4,000 vínculos. Si supera un límite, no se descarga un archivo parcial. La carpeta local y la configuración del kit no se incluyen.</small>
    <button type="button" class="button subtle" id="backupImport">Importar respaldo</button><small>Crea un proyecto separado; no sobrescribe los existentes. Acepta respaldos completos de hasta 5 MB con los mismos límites.</small></div>`,
    action:async()=>{}});
  $('#handoffDownload').onclick=()=>download('umbral-contexto.md',handoffMarkdown(state.project),'text/markdown;charset=utf-8');
  $('#backupDownload').onclick=()=>{try{download('umbral-respaldo.json',serializeBackup(state.project),'application/json');}catch(error){notify(error.message);}};
  $('#backupImport').onclick=()=>{$('#modal').close();$('#importFile').click();};
}
function showDialog({title, overline, fields, submit, action}) {
  $('#modalTitle').textContent = title; $('#modalOverline').textContent = overline || '';
  $('#modalFields').innerHTML = fields; $('#saveModal').textContent = submit || 'Guardar'; $('#formError').textContent = '';
  $('#modalForm').onsubmit = async event => {
    event.preventDefault(); $('#saveModal').disabled = true; $('#formError').textContent = '';
    try { await action(new FormData(event.currentTarget)); $('#modal').close(); }
    catch (error) { $('#formError').textContent = error.message; }
    finally { $('#saveModal').disabled = false; }
  };
  $('#modal').showModal();
}
function projectDialog(edit = false) {
  const project = edit ? state.project : null;
  showDialog({title:edit?'Configurar proyecto':'Nuevo proyecto', overline:'UN ESPACIO PARA TU IDEA', submit:edit?'Guardar cambios':'Crear proyecto', fields:`
    <label class="field">Nombre del proyecto<input name="name" required maxlength="100" value="${escapeHtml(project?.name || '')}" placeholder="Por ejemplo, Cotizaciones"></label>
    <label class="field">¿Qué quieres explorar o construir?<textarea name="description" maxlength="3000" placeholder="Cuéntalo como lo piensas. Puedes cambiarlo después.">${escapeHtml(project?.description || '')}</textarea></label>
    <label class="field">Objetivo de producto <span class="optional">opcional</span><textarea name="product_goal" maxlength="3000" placeholder="¿Qué cambio buscas para las personas que usarán el producto?">${escapeHtml(project?.product_goal || '')}</textarea></label>
    <label class="field">Punto de continuidad <span class="optional">editable · se comparte con la IA y en el traspaso</span><textarea name="checkpoint" maxlength="3000" placeholder="Qué está en curso, qué quedó claro y una sola acción siguiente.">${escapeHtml(project?.checkpoint || '')}</textarea></label>
    <label class="field">Carpeta del proyecto <span class="optional">opcional · lectura por la IA</span><input name="workspace" maxlength="2000" value="${escapeHtml(project?.workspace || '')}" placeholder="/ruta/absoluta/a/tu/proyecto"></label>
    <p class="field-hint">Codex usará esta carpeta como punto de trabajo. Sus permisos de lectura pueden alcanzar otros archivos accesibles a tu cuenta; el contenido consultado puede enviarse al proveedor de IA.</p>
    <label class="governance-choice"><input type="checkbox" name="governance" ${project?.governance?'checked':''}> <span><strong>Usar governance-kit como referencia</strong><small>Incluye la constitución actual del kit en las solicitudes. No instala archivos ni garantiza que sus controles se ejecuten.</small></span></label>`,
    action: async form => { const path=edit?`/api/projects/${project.id}`:'/api/projects'; const data=Object.fromEntries(form);data.governance=form.has('governance');state.project = await api(path, {method:edit?'PATCH':'POST', body:JSON.stringify(data)}); if(!edit)state.contextProjectIds=[]; await refreshProjects(); state.view='conversation'; render(); }
  });
}
function recordDialog(kind, record = null) {
  const isTask = kind === 'task';
  const options = Object.entries(statusLabels).map(([value, label]) => `<option value="${value}" ${record?.status===value?'selected':''}>${label}</option>`).join('');
  showDialog({ title: record ? `Editar ${labels[kind].toLowerCase()}` : `Agregar ${labels[kind].toLowerCase()}`,
    overline: 'INFORMACIÓN DEL PROYECTO', fields: `
      <label class="field">${isTask?'¿Qué hay que hacer?':'Título'}<input name="title" required maxlength="160" value="${escapeHtml(record?.title || '')}"></label>
      <label class="field">Detalles<textarea name="body" maxlength="8000">${escapeHtml(record?.body || '')}</textarea></label>
      ${isTask ? `<label class="field">Estado<select name="status">${options}</select></label>` : ''}`,
    action: async form => {
      const data = Object.fromEntries(form); data.kind = kind;
      if (record) state.project = await api(`/api/records/${record.id}`, {method:'PATCH',body:JSON.stringify(data)});
      else {
        state.project = await api(`/api/projects/${state.project.id}/records`, {method:'POST',body:JSON.stringify(data)});
      }
      await refreshProjects(); render(); notify('Guardado en este proyecto.');
    }
  });
}
function linkDialog(record) {
  const candidates = state.project.records.filter(item => item.id !== record.id);
  if (!candidates.length) { notify('Agrega otro registro antes de crear un vínculo.'); return; }
  const projectId = state.project.id;
  const relations = Object.entries(relationLabels).map(([value, label]) => `<option value="${value}">${label}</option>`).join('');
  const options = candidates.map(item => `<option value="${escapeHtml(item.id)}">${escapeHtml(labels[item.kind])} · ${escapeHtml(item.title)}</option>`).join('');
  showDialog({title:'Relacionar información',overline:record.title,submit:'Guardar vínculo',fields:`
    <p class="field-hint">Establece cómo se conecta este registro con otra información del mismo proyecto.</p>
    <label class="field">“${escapeHtml(record.title)}”…<select name="relation">${relations}</select></label>
    <label class="field">Con<select name="target_id">${options}</select></label>
    <label class="field">¿Por qué se relacionan? <span class="optional">opcional</span><textarea name="rationale" maxlength="1000" placeholder="Agrega el contexto que ayuda a entender este vínculo."></textarea></label>`,
    action: async form => {
      const data=Object.fromEntries(form);data.source_id=record.id;
      const project=await api(`/api/projects/${projectId}/links`,{method:'POST',body:JSON.stringify(data)});
      if(state.project.id===projectId){state.project=project;render();}
      notify('Vínculo guardado.');
    }
  });
}
function recordLinks(record) {
  const links=state.project.links.filter(link=>link.source_id===record.id||link.target_id===record.id);
  if(!links.length)return '';
  return `<div class="record-links">${links.map(link=>{
    const outgoing=link.source_id===record.id;
    const other=state.project.records.find(item=>item.id===(outgoing?link.target_id:link.source_id));
    if(!other)return '';
    const text=outgoing?`${relationLabels[link.relation]} ${other.title}`:`${other.title} ${relationLabels[link.relation]} este registro`;
    return `<div class="record-link"><span>${escapeHtml(text)}${link.rationale?`<small>Razón registrada: ${escapeHtml(link.rationale)}</small>`:''}</span><button type="button" data-unlink="${escapeHtml(link.id)}" aria-label="Quitar vínculo: ${escapeHtml(text)}">Quitar</button></div>`;
  }).join('')}</div>`;
}
async function refreshProjects() {
  const data = await api('/api/bootstrap'); state.token=data.token; state.projects=data.projects; state.portfolio=data.portfolio || []; state.areas=data.areas;
  state.systemModel=data.system_model;
  $('#projectSelect').innerHTML = state.projects.map(p => `<option value="${p.id}" ${state.project?.id===p.id?'selected':''}>${escapeHtml(p.name)}</option>`).join('');
}
function count(kind) { return state.project.records.filter(r => kind.includes(r.kind)).length; }
function renderSide() {
  const records = state.project.records;
  const section = (title, kinds, empty, target) => {
    const selected = records.filter(r => kinds.includes(r.kind));
    if(target==='work') selected.sort((a,b)=>(a.position || Number.MAX_SAFE_INTEGER)-(b.position || Number.MAX_SAFE_INTEGER));
    const items = selected.slice(0,3);
    return `<section class="context-section"><h3>${title}</h3>${items.length ? items.map(r => `<p class="context-entry">${escapeHtml(r.title)}<small>${escapeHtml(labels[r.kind])}${r.kind==='task'?' · '+statusLabels[r.status]:''}</small></p>`).join('') : `<p class="empty-side">${empty}</p>`}<button class="context-action" data-go="${target}">Ver ${target==='work'?'trabajo':target==='decisions'?'decisiones':'contexto'} →</button></section>`;
  };
  const checkpointDate=state.project.checkpoint_updated_at?new Date(state.project.checkpoint_updated_at*1000).toLocaleString('es-MX',{dateStyle:'medium',timeStyle:'short'}):'Fecha de actualización no disponible';
  $('#contextPanel').innerHTML = `<div class="context-head"><h2>El contexto a mano</h2><span>PROYECTO</span></div><p class="context-intro">${escapeHtml(state.project.description || 'Lo que guardes aquí acompaña la conversación y ayuda a recuperar el hilo.')}</p>${state.project.product_goal?`<section class="context-section"><h3>OBJETIVO DE PRODUCTO</h3><p class="context-entry">${escapeHtml(state.project.product_goal)}</p></section>`:''}<section class="context-section"><h3>PUNTO DE CONTINUIDAD</h3><p class="context-entry">${escapeHtml(state.project.checkpoint || 'Aún no definido. Puedes registrar dónde quedó el trabajo y una acción siguiente desde la configuración del proyecto.')}</p><small>${escapeHtml(state.project.checkpoint?checkpointDate:'Sin punto guardado')}</small><button class="context-action" id="editCheckpoint">Actualizar en configuración →</button></section>${section('LO QUE SABEMOS',['idea','evidence'],'Aún no hay contexto guardado.','knowledge')}${section('DECISIONES',['decision'],'Las decisiones que registres aparecerán aquí.','decisions')}${section('EN MOVIMIENTO',['task'],'Todavía no hay trabajo registrado.','work')}<section class="context-section"><h3>UN MISMO HILO</h3><p class="empty-side">La IA puede proponer; tú decides qué información conservar.</p></section>`;
  $('#editCheckpoint').onclick=()=>projectDialog(true);
  document.querySelectorAll('[data-go]').forEach(el => el.onclick = () => { state.view=el.dataset.go; render(); });
}
function renderMarkdown(text) {
  return escapeHtml(text)
    .replace(/\[([^\]\n]+)\]\((https?:\/\/[^\s)]+)\)/g, '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>')
    .replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>');
}
function conversation() {
  const p = state.project;
  const entries = p.messages.map(m => `<div class="message ${m.role==='user'?'user':''}"><div class="assistant-avatar">${m.role==='user'?'T':'✳'}</div><div class="bubble"><div class="message-label">${m.role==='user'?'TÚ':'UMBRAL'}</div>${renderMarkdown(m.body)}</div></div>`).join('');
  const otherProjects = state.projects.filter(project => project.id !== p.id);
  const projectChoices = otherProjects.length ? otherProjects.map(project => {
    const summary = state.portfolio.find(item => item.id === project.id) || {};
    const checkpointDate = summary.checkpoint_updated_at ? new Date(summary.checkpoint_updated_at * 1000).toLocaleString('es-MX',{dateStyle:'medium',timeStyle:'short'}) : 'Sin fecha registrada';
    const ideas = (summary.ideas || []).slice(0,3);
    const work = (summary.open_work || []).slice(0,3);
    const ideaList = ideas.length ? `<ul>${ideas.map(title=>`<li>${escapeHtml(title)}</li>`).join('')}</ul>` : '<p>Sin ideas registradas</p>';
    const workList = work.length ? `<ul>${work.map(item=>`<li>${escapeHtml(item.title)} <small>· ${escapeHtml(statusLabels[item.status] || item.status)}</small></li>`).join('')}</ul>` : '<p>Sin trabajo abierto registrado</p>';
    return `<div class="context-project-choice"><label><input type="checkbox" data-context-project="${escapeHtml(project.id)}" ${state.contextProjectIds.includes(project.id)?'checked':''} ${state.mode==='work'||state.busy?'disabled':''}><span><strong>${escapeHtml(project.name)}</strong><small>${escapeHtml(project.product_goal || 'Sin objetivo registrado')}</small></span></label><details><summary>Ver datos incluidos</summary><dl><dt>Objetivo</dt><dd>${escapeHtml(project.product_goal || 'Sin objetivo registrado')}</dd><dt>Punto de continuidad</dt><dd>${escapeHtml(summary.checkpoint || 'Sin punto guardado')}</dd><dt>Fecha del punto</dt><dd>${escapeHtml(checkpointDate)}</dd><dt>Hasta 3 ideas</dt><dd>${ideaList}</dd><dt>Hasta 3 trabajos abiertos</dt><dd>${workList}</dd></dl></details></div>`;
  }).join('') : '<p class="field-hint">No hay otros proyectos para compartir.</p>';
  return `<div class="main-content"><div class="welcome"><div><div class="eyebrow">TU PROYECTO, EN MOVIMIENTO</div><h1 class="headline">Las buenas ideas<br>necesitan un lugar.</h1><p class="subtitle">Piensa, decide y construye con una IA que trabaja con el contexto de tu proyecto.</p></div><div class="date">UN ESPACIO PARA CREAR</div></div>
    <div class="hero-note"><div class="spark">✳</div><div><strong>Todo empieza con una conversación</strong><p>Trae una idea, una duda o algo que ya estás construyendo.</p></div><button class="button subtle" id="addContext">+ Agregar contexto</button></div>
    ${p.workspace?`<p><a href="/api/projects/${encodeURIComponent(p.id)}/screen-trace" target="_blank" rel="noopener">Ver recorridos de pantallas</a> · En modo trabajo, empieza el mensaje con <code>screen-trace </code> para registrar una petición.</p>`:''}<div class="section-top"><h2>Conversación</h2><button class="button link" id="suggestRecords" ${state.busy||!p.messages.length?'disabled':''}>Encontrar lo importante</button></div><section class="conversation"><div class="conversation-head"><div class="assistant-avatar">✳</div><div><strong>Tu colaborador</strong><small>Producto, diseño, desarrollo y más</small></div><span class="status">${state.busy?'Pensando…':'Listo para conversar'}</span></div><div class="messages" id="messages"><div class="message"><div class="assistant-avatar">✳</div><div class="bubble"><div class="message-label">UMBRAL</div>Hola. Este espacio es para darle forma a <strong>${escapeHtml(p.name)}</strong>. Podemos comenzar por una idea, recuperar una decisión o continuar con algo que ya estás haciendo. ¿Qué tienes en mente?</div></div>${entries}${state.busy?'<div class="message"><div class="assistant-avatar">✳</div><div class="bubble thinking">Estoy considerando tu mensaje y el contexto disponible…</div></div>':''}</div>
    <form class="composer" id="chatForm">${state.error?`<p class="form-error" role="alert">${escapeHtml(state.error)}</p>`:''}<div class="compose-box"><textarea name="message" id="messageInput" placeholder="Comparte una idea o cuéntame en qué estás trabajando…" aria-label="Tu mensaje" required maxlength="12000" ${state.busy?'disabled':''}></textarea><button class="send" aria-label="Enviar mensaje" ${state.busy?'disabled':''}>↑</button></div><div class="composer-note"><label>Modo <select id="chatMode" aria-label="Modo de trabajo"><option value="discuss" ${state.mode==='discuss'?'selected':''}>Conversar · solo lectura</option><option value="work" ${state.mode==='work'?'selected':''}>Trabajar en los archivos</option></select></label><label class="research-toggle"><input id="research" type="checkbox" ${state.research?'checked':''} ${state.mode==='work'?'disabled':''}> Consultar la web</label></div><details class="context-sharing"><summary>Incluir contexto de otros proyectos <span>(opcional · hasta 12)</span></summary><p>Solo se enviarán el nombre, objetivo, checkpoint y su fecha, hasta 3 ideas y hasta 3 trabajos abiertos de cada proyecto elegido. No se comparten sus conversaciones, decisiones, evidencias ni carpetas. Si activas la búsqueda web, ese contexto puede influir en las consultas. Disponible solo al conversar.</p><div class="context-project-list">${projectChoices}</div></details><p class="mode-note" id="modeNote">${escapeHtml(modeNotice())}</p></form></section>
    <div class="quick-start"><button class="chip" data-prompt="Ayúdame a entender el problema que quiero resolver y lo que aún no sabemos.">Explorar una idea</button><button class="chip" data-prompt="Ayúdame a organizar lo que ya sabemos y las decisiones pendientes.">Ordenar lo que sabemos</button><button class="chip" data-prompt="¿Qué podríamos hacer a continuación y qué alternativas tenemos?">Encontrar el siguiente paso</button></div><div class="bottom-note">TU PROYECTO · TU CONTEXTO · TUS DECISIONES</div></div>`;
}
function recordPage(view) {
  const config = { knowledge:{title:'El contexto del proyecto',desc:'Ideas, información y evidencia que ayudan a entender el trabajo.', kinds:['idea','evidence'], button:'Agregar contexto', kind:'idea'}, decisions:{title:'Decisiones',desc:'Conserva lo que se decidió y por qué, para poder retomarlo o cambiarlo.',kinds:['decision'],button:'Agregar decisión',kind:'decision'}, work:{title:'Trabajo en movimiento',desc:'Registra el trabajo, cambia su estado y ordena qué quieres atender primero.',kinds:['task'],button:'Agregar trabajo',kind:'task'} }[view];
  const records = state.project.records.filter(r => config.kinds.includes(r.kind));
  if(view==='work') records.sort((a,b)=>(a.position || Number.MAX_SAFE_INTEGER)-(b.position || Number.MAX_SAFE_INTEGER));
  let body = records.length ? `<div class="record-list">${records.map((r,index) => `<article class="record"><span class="record-kind">${labels[r.kind]}${r.kind==='task'?` · ${index+1}`:''}</span><div><h3>${escapeHtml(r.title)}</h3>${r.body?`<p>${escapeHtml(r.body)}</p>`:''}<div class="record-meta">${r.kind==='task'?statusLabels[r.status]+' · ':''}${new Date(r.updated_at*1000).toLocaleDateString('es-MX',{day:'numeric',month:'short',year:'numeric'})}</div>${recordLinks(r)}</div><div class="record-actions"><button class="button link" data-edit="${r.id}">Editar</button><button class="button link" data-link="${r.id}">Vincular</button>${r.kind==='task'?`<div class="move-actions"><button class="button link" data-move="${r.id}" data-direction="up" aria-label="Subir ${escapeHtml(r.title)}" ${index===0?'disabled':''}>Subir</button><button class="button link" data-move="${r.id}" data-direction="down" aria-label="Bajar ${escapeHtml(r.title)}" ${index===records.length-1?'disabled':''}>Bajar</button></div>`:''}</div></article>`).join('')}</div>` : `<div class="empty-state"><strong>Todavía no hay ${view==='work'?'trabajo registrado':view==='decisions'?'decisiones registradas':'contexto guardado'}.</strong><p>Agrega algo cuando quieras conservarlo junto a la conversación.</p><button class="button subtle" id="emptyAdd">${config.button}</button></div>`;
  return `<div class="main-content"><div class="workspace-head"><div><div class="eyebrow">${escapeHtml(state.project.name)}</div><h1 class="headline">${config.title}</h1><p class="subtitle">${config.desc}</p></div><button class="button primary" id="recordAdd">+ ${config.button}</button></div>${view==='knowledge'?'<div class="quick-start"><button class="chip" id="addEvidence">+ Agregar evidencia</button></div><br>':''}${body}</div>`;
}
function tracePage() {
  const records = state.project.records;
  const links = state.project.links;
  const linkedIds = new Set(links.flatMap(link => [link.source_id, link.target_id]));
  const isolated = records.filter(record => !linkedIds.has(record.id));
  const connected = records.filter(record => linkedIds.has(record.id));
  const linkDescription = link => {
    const source = records.find(record => record.id === link.source_id);
    const target = records.find(record => record.id === link.target_id);
    if (!source || !target) return '';
    return `<article class="trace-link"><div><strong>${escapeHtml(source.title)}</strong><span>${escapeHtml(relationLabels[link.relation] || link.relation)}</span><strong>${escapeHtml(target.title)}</strong></div>${link.rationale ? `<p>Razón registrada: ${escapeHtml(link.rationale)}</p>` : ''}</article>`;
  };
  const recordCard = record => {
    const related = links.filter(link => link.source_id === record.id || link.target_id === record.id);
    return `<article class="trace-record"><div><span class="record-kind">${escapeHtml(labels[record.kind] || record.kind)}</span><h3>${escapeHtml(record.title)}</h3>${record.body ? `<p>${escapeHtml(record.body)}</p>` : ''}</div><div class="trace-record-links">${related.map(link => {
      const outgoing = link.source_id === record.id;
      const other = records.find(item => item.id === (outgoing ? link.target_id : link.source_id));
      if (!other) return '';
      const relation = outgoing ? `${relationLabels[link.relation]} ${other.title}` : `${other.title} ${relationLabels[link.relation]} este registro`;
      return `<p><span>${escapeHtml(relation)}</span>${link.rationale ? `<small>Razón registrada: ${escapeHtml(link.rationale)}</small>` : ''}</p>`;
    }).join('') || '<p class="trace-isolated">Sin vínculos registrados</p>'}</div><button class="button link" data-link="${escapeHtml(record.id)}">Vincular</button></article>`;
  };
  const coverage = records.length ? Math.round(connected.length / records.length * 100) : 0;
  return `<div class="main-content"><div class="workspace-head"><div><div class="eyebrow">${escapeHtml(state.project.name)}</div><h1 class="headline">Trazabilidad del proyecto</h1><p class="subtitle">Recorre cómo se relacionan las ideas, decisiones, evidencias y trabajo que registraste. Los vínculos son afirmaciones por revisar, no validación de que algo sea cierto.</p></div></div><section class="trace-summary" aria-label="Resumen de vínculos"><strong>${links.length} ${links.length === 1 ? 'vínculo' : 'vínculos'}</strong><span>${connected.length} de ${records.length} registros conectados (${coverage}%)</span><span>${isolated.length} sin vínculos</span></section><section class="trace-section"><div class="section-top"><h2>Relaciones registradas</h2><span>Dirección y tipo conservados</span></div>${links.length ? `<div class="trace-links">${links.map(linkDescription).join('')}</div>` : '<div class="empty-state"><strong>Aún no hay relaciones guardadas.</strong><p>Desde los registros puedes crear un vínculo manual o pedir a la IA que proponga opciones y revisarlas.</p></div>'}</section><section class="trace-section"><div class="section-top"><h2>Registros del proyecto</h2><span>Conectados e independientes</span></div>${records.length ? `<div class="trace-records">${records.map(recordCard).join('')}</div>` : '<div class="empty-state"><strong>Aún no hay registros.</strong><p>Guarda contexto, decisiones, evidencia o trabajo para empezar a ver cómo se relacionan.</p></div>'}</section></div>`;
}
function portfolioPage() {
  const projects = state.portfolio || [];
  const date = timestamp => new Date(timestamp * 1000).toLocaleDateString('es-MX', {day:'numeric', month:'short', year:'numeric'});
  const cards = projects.map(project => {
    const ideas = project.ideas.length ? project.ideas.map(title => `<li>${escapeHtml(title)}</li>`).join('') : '<li class="portfolio-empty">Sin ideas guardadas</li>';
    const work = project.open_work.length ? project.open_work.map(item => `<li>${escapeHtml(item.title)}<small>${escapeHtml(statusLabels[item.status] || item.status)}</small></li>`).join('') : '<li class="portfolio-empty">Sin trabajo pendiente</li>';
    const activityLabel = project.last_activity.kind === 'conversation' ? 'Conversación' : project.last_activity.kind === 'record' ? 'Registro actualizado' : 'Proyecto';
    const checkpointDate = project.checkpoint_updated_at ? ` · actualizado ${date(project.checkpoint_updated_at)}` : '';
    return `<article class="portfolio-card"><header><div><h2>${escapeHtml(project.name)}</h2><p>${escapeHtml(project.description || 'Sin descripción.')}</p></div><button class="button primary" data-open-project="${escapeHtml(project.id)}">Abrir proyecto</button></header><p class="portfolio-goal"><strong>Objetivo</strong>${escapeHtml(project.product_goal || 'Todavía no registrado.')}</p><p class="portfolio-checkpoint"><strong>Punto de continuidad${checkpointDate}</strong><span>${escapeHtml(project.checkpoint || 'Todavía no registrado.')}</span></p><div class="portfolio-activity"><strong>Actividad reciente · ${activityLabel}</strong><span>${escapeHtml(project.last_activity.title)}</span><time datetime="${new Date(project.last_activity.at * 1000).toISOString()}">${date(project.last_activity.at)}</time></div><div class="portfolio-details"><section><h3>Ideas guardadas <span>${project.record_counts.idea}</span></h3><ul>${ideas}</ul></section><section><h3>Trabajo abierto <span>${project.open_work_count}</span></h3><ul>${work}</ul></section></div></article>`;
  }).join('');
  return `<div class="main-content"><div class="workspace-head"><div><div class="eyebrow">HILOS DE TRABAJO INDEPENDIENTES</div><h1 class="headline">Proyectos e ideas</h1><p class="subtitle">Mantén a la vista lo que estás explorando y construyendo. Cada proyecto conserva su propia conversación y contexto. Esta vista resume actividad; no compara valor ni recomienda prioridades.</p></div><button class="button primary" id="portfolioNewProject">+ Nuevo proyecto</button></div>${cards ? `<div class="portfolio-list">${cards}</div>` : '<div class="empty-state"><strong>Aún no hay proyectos.</strong><p>Crea un espacio para comenzar a explorar o construir una idea.</p><button class="button primary" id="portfolioNewProjectEmpty">+ Nuevo proyecto</button></div>'}</div>`;
}
function proposalPage() {
  if (state.proposalTourStep < 3) {
    const steps = [
      ['Qué sistema estoy proponiendo', 'Un sistema de desarrollo de producto con apoyo de IA. La persona trae una necesidad o trabajo existente; la IA interpreta el contexto y las perspectivas que podrían ayudar; la persona conserva las decisiones importantes. Las herramientas ejecutan el trabajo autorizado y aportan evidencia.', 'No propongo una metodología nueva ni un flujo obligatorio. La ayuda puede combinar disciplinas y retomar decisiones anteriores.'],
      ['Qué piezas veo hoy', 'Umbral es el espacio local experimental para conversar y conservar contexto de producto. governance-kit es una pieza distinta: reglas, procesos, skills y controles portables que se instalan en proyectos. Repositorios, verificación, seguridad, liberación y operación siguen en herramientas externas.', 'Así que el sistema concebido no equivale a “un sitio web”: el prototipo gráfico solo materializa una parte de la propuesta.'],
      ['Qué sigue abierto', 'Aún no sabemos si esta propuesta resuelve el problema de forma útil, qué responsabilidades conviene integrar o separar, ni cuánto contexto necesita la IA en situaciones reales.', 'Nada de esto aprueba una arquitectura o convierte las seis responsabilidades en seis productos. Es una primera propuesta para revisar; el detalle puede esperar.']
    ];
    const [title, summary, boundary] = steps[state.proposalTourStep];
    return `<div class="main-content proposal-tour"><div class="workspace-head"><div><h1 class="headline">Desarrollo de productos con IA</h1><p class="subtitle">Mi propuesta inicial, en tres partes breves. No es una decisión aprobada.</p></div></div><section class="proposal-tour-panel" aria-live="polite"><p class="proposal-tour-count">Parte ${state.proposalTourStep + 1} de 3</p><h2>${escapeHtml(title)}</h2><p>${escapeHtml(summary)}</p><p class="proposal-tour-boundary">${escapeHtml(boundary)}</p><div class="proposal-tour-actions">${state.proposalTourStep > 0 ? '<button class="button subtle" id="proposalTourBack">Anterior</button>' : '<span></span>'}${state.proposalTourStep < 2 ? '<button class="button primary" id="proposalTourNext">Siguiente</button>' : '<button class="button primary" id="proposalTourDetails">Ver el análisis completo</button>'}</div></section><p class="proposal-tour-note">Puedes cuestionar cualquier parte. Al terminar, volvemos a la conversación y la revisamos juntos; no tienes que explorar todas las secciones.</p></div>`;
  }
  const responsibilities = [
    ['Dirección de producto', 'Entender necesidades, oportunidades y resultados; la persona conserva la decisión sobre qué producto perseguir.'],
    ['Gestión del trabajo', 'Hacer visibles objetivos, decisiones, trabajo en curso y cambios de dirección sin imponer Scrum, Kanban ni otra secuencia.'],
    ['Ingeniería de software', 'Convertir cambios elegidos en trabajo de repositorio, con controles de ciclo de vida y evidencia de verificación.'],
    ['Gobernanza y riesgo', 'Aclarar autoridad, límites, políticas y excepciones; governance-kit ya ofrece una parte portable de esta responsabilidad.'],
    ['Conocimiento y continuidad', 'Conservar contexto, fuentes, decisiones, vínculos, supuestos y preguntas abiertas entre sesiones y proyectos.'],
    ['Aseguramiento y aprendizaje', 'Separar verificación técnica, aceptación humana, observación de uso y aprendizaje sobre resultados.']
  ];
  const cards = responsibilities.map(([title, description]) => `<article class="proposal-system-card"><h3>${escapeHtml(title)}</h3><p>${escapeHtml(description)}</p></article>`).join('');
  const authority = [
    ['IA: interpretar y proponer', 'Relacionar el pedido con contexto y perspectivas pertinentes; mostrar incertidumbre; proponer análisis, registros o acciones. Una respuesta no prueba que algo se investigó, guardó o verificó.'],
    ['Persona: elegir y autorizar', 'Definir o cambiar objetivo, alcance y prioridad; decidir qué conservar; autorizar trabajo con consecuencias; revisar y aceptar resultados.'],
    ['Herramientas y evidencia: ejecutar y observar', 'El repositorio recibe cambios autorizados; verificadores producen evidencia técnica; operación y contacto con usuarios aportan señales del resultado. La IA puede resumirlas, no sustituirlas.']
  ];
  const authorityCards = authority.map(([title, description]) => `<article><span class="model-status">LÍMITE PROPUESTO</span><h2>${escapeHtml(title)}</h2><p>${escapeHtml(description)}</p></article>`).join('');
  const disciplineMap = [
    ['Dirección de producto', 'Discovery y gestión de producto; el Product Goal de Scrum como referencia propia de ese marco.', 'Umbral conserva objetivo, ideas, decisiones y evidencia.', 'No valida necesidades ni decide qué oportunidad perseguir.', [['GOV.UK · necesidades de las personas', 'https://www.gov.uk/service-manual/service-standard/point-1-understand-user-needs'], ['Scrum Guide · Product Goal', 'https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-US.pdf']]],
    ['Gestión del trabajo y flujo', 'Scrum y Kanban describen enfoques diferentes para organizar el trabajo.', 'Umbral registra y ordena tareas por proyecto; el kit aporta instrucciones y plantillas de trabajo.', 'Ordenar tareas no convierte el sistema en Scrum, Kanban ni gestión de portafolio.', [['Scrum Guide', 'https://scrumguides.org/scrum-guide.html'], ['Kanban Guide', 'https://kanban.university/kanban-guide/']]],
    ['Requisitos y ciclo de vida', 'ISO/IEC/IEEE 12207:2026 define procesos que pueden aplicarse concurrente, iterativa y recursivamente; no exige un modelo ni método. ISO/IEC/IEEE 29148:2018 cubre ingeniería de requisitos y sigue vigente mientras su revisión está en curso.', 'El kit tiene fases y plantillas; Umbral puede relacionar ideas, decisiones, evidencia y trabajo.', 'Umbral no tiene tipos de requisito ni una cadena de trazabilidad de necesidad a aceptación.', [['ISO/IEC/IEEE 12207:2026 · ciclo de vida', 'https://www.iso.org/standard/90219.html'], ['ISO/IEC/IEEE 29148:2018 · vigente, en revisión', 'https://www.iso.org/standard/72089.html'], ['DIS 29148 · borrador, no vigente', 'https://www.iso.org/standard/94091.html'], ['NASA NPR 7123.1D · requisitos y trazabilidad', 'https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter3']]],
    ['Gobernanza y riesgo', 'Gobernanza de TI, desarrollo seguro y gestión de riesgos de IA.', 'governance-kit ofrece reglas portables y controles parciales; Umbral puede incluir su constitución si se activa.', 'La guía enviada al modelo no instala controles ni demuestra cumplimiento.', [['ISO/IEC 38500 · gobernanza de TI', 'https://www.iso.org/standard/81684.html'], ['NIST SSDF', 'https://csrc.nist.gov/pubs/sp/800/218/final'], ['NIST AI RMF', 'https://www.nist.gov/itl/ai-risk-management-framework']]],
    ['Conocimiento y continuidad', 'Calidad de documentación y gestión del conocimiento.', 'Umbral guarda conversación, checkpoint, registros, relaciones y handoff.', 'Los datos pueden quedar incompletos; prompt y fechas no garantizan que la IA detecte o resuelva conflictos.', [['DORA · calidad de documentación', 'https://dora.dev/capabilities/documentation-quality/']]],
    ['Aseguramiento, entrega y aprendizaje', 'Verificación y validación, entrega de software y retroalimentación de usuarios.', 'El kit aporta guías de revisión y pruebas; Umbral conserva evidencia y decisiones.', 'La ejecución de verificaciones, liberación, operación y resultados de usuario depende de herramientas y personas externas.', [['NASA NPR 7123.1D · verificación y validación', 'https://nodis3.gsfc.nasa.gov/displayDir.cfm?Internal_ID=N_PR_7123_001D_&page_name=Chapter3'], ['DORA · métricas y feedback', 'https://dora.dev/guides/dora-metrics/']]]
  ];
  const disciplineCards = disciplineMap.map(([title, disciplines, current, boundary, sources]) => `<article class="proposal-discipline-card"><h3>${escapeHtml(title)}</h3><p><strong>Perspectivas</strong>${escapeHtml(disciplines)}</p><p><strong>Qué existe</strong>${escapeHtml(current)}</p><p><strong>Límite observado</strong>${escapeHtml(boundary)}</p><p class="proposal-discipline-sources"><strong>Referencias · no consultadas automáticamente</strong>${sources.map(([name,url])=>`<a href="${escapeHtml(url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(name)} ↗</a>`).join('')}</p></article>`).join('');
  const interaction = [
    ['Aparece una necesidad', 'La persona puede traer una idea, pregunta, cambio, bloqueo o nueva evidencia.'],
    ['La IA interpreta', 'Relaciona el pedido con el objetivo, checkpoint, decisiones y evidencia disponibles; explica incertidumbres o conflictos cuando importan.'],
    ['La persona decide', 'Aclara objetivo, alcance, prioridad o autorización si la decisión tiene consecuencias.'],
    ['El trabajo ocurre', 'La conversación, el repositorio y otras herramientas participan según la necesidad y los permisos.'],
    ['La evidencia vuelve', 'Decisiones, cambios y resultados pueden actualizar el contexto y reabrir una cuestión anterior.']
  ].map(([title, description]) => `<article class="proposal-flow-item"><h3>${escapeHtml(title)}</h3><p>${escapeHtml(description)}</p></article>`).join('');
  const continuity = `<section class="proposal-system-callout"><strong>Continuidad entre sesiones y agentes</strong><p><b>Ya existe:</b> cada proyecto puede guardar un checkpoint humano editable y fechado; Umbral lo incluye en el contexto de IA y en el handoff junto con fechas de mensajes y registros. <b>Intención:</b> una dirección explícita más reciente orienta la respuesta actual; conflictos sin decisión clara se muestran, no se resuelven solo por fecha. <b>Pendiente:</b> esto depende de instrucciones al modelo; su consistencia y la utilidad del formato aún no se han comprobado.</p></section>`;
  const secondIdea = `<section class="proposal-system-callout"><strong>Cuando aparece una segunda idea a mitad del trabajo</strong><p><b>La IA ayudaría:</b> comparar la idea con el objetivo, decisiones y trabajo actual; explicar qué podría cambiar si se explora ahora y presentar opciones. <b>La persona decidiría:</b> mantenerla en el proyecto, abrir otro, dejarla pendiente o cambiar el objetivo actual. <b>Salida propuesta:</b> guardar la decisión de destino y el efecto reconocido sobre el trabajo abierto. <b>Contexto entre proyectos:</b> por defecto, la IA recibe solo el proyecto activo. Umbral ya permite elegir hasta 12 proyectos por solicitud para compartir únicamente nombre, objetivo, checkpoint y su fecha, hasta 3 ideas y 3 trabajos abiertos; no comparte conversaciones, decisiones, evidencias ni carpetas. La IA todavía no vincula proyectos ni registra la decisión de impacto.</p></section>`;
  return `<div class="main-content"><div class="workspace-head"><div><div class="eyebrow">HIPÓTESIS DE SISTEMA · NO ARQUITECTURA APROBADA</div><h1 class="headline">Desarrollo de productos con IA</h1><p class="subtitle">Un sistema que conecta dirección de producto, trabajo, ingeniería y aprendizaje con apoyo de IA. No es una metodología nueva ni un kit de gobernanza ampliado.</p></div></div><section class="proposal-system-callout"><strong>Problema descrito en la conversación · hipótesis, no requisito permanente</strong><p>Una persona que construye productos con IA puede perder contexto o decisiones, saltarse trabajo relevante y obtener resultados poco consistentes entre proyectos o colaboradores. El sistema intenta mantener el hilo y acercar perspectivas profesionales pertinentes sin exigir que una sola persona domine cada disciplina.</p></section><section class="proposal-system-callout"><strong>Idea central</strong><p>La persona trae una necesidad, una idea o trabajo existente. La IA interpreta qué ayuda y qué perspectivas pueden ser relevantes —incluso varias a la vez—, explica su lectura y lo que no sabe. La persona decide objetivos, prioridades, alcance y acciones con consecuencias.</p></section>${continuity}${secondIdea}<section class="model-section"><div class="section-top"><h2>Interacciones posibles durante el trabajo</h2><span>Sin etapas ni orden obligatorio</span></div><div class="proposal-flow">${interaction}</div><p class="field-hint">Una solicitud puede entrar por cualquier punto, combinar responsabilidades y regresar a una conversación o decisión anterior.</p></section><section class="model-section"><div class="section-top"><h2>Responsabilidades que conecta</h2><span>Se traslapan; no implican un producto cada una</span></div><div class="proposal-system-grid">${cards}</div></section><section class="proposal-system-split"><article><span class="model-status">EXISTE PARCIALMENTE</span><h2>Umbral</h2><p>Espacio local para conversar, conservar contexto, objetivos, decisiones, evidencia, trabajo y relaciones; permite abrir proyectos en paralelo y solicitar trabajo de Codex de forma explícita.</p></article><article><span class="model-status">PIEZA EXISTENTE</span><h2>governance-kit</h2><p>Kit portable de reglas, procesos, adaptadores, skills y controles para proyectos consumidores. Puede orientar trabajo de ingeniería; no selecciona productos ni gestiona un portafolio.</p></article><article><span class="model-status">FUERA DEL PROTOTIPO</span><h2>Herramientas y resultados</h2><p>Repositorio y revisión, verificación independiente, seguridad, liberación, operación y señales de uso dependen de herramientas y personas externas al Umbral actual.</p></article></section><section class="model-section"><div class="section-top"><h2>Límites de autoridad propuestos</h2><span>Reglas del sistema, no comportamiento validado</span></div><div class="proposal-system-split proposal-authority">${authorityCards}</div></section><section class="model-section"><div class="section-top"><h2>Cómo se relaciona con disciplinas conocidas</h2><span>Prácticas complementarias, no una metodología nueva</span></div><div class="proposal-discipline-grid">${disciplineCards}</div><p class="field-hint">Las fuentes son referencias disponibles, no evidencia de que Umbral las consultó. La persona o el asistente tendría que abrirlas y aplicarlas al caso para afirmar que se usaron.</p></section><section class="proposal-system-open"><h2>Qué sigue sin estar demostrado</h2><ul><li>Que esta experiencia resuelva un problema observado con usuarios.</li><li>Qué responsabilidades conviene integrar, componer o mantener como herramientas separadas.</li><li>Qué contexto y nivel de explicación necesita la IA en solicitudes reales.</li><li>Si conviene compartir resúmenes mínimos entre proyectos con la IA para evaluar ideas nuevas, y cómo se seleccionaría ese contexto.</li><li>Qué evidencia basta para aceptar cambios y afirmar resultados de producto.</li></ul><p>La conversación original hablaba de 16 capacidades históricas y seis dominios conceptuales. Ninguno constituye un mapa aprobado de módulos. Revisa el <button class="button link" id="openSystemMap">Mapa histórico y evidencia del checkout</button>.</p></section></div>`;
}
function areasPage() {
  return `<div class="main-content"><div class="workspace-head"><div><div class="eyebrow">CONOCIMIENTO QUE ACOMPAÑA EL TRABAJO</div><h1 class="headline">Distintas miradas,<br>un mismo proyecto.</h1><p class="subtitle">Estas perspectivas ayudan a interpretar tu solicitud. Pueden combinarse o no aplicar; no son pasos obligatorios.</p></div></div><div class="area-intro">Las referencias son puntos de partida. El asistente recibe sus títulos y enlaces; no consulta sus contenidos automáticamente ni puede afirmar que los leyó.</div><div class="area-list">${state.areas.map(area=>{const references=area.references||[{source:area.source,url:area.url}];return `<article class="area-item"><h2>${escapeHtml(area.name)}</h2><p>${escapeHtml(area.purpose)}</p><div class="area-references">${references.map(reference=>`<a href="${escapeHtml(reference.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(reference.source)} <span aria-hidden="true">↗</span></a>`).join('')}</div></article>`;}).join('')}</div></div>`;
}
function systemModelPage(model) {
  const capabilitiesById = Object.fromEntries(model.capabilities.map(capability=>[capability.id,capability]));
  const domains = model.responsibility_domains.map(domain=>`<article class="model-domain"><div class="model-domain-head"><span class="model-status">${escapeHtml(domain.observed_in_kit)}</span><h2>${escapeHtml(domain.name)}</h2></div><p>${escapeHtml(domain.responsibility)}</p><div class="model-tags">${domain.capabilities.map(id=>`<span>${escapeHtml(id)} · ${escapeHtml(capabilitiesById[id]?.name || 'Unknown capability')}</span>`).join('')}</div></article>`).join('');
  const capabilities = model.capabilities.map(capability=>`<article class="model-capability"><div class="model-capability-title"><strong>${escapeHtml(capability.id)}</strong><span>${escapeHtml(capability.name)}</span><small>Inventario histórico: ${escapeHtml(capability.historical_evidence)}</small></div><p><strong>En este checkout:</strong> ${escapeHtml(capability.current_checkout.status)}</p><div class="model-evidence">${capability.current_checkout.evidence.length?capability.current_checkout.evidence.map(path=>`<code>${escapeHtml(path)}</code>`).join(''):'<small>No se identificó un archivo equivalente en este checkout.</small>'}</div></article>`).join('');
  const hypotheses = model.identity_hypotheses.map(hypothesis=>`<li>${escapeHtml(hypothesis)}</li>`).join('');
  return `<div class="main-content"><div class="workspace-head"><div><div class="eyebrow">MODELO RECUPERADO · NO APROBADO</div><h1 class="headline">Mapa del sistema</h1><p class="subtitle">Separa responsabilidades amplias de las capacidades que el historial menciona. Sus relaciones se superponen y no determinan módulos ni productos.</p></div></div><div class="model-provenance"><strong>Procedencia y límite de evidencia</strong><p>${escapeHtml(model.provenance)}</p><p>El inventario enumera ${model.capabilities.length} capacidades históricas, no ${model.capabilities.length} dominios. Los ${model.responsibility_domains.length} dominios son una clasificación conceptual; una capacidad puede servir a varios. No son una arquitectura acordada.</p><p>Las etiquetas junto a los seis dominios reflejan la auditoría estática que describe la conversación; no son resultados de prueba. La evidencia por capacidad debajo apunta a los archivos observados en este checkout.</p><p>${escapeHtml(model.current_checkout_note)}</p></div><section class="model-section"><div class="section-top"><h2>${model.responsibility_domains.length} dominios de responsabilidad</h2><span>Relación conceptual</span></div><div class="model-domains">${domains}</div></section><section class="model-section"><div class="section-top"><h2>${model.capabilities.length} capacidades del inventario</h2><span>Historial y evidencia visible en este checkout</span></div><div class="model-capabilities">${capabilities}</div></section><section class="model-hypotheses"><h2>Dos hipótesis de identidad que siguen abiertas</h2><ul>${hypotheses}</ul><p>${escapeHtml(model.hypothesis_status)}</p></section></div>`;
}
function searchPage() {
  let results = '';
  if (state.searchResults) {
    results = state.searchResults.length ? `<div class="record-list">${state.searchResults.map(item => `<article class="record"><span class="record-kind">${escapeHtml(item.type==='message'?'Conversación':labels[item.kind])}</span><div><h3>${escapeHtml(item.title)}</h3><p>${escapeHtml(item.body)}</p><div class="record-meta">${new Date(item.created_at*1000).toLocaleDateString('es-MX',{day:'numeric',month:'short',year:'numeric'})}</div></div></article>`).join('')}</div>` : '<div class="empty-state"><strong>No encontré coincidencias.</strong><p>Prueba con otras palabras que recuerdes de este proyecto.</p></div>';
  }
  return `<div class="main-content"><div class="workspace-head"><div><div class="eyebrow">MEMORIA DEL PROYECTO</div><h1 class="headline">Encuentra el hilo.</h1><p class="subtitle">Busca en las conversaciones y los registros guardados de este proyecto.</p></div></div><form id="searchForm" class="search-form"><label class="sr-only" for="searchInput">Palabras para buscar</label><input id="searchInput" name="query" maxlength="500" required value="${escapeHtml(state.searchQuery)}" placeholder="Por ejemplo, reglas de precios"><button class="button primary">Buscar</button></form><p class="field-hint">La búsqueda usa coincidencias de palabras; puede no encontrar frases con otro significado. No consulta carpetas ni la web.</p>${results}</div>`;
}
function render() {
  if (!state.project) return;
  $('#knowledgeCount').textContent = count(['idea','evidence']); $('#decisionCount').textContent=count(['decision']); $('#taskCount').textContent=count(['task']);
  document.querySelectorAll('.nav-item').forEach(el => {
    const active = el.dataset.view === state.view;
    el.classList.toggle('active', active);
    if (active) el.setAttribute('aria-current', 'page');
    else el.removeAttribute('aria-current');
  });
  $('.app-shell').classList.toggle('portfolio-view', state.view==='portfolio');
  $('#main').innerHTML=state.view==='conversation'?conversation():state.view==='system'?systemModelPage(state.systemModel):state.view==='proposal'?proposalPage():state.view==='areas'?areasPage():state.view==='search'?searchPage():state.view==='trace'?tracePage():state.view==='portfolio'?portfolioPage():recordPage(state.view);
  $('#contextPanel').hidden = state.view==='portfolio';
  if (state.view!=='portfolio') renderSide();
  if (state.view==='portfolio') {
    const create=$('#portfolioNewProject')||$('#portfolioNewProjectEmpty');
    if(create)create.onclick=()=>projectDialog();
    document.querySelectorAll('[data-open-project]').forEach(button=>button.onclick=async()=>{
      try {
        const project=await api(`/api/projects/${button.dataset.openProject}`);
        state.project=project;state.contextProjectIds=[];state.searchQuery='';state.searchResults=null;state.view='conversation';await refreshProjects();render();$('#main').focus();
      } catch(error) { notify(error.message); }
    });
  }
  if(state.view==='proposal'){
    const back=$('#proposalTourBack'); if(back)back.onclick=()=>{state.proposalTourStep--;render();};
    const next=$('#proposalTourNext'); if(next)next.onclick=()=>{state.proposalTourStep++;render();};
    const details=$('#proposalTourDetails'); if(details)details.onclick=()=>{state.proposalTourStep=3;render();$('#main').focus();};
    const systemMap=$('#openSystemMap'); if(systemMap)systemMap.onclick=()=>{state.view='system';render();};
  }
  if (state.view==='conversation') {
    $('#addContext').onclick=()=>recordDialog('idea');
    $('#suggestRecords').onclick=suggestRecords;
    $('#chatForm').onsubmit=sendMessage;
    $('#chatMode').onchange=e=>{state.mode=e.target.value;if(state.mode==='work'){state.research=false;state.contextProjectIds=[];}$('#research').checked=state.research;$('#research').disabled=state.mode==='work';document.querySelectorAll('[data-context-project]').forEach(input=>{input.checked=state.contextProjectIds.includes(input.dataset.contextProject);input.disabled=state.mode==='work';});$('#modeNote').textContent=modeNotice();};
    $('#research').onchange=e=>{state.research=e.target.checked;};
    document.querySelectorAll('[data-context-project]').forEach(input=>input.onchange=()=>{
      const id=input.dataset.contextProject;
      state.contextProjectIds=input.checked?[...state.contextProjectIds,id]:state.contextProjectIds.filter(value=>value!==id);
      if(state.contextProjectIds.length>12){state.contextProjectIds=state.contextProjectIds.filter(value=>value!==id);input.checked=false;notify('Puedes incluir hasta 12 proyectos por solicitud.');}
      $('#modeNote').textContent=modeNotice();
    });
    $('#messageInput').onkeydown=e=>{if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();$('#chatForm').requestSubmit();}};
    document.querySelectorAll('[data-prompt]').forEach(b=>b.onclick=()=>{$('#messageInput').value=b.dataset.prompt;$('#messageInput').focus();});
    const messages=$('#messages'); messages.scrollTop=messages.scrollHeight;
  } else if (state.view === 'search') {
    $('#searchForm').onsubmit = async event => {
      event.preventDefault();
      const query = $('#searchInput').value.trim();
      if (!query) return;
      const projectId = state.project.id;
      try {
        const result = await api(`/api/projects/${projectId}/search?q=${encodeURIComponent(query)}`);
        if (state.project.id === projectId) { state.searchQuery = query; state.searchResults = result.results; render(); }
      } catch (error) { notify(error.message); }
    };
  } else if (state.view === 'trace') {
    document.querySelectorAll('[data-link]').forEach(b=>b.onclick=()=>{const item=state.project.records.find(r=>r.id===b.dataset.link);if(item)linkDialog(item);});
  } else if (['knowledge','decisions','work'].includes(state.view)) {
    const kind=state.view==='knowledge'?'idea':state.view==='decisions'?'decision':'task';
    $('#recordAdd').onclick=()=>recordDialog(kind); const empty=$('#emptyAdd'); if(empty) empty.onclick=()=>recordDialog(kind);
    const evidence=$('#addEvidence'); if(evidence) evidence.onclick=()=>recordDialog('evidence');
    document.querySelectorAll('[data-edit]').forEach(b=>b.onclick=()=>{const item=state.project.records.find(r=>r.id===b.dataset.edit);recordDialog(item.kind,item);});
    document.querySelectorAll('[data-link]').forEach(b=>b.onclick=()=>{const item=state.project.records.find(r=>r.id===b.dataset.link);linkDialog(item);});
    document.querySelectorAll('[data-move]').forEach(b=>b.onclick=async()=>{const projectId=state.project.id;try{const project=await api(`/api/projects/${projectId}/move-task`,{method:'POST',body:JSON.stringify({record_id:b.dataset.move,direction:b.dataset.direction})});if(state.project.id===projectId){state.project=project;await refreshProjects();render();}}catch(error){notify(error.message);}});
    document.querySelectorAll('[data-unlink]').forEach(b=>b.onclick=async()=>{if(!confirm('¿Quitar este vínculo? Los registros se conservarán.'))return;try{state.project=await api(`/api/links/${b.dataset.unlink}`,{method:'DELETE'});render();notify('Vínculo eliminado.');}catch(error){notify(error.message);}});
  }
}
function relationshipProposalCard(link, index) {
  return `<label class="suggestion"><input type="checkbox" name="chosenLinks" value="${index}"><span><span class="suggestion-kind">Vínculo propuesto · ${escapeHtml(relationLabels[link.relation])}</span><strong>${escapeHtml(link.source_title)} ${escapeHtml(relationLabels[link.relation])} ${escapeHtml(link.target_title)}</strong><small>Inferencia de la IA; revisa su base antes de guardarla: ${escapeHtml(link.rationale)}</small></span></label>`;
}
async function suggestRecords() {
  if (state.busy || !state.project) return;
  const projectId = state.project.id;
  state.busy = true; state.error = ''; render();
  try {
    const data = await api(`/api/projects/${projectId}/suggest`, {method:'POST',body:'{}'});
    if (state.project.id !== projectId) return;
    if (!data.suggestions.length && !data.relationships.length) { notify('No encontré propuestas nuevas respaldadas por la conversación.'); return; }
    const cards = data.suggestions.map((item, index) => `<label class="suggestion"><input type="checkbox" name="chosen" value="${index}"><span><span class="suggestion-kind">${escapeHtml(labels[item.kind])}</span><strong>${escapeHtml(item.title)}</strong><span>${escapeHtml(item.body)}</span><small>Referencia propuesta por IA: ${escapeHtml(item.rationale)}</small></span></label>`).join('');
    const linkCards = data.relationships.map(relationshipProposalCard).join('');
    const proposalSections = `${cards?`<h3 class="proposal-heading">Información propuesta</h3><div class="suggestion-list">${cards}</div>`:''}${linkCards?`<h3 class="proposal-heading">Relaciones propuestas</h3><div class="suggestion-list">${linkCards}</div>`:''}`;
    showDialog({title:'Revisar lo importante',overline:'PROPUESTAS DE LA IA',submit:'Guardar selección',fields:`<p class="field-hint">Elige por separado qué registros y vínculos conservar. Ninguna propuesta está guardada todavía. La relación no demuestra que el contenido sea verdadero.</p>${proposalSections}`,action:async form=>{
      const indexes = form.getAll('chosen').map(Number);
      const linkIndexes = form.getAll('chosenLinks').map(Number);
      if (!indexes.length && !linkIndexes.length) throw new Error('Selecciona al menos un registro o vínculo, o cancela.');
      const chosen = new Set(indexes);
      const relationships = linkIndexes.map(index=>data.relationships[index]).filter(Boolean);
      for(const link of relationships){
        for(const reference of [link.source_ref,link.target_ref]){
          const match=reference.match(/^suggestion:(\d+)$/);
          if(match&&!chosen.has(Number(match[1])))throw new Error('Selecciona también el registro propuesto que necesita este vínculo.');
        }
      }
      const items = indexes.map(index => ({...data.suggestions[index],suggestion_index:index})).filter(item=>item.kind);
      const project = await api(`/api/projects/${projectId}/save-suggestions`,{method:'POST',body:JSON.stringify({items,relationships})});
      if (state.project.id === projectId) { state.project = project; await refreshProjects(); render(); }
      notify('Selección guardada en el proyecto.');
    }});
  } catch(error) { state.error = error.message; }
  finally { state.busy = false; render(); }
}
async function sendMessage(event) {
  event.preventDefault(); if(state.busy)return;
  const message=$('#messageInput').value.trim(); if(!message)return;
  const projectId=state.project.id; state.busy=true; state.error='';
  state.project.messages.push({role:'user',body:message}); render();
  try {
    const project=await api(`/api/projects/${projectId}/chat`,{method:'POST',body:JSON.stringify({message,mode:state.mode,research:state.research,other_project_ids:state.contextProjectIds})});
    if(state.project.id===projectId){state.project=project;state.contextProjectIds=[];}
  } catch(error) {
    state.error=error.message; if(state.project.id===projectId) state.project=await api(`/api/projects/${projectId}`);
  } finally {state.busy=false;render();}
}
async function init() {
  try {
    await refreshProjects();
    if(!state.projects.length){
      state.project=await api('/api/projects',{method:'POST',body:JSON.stringify({name:'Mi primer proyecto',description:'Un espacio para explorar una idea de producto.'})}); await refreshProjects();
    } else state.project=await api(`/api/projects/${state.projects[0].id}`);
    render();
  } catch(error) {$('#main').innerHTML=`<div class="main-content"><h1>No se pudo abrir el espacio.</h1><p>${escapeHtml(error.message)}</p></div>`;}
}
document.querySelectorAll('.nav-item').forEach(b=>b.onclick=async()=>{state.view=b.dataset.view;if(state.view==='proposal')state.proposalTourStep=0;if(state.view==='portfolio'){try{await refreshProjects();}catch(error){notify(error.message);}}render();$('#main').focus();});
$('#newProjectBtn').onclick=()=>projectDialog();
$('#settingsBtn').onclick=()=>projectDialog(true);
$('#mobileSettingsBtn').onclick=()=>projectDialog(true);
$('#projectSelect').onchange=async e=>{try{state.project=await api(`/api/projects/${e.target.value}`);state.contextProjectIds=[];state.searchQuery='';state.searchResults=null;state.view='conversation';await refreshProjects();render();}catch(error){notify(error.message);}};
$('#closeModal').onclick=()=>$('#modal').close(); $('#cancelModal').onclick=()=>$('#modal').close();
$('#portableBtn').onclick=portabilityDialog;
$('#mobilePortableBtn').onclick=portabilityDialog;
$('#importFile').onchange=async event=>{
  const file=event.target.files[0];event.target.value='';if(!file)return;
  if(file.size>MAX_BACKUP_BYTES){notify('El respaldo supera el límite de 5 MB.');return;}
  try{
    const data=JSON.parse(await file.text());
    const project=await api('/api/import',{method:'POST',body:JSON.stringify(data)});
    state.project=project;state.contextProjectIds=[];state.searchQuery='';state.searchResults=null;state.view='conversation';await refreshProjects();render();
    notify('Respaldo importado como proyecto independiente.');
  }catch(error){notify(error instanceof SyntaxError?'El archivo no contiene JSON válido.':error.message);}
};
init();
