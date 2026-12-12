const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const source = fs.readFileSync(path.join(__dirname, '../static/app.js'), 'utf8');
const start = source.indexOf('const MAX_BACKUP_BYTES');
const end = source.indexOf('function portabilityDialog()', start);
assert.ok(start >= 0 && end > start);
const sandbox = { TextEncoder, escapeHtml: value => String(value ?? '').replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char])),
  labels: {idea:'Contexto', evidence:'Evidencia', decision:'Decisión', task:'Trabajo'},
  statusLabels: {open:'Pendiente', in_progress:'En curso', done:'Terminado'},
  relationLabels: {related:'se relaciona con', supported_by:'se fundamenta en', implements:'implementa', verifies:'verifica'} };
vm.runInNewContext(source.slice(start, end), sandbox);
const mapStart = source.indexOf('function systemModelPage(');
const mapEnd = source.indexOf('function searchPage()', mapStart);
assert.ok(mapStart >= 0 && mapEnd > mapStart);
vm.runInNewContext(source.slice(mapStart, mapEnd), sandbox);
const relationshipStart = source.indexOf('function relationshipProposalCard(');
const suggestStart = source.indexOf('async function suggestRecords()', relationshipStart);
assert.ok(relationshipStart >= 0 && suggestStart > relationshipStart);
vm.runInNewContext(source.slice(relationshipStart, suggestStart), sandbox);
const traceStart = source.indexOf('function tracePage()');
const traceEnd = source.indexOf('function areasPage()', traceStart);
assert.ok(traceStart >= 0 && traceEnd > traceStart);
sandbox.state = {};
vm.runInNewContext(source.slice(traceStart, traceEnd), sandbox);

test('handoff preserves project records, links, and recent conversation with provenance', () => {
  const records = [
    {id:'a',kind:'decision',title:'Decisión',body:'Razón acordada'},
    {id:'b',kind:'evidence',title:'Entrevistas',body:'Tres entrevistas'},
    {id:'c',kind:'task',title:'Construir',body:'Crear vista',status:'in_progress'}
  ];
  const messages=Array.from({length:14},(_,i)=>({role:i%2?'assistant':'user',body:`Mensaje ${i}`,created_at:1700000000+i}));
  const output=sandbox.handoffMarkdown({name:'Proyecto',description:'Propósito',records,
    links:[{source_id:'a',target_id:'b',relation:'supported_by',rationale:'The interviews support this decision.'}],messages});
  assert.match(output,/Decisión se fundamenta en Entrevistas/);
  assert.match(output,/Razón registrada: The interviews support this decision/);
  assert.match(output,/Estado registrado: En curso/);
  assert.match(output,/las evidencias registradas no se consideran verificadas automáticamente/i);
  assert.doesNotMatch(output,/Mensaje 0\n/);
  assert.match(output,/> Mensaje 13/);
  assert.match(output,/hasta 12 mensajes recientes/);
});

test('handoff preserves the product goal and chosen work order', () => {
  const output=sandbox.handoffMarkdown({name:'Proyecto',description:'Descripción',product_goal:'Ayudar a lectores',
    records:[{id:'a',kind:'task',title:'Segundo',body:'',status:'open',position:2},
      {id:'b',kind:'task',title:'Primero',body:'',status:'open',position:1}],links:[],messages:[]});
  assert.match(output,/Objetivo de producto[\s\S]*Ayudar a lectores/);
  assert.ok(output.indexOf('### Primero') < output.indexOf('### Segundo'));
});

test('JSON backup preserves all portable data and strips local access settings', () => {
  const project={name:'Proyecto',workspace:'/private/project',governance:1,product_goal:'Ayudar',
    records:[{id:'r1',kind:'idea',title:'Idea'}],messages:[{role:'user',body:'Contexto'}],links:[]};
  const output=sandbox.serializeBackup(project);
  const backup=JSON.parse(output);
  assert.equal(backup.format,'umbral-project');
  assert.equal(backup.project.product_goal,'Ayudar');
  assert.deepEqual(backup.project.records,project.records);
  assert.deepEqual(backup.project.messages,project.messages);
  assert.equal(backup.project.workspace,'');
  assert.equal(backup.project.governance,0);
  assert.ok(new TextEncoder().encode(output).byteLength <= 5_000_000);
});

test('JSON backup refuses to download partial data when a count limit is exceeded', () => {
  const project={name:'Large',records:Array.from({length:1001},(_,i)=>({id:String(i)})),messages:[],links:[]};
  assert.throws(()=>sandbox.serializeBackup(project),/No se descargó un archivo parcial/);
});

test('JSON backup refuses to download partial data when the byte limit is exceeded', () => {
  const project={name:'Large',records:[],messages:[{role:'user',body:'x'.repeat(5_000_000)}],links:[]};
  assert.throws(()=>sandbox.serializeBackup(project),/supera el límite de 5 MB/);
});

test('system map distinguishes historical capabilities from responsibility domains', () => {
  const model={provenance:'Material histórico de varios proyectos.',current_checkout_note:'Lectura estática.',responsibility_domains:[
    {id:'governance',name:'Gobernanza',observed_in_kit:'Central',responsibility:'Autoridad y reglas.',capabilities:['C01']}],
    capabilities:[{id:'C01',name:'Autoridad',historical_evidence:'Documentado',current_checkout:{status:'Parcial en el checkout.',evidence:['core/AGENTS.md']}}],
    identity_hypotheses:['Una hipótesis'],hypothesis_status:'Sin decisión.'};
  const output=sandbox.systemModelPage(model);
  assert.match(output,/capacidades del inventario/);
  assert.match(output,/dominios de responsabilidad/);
  assert.match(output,/capacidades históricas/);
  assert.match(output,/no son resultados de prueba/);
  assert.match(output,/C01 · Autoridad/);
  assert.match(output,/core\/AGENTS\.md/);
  assert.match(output,/Sin decisión/);
});

test('relationship proposals show endpoints and rationale without saving them', () => {
  const output=sandbox.relationshipProposalCard({source_title:'Need',target_title:'Decision',
    relation:'supported_by',rationale:'The person linked both ideas.'},0);
  assert.match(output,/name="chosenLinks"/);
  assert.match(output,/Need se fundamenta en Decision/);
  assert.match(output,/Inferencia de la IA/);
  assert.match(output,/The person linked both ideas/);
  assert.doesNotMatch(output,/<script>/);
});

test('project trace displays relationship direction, rationale, and isolated records', () => {
  sandbox.state.project={name:'Proyecto <x>',records:[
    {id:'idea',kind:'idea',title:'Necesidad',body:'Personas necesitan orientación'},
    {id:'decision',kind:'decision',title:'Decisión'},
    {id:'task',kind:'task',title:'Trabajo aislado'}],links:[
      {id:'l1',source_id:'decision',target_id:'idea',relation:'supported_by',rationale:'La entrevista lo respalda'}]};
  const output=sandbox.tracePage();
  assert.match(output,/Trazabilidad del proyecto/);
  assert.match(output,/2 de 3 registros conectados \(67%\)/);
  assert.match(output,/Decisión<\/strong><span>se fundamenta en<\/span><strong>Necesidad/);
  assert.match(output,/Razón registrada: La entrevista lo respalda/);
  assert.match(output,/Trabajo aislado/);
  assert.match(output,/Sin vínculos registrados/);
  assert.match(output,/Proyecto &lt;x&gt;/);
  assert.doesNotMatch(output,/<x>/);
});
