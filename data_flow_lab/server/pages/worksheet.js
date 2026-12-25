// The flow worksheet. It knows nothing about any app: it only keeps what you type, and draws it.
const FIELDS = { sender: 'sender', recipient: 'recipient', subject: 'about whom', info: 'information', terms: 'on what terms' };
const COLORS = { fits: '#2E7576', 'does not fit': '#E8412C', 'cannot judge': '#5F6B70' };
const UNJUDGED = '#13475E';
const SOLOVE = {
  Collection: ['Surveillance', 'Interrogation'],
  Processing: ['Aggregation', 'Identification', 'Insecurity', 'Secondary use', 'Exclusion'],
  Dissemination: ['Breach of confidentiality', 'Disclosure', 'Exposure', 'Increased accessibility', 'Blackmail', 'Appropriation', 'Distortion'],
  Invasion: ['Intrusion', 'Decisional interference'],
};

const $ = (id) => document.getElementById(id);
const write = $('write').elements, judge = $('judge').elements;
let sheet = localStorage.getItem('sheet') || '1';   // two sheets: the guided part, and your own app
let flows = JSON.parse(localStorage.getItem(`flows-${sheet}`) || '[]');
let chosen = -1;    // the flow being judged
let editing = -1;   // the flow being rewritten

function el(tag, text, className = '') {
  const e = document.createElement(tag);
  e.textContent = text;
  e.className = className;
  return e;
}

// ---- step 1: write a flow down
$('write').addEventListener('submit', (event) => {
  event.preventDefault();
  const flow = { found: write.found.value.trim(), unnamed: write.unnamed.checked };
  for (const name in FIELDS) flow[name] = write[name].value.trim();
  // A flow has all five parameters. A kind of data on its own is not a flow.
  const missing = Object.keys(FIELDS).filter((name) => !flow[name]).map((name) => FIELDS[name]);
  if (missing.length) {
    $('message').textContent = `Not a flow yet. Missing: ${missing.join(', ')}.`;
    return;
  }
  if (editing >= 0) flows[editing] = { ...flows[editing], ...flow }; else flows.push(flow);
  editing = -1;
  $('write').reset();
  $('save').textContent = 'Add flow';
  $('message').textContent = '';
  show();
});

// ---- step 2: judge a flow
function choose(i) {
  chosen = i;
  const f = flows[i];
  $('sentence').textContent = f && `Flow ${i + 1}: ${f.info}. About: ${f.subject}. From: ${f.sender}. To: ${f.recipient}${f.unnamed ? ' (not named)' : ''}. Terms: ${f.terms}.`;
  judge.context.value = f?.context || '';
  judge.norm.value = f?.norm || '';
  judge.decided.value = f?.decided || '';
  $('advice').textContent = f?.problem ? `Problem: ${f.problem}` : '';
  $('write').hidden = i >= 0;
  $('judge').hidden = i < 0;
  $('classes').hidden = true;
  $('diagram').hidden = false;
  show();
}

$('verdicts').addEventListener('click', (event) => {
  const verdict = event.target.dataset.verdict, f = flows[chosen];
  if (!verdict) return;
  f.context = judge.context.value.trim();
  f.norm = judge.norm.value.trim();
  // The verdict comes last: without a context and its norm it would only be a feeling.
  if (!f.context || !f.norm) {
    $('advice').textContent = 'First name the context, and what people expect there.';
    return;
  }
  if (f.verdict !== verdict) f.problem = '';
  f.verdict = verdict;
  $('advice').textContent = f.problem ? `Problem: ${f.problem}` : '';
  $('classes').hidden = verdict === 'fits';
  $('diagram').hidden = verdict !== 'fits';
  show();
});

// ---- step 3: name the problem
for (const [group, names] of Object.entries(SOLOVE)) {
  const column = document.createElement('div');
  column.append(el('h2', group));
  for (const name of names) {
    const button = el('button', name);
    button.addEventListener('click', () => {
      flows[chosen].problem = name;
      choose(chosen);
    });
    column.append(button);
  }
  $('classes').append(column);
}

$('edit').addEventListener('click', () => {
  const f = flows[chosen];
  for (const name of [...Object.keys(FIELDS), 'found']) write[name].value = f[name];
  write.unnamed.checked = f.unnamed;
  editing = chosen;
  $('save').textContent = `Save flow ${chosen + 1}`;
  choose(-1);
});
$('close').addEventListener('click', () => choose(-1));
judge.decided.addEventListener('change', () => { flows[chosen].decided = judge.decided.value; show(); });
// What is typed is kept at once, also when you close the flow or go on to the next one without a new verdict.
for (const name of ['context', 'norm']) judge[name].addEventListener('input', () => {
  flows[chosen][name] = judge[name].value.trim();
  keep();
});
$('remove').addEventListener('click', () => { flows.splice(chosen, 1); choose(-1); });
$('judge').addEventListener('submit', (event) => event.preventDefault());

// ---- the buttons at the top. The lab's screen (browser/desk.py) moves the windows and writes the files.
const ask = (what) => window.ask?.(what);
const status = (text) => { $('status').textContent = text; };
function blankForm() {
  editing = -1;
  $('write').reset();
  $('save').textContent = 'Add flow';
  $('message').textContent = '';
  status('');
}
for (const button of document.querySelectorAll('[data-sheet]')) button.addEventListener('click', () => {
  sheet = button.dataset.sheet;
  localStorage.setItem('sheet', sheet);
  flows = JSON.parse(localStorage.getItem(`flows-${sheet}`) || '[]');
  blankForm();
  choose(-1);
});
$('full').addEventListener('click', () => { choose(-1); ask(innerWidth >= 1000 ? 'side by side' : 'full sheet'); });
$('start').addEventListener('click', () => ask('start page'));
$('store').addEventListener('click', () => { status('Saving...'); ask('save'); });
function saved() { status(`Part ${sheet} saved. Now copy it out with the command in the guide.`); }
let sure = 0;       // clearing asks for a second click
$('clear').addEventListener('click', () => {
  clearTimeout(sure);
  if ($('clear').textContent === 'Clear sheet') {
    $('clear').textContent = 'Click again to clear';
    sure = setTimeout(() => { $('clear').textContent = 'Clear sheet'; }, 4000);
    return;
  }
  $('clear').textContent = 'Clear sheet';
  flows = [];
  blankForm();
  choose(-1);
});
if (location.search === '?picture') $('tools').hidden = true;

// ---- the drawing: whoever only sends stands on the left, whoever only receives on the right
function columns() {
  const column = {};
  for (const f of flows) { column[f.sender] ??= 0; column[f.recipient] ??= 0; }
  const names = Object.keys(column);
  for (const _ of names) for (const f of flows) {
    if (f.sender !== f.recipient) column[f.recipient] = Math.min(names.length - 1, Math.max(column[f.recipient], column[f.sender] + 1));
  }
  return column;
}

function draw() {
  const area = $('diagram'), wide = innerWidth >= 1000;
  area.replaceChildren();
  area.style.minHeight = '';
  if (!area.clientWidth || !flows.length) return;
  const column = columns(), last = Math.max(...Object.values(column)), at = {};
  // Room for the fullest column of boxes, and for the arrows that run between the same two boxes.
  const twins = (f) => flows.filter((g) => g.sender === f.sender && g.recipient === f.recipient);
  const most = Math.max(...Object.values(column).map((c) => Object.values(column).filter((d) => d === c).length), ...flows.map((f) => twins(f).length));
  const room = most * (most > 3 ? 98 : 84);
  if (wide) area.style.minHeight = `${Math.max(280, room)}px`;
  const height = Math.max(area.clientHeight, room), width = area.clientWidth - (height > area.clientHeight ? 16 : 0);  // 16: its scroll bar
  const side = (wide ? 110 : 62) + 14;
  for (let c = 0; c <= last; c++) {
    const names = Object.keys(column).filter((name) => column[name] === c);
    names.forEach((name, i) => { at[name] = [side + (width - 2 * side) * c / Math.max(1, last), height * (i + 0.5) / names.length]; });
  }
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.innerHTML = `<defs>${[...Object.values(COLORS), UNJUDGED].map((c) => `<marker id="tip${c.slice(1)}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 10 5 0 10z" style="fill:${c}"/></marker>`).join('')}</defs>`;
  svg.style.height = `${height}px`;
  area.append(svg);
  flows.forEach((f, i) => {
    const same = twins(f);
    const shift = (same.indexOf(f) - (same.length - 1) / 2) * Math.min(130, height / Math.max(3, same.length));
    const color = COLORS[f.verdict] || UNJUDGED, half = side - 14;
    const [x1, y1] = at[f.sender], [x2, y2] = at[f.recipient];
    // Arrows that leave one box start a little apart, in the order of the boxes they go to.
    const goals = [...new Set(flows.filter((g) => g.sender === f.sender).map((g) => g.recipient))].sort((a, b) => at[a][1] - at[b][1]);
    const apart = (goals.indexOf(f.recipient) - (goals.length - 1) / 2) * 12;
    const from = [x1 + half, y1 + shift / 8 + apart], to = [x2 - half - 2, y2 + shift / 8], run = to[0] - from[0];
    // With many goals the arrows turn early, so that their labels stand further apart.
    const [turn1, turn2] = goals.length > 3 ? [0.15, 0.35] : [0.5, 0.5];
    const line = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    line.setAttribute('d', `M${from} C${from[0] + run * turn1} ${from[1] + shift * 1.3} ${from[0] + run * turn2} ${to[1] + shift * 1.3} ${to}`);
    line.setAttribute('style', `stroke:${color}${f.unnamed ? ';stroke-dasharray:9 7' : ''}`);
    line.setAttribute('marker-end', `url(#tip${color.slice(1)})`);
    svg.append(line);
    const label = el('div', '', `flow${i === chosen ? ' chosen' : ''}`);
    label.id = `flow${i + 1}`;
    label.append(el('i', i + 1), f.info);
    if (f.verdict) {
      const verdict = el('b', f.verdict);
      if (f.problem) verdict.append(el('span', `: ${f.problem.toLowerCase()}`));
      label.append(verdict);
    }
    const long = line.getTotalLength();
    let along = long / 2;
    if (goals.length > 3) while (along < long && line.getPointAtLength(along).x < from[0] + run / 2) along += 2;
    const point = line.getPointAtLength(along);
    label.style.cssText = `left:${point.x}px;top:${point.y}px;--c:${color}`;
    label.addEventListener('click', () => choose(i));
    area.append(label);
  });
  for (const name in at) {
    const node = el('div', name, 'node');
    if (flows.some((f) => f.recipient === name && f.unnamed)) node.classList.add('unnamed');
    node.style.left = `${at[name][0]}px`;
    node.style.top = `${at[name][1]}px`;
    area.append(node);
  }
}

function keep() {
  localStorage.setItem(`flows-${sheet}`, JSON.stringify(flows));
  window.keepSheets?.({ ...localStorage });   // the lab's screen writes both sheets to a file
}

function show() {
  for (const button of document.querySelectorAll('[data-verdict]')) {
    button.classList.toggle('now', button.dataset.verdict === flows[chosen]?.verdict);
    button.style.setProperty('--c', COLORS[button.dataset.verdict]);
  }
  keep();
  $('table').tBodies[0].replaceChildren(...flows.map((f, i) => {
    const row = document.createElement('tr');
    for (const text of [i + 1, f.info, f.subject, f.sender, f.unnamed ? `${f.recipient} (not named)` : f.recipient, f.terms, f.found, f.norm || '']) row.append(el('td', text));
    row.append(el('td', f.verdict || '', 'verdict'), el('td', f.decided || ''), el('td', f.problem || ''));
    row.style.setProperty('--c', COLORS[f.verdict] || UNJUDGED);
    return row;
  }));
  for (const button of document.querySelectorAll('[data-sheet]')) button.classList.toggle('now', button.dataset.sheet === sheet);
  $('full').textContent = innerWidth >= 1000 ? 'Side by side' : 'Full sheet';
  draw();
}
addEventListener('resize', show);
document.fonts.ready.then(() => { show(); document.body.dataset.drawn = 'yes'; });
