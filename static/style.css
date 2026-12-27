<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>BreastCare AI | Breast Cancer Classification</title>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--navy:#12085c;--blue:#0a3fa8;--sky:#1283e8;--pink:#ff4fa3;--red:#d6163f}
html{scroll-behavior:smooth}
body{font-family:Montserrat,Arial,sans-serif;background:var(--navy);color:#fff;line-height:1.6}
.hero{position:relative;min-height:100vh;background:linear-gradient(100deg,var(--navy),var(--blue) 50%,var(--sky));overflow:hidden;display:flex;flex-direction:column}
#wave{position:absolute;inset:0;width:100%;height:100%}
nav,.intro{position:relative}
nav{display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:1.5rem 4%}
.logo{display:flex;align-items:center;gap:.6rem;font-size:1.4rem;font-weight:700}
.logo span{color:var(--pink)}
.links{display:flex;gap:3rem}
a{color:#fff;text-decoration:none}
.links a{font-size:.8rem;font-weight:700;text-transform:uppercase}
.menu{display:none;background:none;border:0;color:#fff;font-size:1.8rem;cursor:pointer}
.intro{margin:auto 0;padding:3rem 7% 6rem}
h1{font-size:clamp(2.4rem,6vw,4.6rem);line-height:1.15;font-weight:700}
.intro p{max-width:30rem;margin:1.2rem 0 2rem;font-size:.95rem}
.btn{display:inline-block;font:700 .9rem Montserrat,Arial,sans-serif;padding:.9rem 1.8rem;border-radius:9px;border:2px solid var(--red);background:#fff;color:var(--red);cursor:pointer}
.btn.alt{background:transparent;border-color:#fff;color:#fff}
.btn:hover{filter:brightness(.92)}
a:focus-visible,button:focus-visible{outline:3px solid var(--pink);outline-offset:3px}
section{max-width:1200px;margin:auto;padding:4rem 5%}
h2{font-size:2rem;margin-bottom:1.5rem}
h3{margin:2rem 0 1rem}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:1.2rem}
.card{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);border-radius:12px;padding:1.4rem}
.card p{font-size:.85rem;opacity:.85}
label{display:block;font-size:.8rem;margin-bottom:.3rem}
input{width:100%;padding:.8rem;border-radius:8px;border:2px solid transparent;font:inherit;color:var(--navy);background:#fff}
input:focus{outline:0;border-color:var(--pink)}
.actions{display:flex;flex-wrap:wrap;gap:1rem;margin-top:2.5rem}
.Benign{color:#5dffa6}.Malignant{color:#ff86b8}
.bar{height:8px;background:rgba(255,255,255,.2);border-radius:8px;overflow:hidden}
.bar div{height:100%;background:var(--pink)}
footer{text-align:center;padding:2rem;background:rgba(0,0,0,.3);font-size:.85rem}
@media(max-width:800px){
.menu{display:block}
.links{display:none;position:absolute;top:100%;left:0;right:0;flex-direction:column;gap:1rem;padding:1.5rem;background:var(--navy);z-index:5}
.links.open{display:flex}
}
.hero{background:linear-gradient(105deg,#020f45,#03297a 40%,#0360bd 70%,#0390ea)}
.menu{display:block;background:none;border:0;color:#fff;font-size:2rem;cursor:pointer}
#drop{display:none;position:absolute;right:4%;top:100%;flex-direction:column;gap:.8rem;padding:1.2rem 2rem;background:var(--navy);border-radius:10px;z-index:5}
#drop.open{display:flex}
h1{font-weight:700}h1 span{color:#ff7fd4}
.btn.try{background:#ff7fd4;border-color:#ff7fd4;color:var(--navy)}
.stats{display:flex;flex-wrap:wrap;gap:1.5rem;margin-top:2.5rem}
.stat{display:flex;align-items:center;gap:.8rem;padding-right:1.5rem;border-right:1px solid rgba(255,255,255,.4)}
.stat:last-child{border:0}
.stat svg{width:40px;height:40px;fill:none;stroke:#fff;stroke-width:1.6}
.stat b{display:block;font-size:1.7rem;line-height:1.2}
.stat small{opacity:.75;font-weight:600}
@media(max-width:800px){.links{display:none}.intro{padding-bottom:18rem}}
#models h2{text-align:center}
body{background:linear-gradient(180deg,#020f45,#03297a 30%,#0453a8 65%,#020f45)}
section{padding:5rem 5%}
h2{font-size:clamp(1.8rem,4vw,2.6rem);text-align:center;margin-bottom:.8rem}
h2::after{content:"";display:block;width:70px;height:4px;border-radius:4px;background:#ff7fd4;margin:.8rem auto 1.2rem}
#predict>p{text-align:center;opacity:.8;margin-bottom:2rem}
#predictionForm{background:rgba(2,15,69,.55);border:1px solid rgba(255,255,255,.18);border-radius:28px;padding:clamp(1.2rem,4vw,3rem);box-shadow:0 25px 60px rgba(0,0,0,.3)}
#fields h3{color:#ff7fd4;margin:0 0 1.2rem;padding-bottom:.6rem;border-bottom:1px solid rgba(255,255,255,.18)}
#fields .grid{margin-bottom:2.8rem}
label{font-weight:600;color:#cfdcff}
input{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.22);border-radius:12px;color:#fff;transition:border-color .2s,box-shadow .2s}
input::placeholder{color:rgba(255,255,255,.4)}
input:focus{border-color:#ff7fd4;box-shadow:0 0 0 3px rgba(255,127,212,.3)}
.actions{justify-content:center;margin-top:0}
.actions .btn{border-radius:12px;min-width:200px}
.actions #run{background:#ff7fd4;border-color:#ff7fd4;color:#12085c}
.actions .alt{border-color:rgba(255,255,255,.5)}
#resultsGrid .card{background:rgba(2,15,69,.6);border-color:rgba(255,127,212,.45);border-radius:20px;text-align:center}
#resultsGrid h3{font-size:1.6rem;margin:1rem 0}
footer{background:#020f45;border-top:1px solid rgba(255,127,212,.4);color:#cfdcff}
#ring{position:relative;max-width:420px;height:504px;margin:0 auto}
.tile{position:absolute;left:50%;transform:translateX(-50%);height:320px;border:0;border-radius:22px;padding:0 1.5rem;color:#fff;font:inherit;cursor:pointer;display:flex;flex-direction:column;align-items:center;box-shadow:0 -4px 18px rgba(0,0,0,.25);transition:top .45s,width .45s}
.tile b{line-height:46px;white-space:nowrap}
.tile svg{width:90px;height:90px;fill:none;stroke:#fff;stroke-width:1.3;margin:2.5rem 0 1.5rem}
.tile:not(.front) svg,.tile:not(.front) span{visibility:hidden}
@media(prefers-reduced-motion:reduce){.tile{transition:none}}
</style>
</head>
<body>
<header class="hero" id="home">
  <canvas id="wave" aria-hidden="true"></canvas>
  <div class="intro">
    <h1>Breast Cancer<br><span>Classification System</span></h1>
    <p>Advanced machine learning models working together to provide accurate breast cancer predictions using the Wisconsin Diagnostic Dataset.</p>
    <a class="btn try" href="#predict">TRY THE SYSTEM →</a>
    <div class="stats"><div class="stat"><svg viewBox="0 0 24 24"><path d="M12 5C10 2 5 3 5 7C2 8 2 13 5 15C5 20 10 22 12 19C14 22 19 20 19 15C22 13 22 8 19 7C19 3 14 2 12 5V19M5 11H9M15 14H19"/></svg><div><b>5</b><small>ML MODELS</small></div></div><div class="stat"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="5"/><path d="M12 12L22 2"/></svg><div><b>97%</b><small>ACCURACY</small></div></div><div class="stat"><svg viewBox="0 0 24 24"><path d="M12 2L2 7L12 12L22 7ZM2 12L12 17L22 12M2 17L12 22L22 17"/></svg><div><b>30</b><small>FEATURES</small></div></div></div>
  </div>
</header>

<section id="models">
  <h2>Available models</h2>
  <div id="ring"></div>
</section>

<section id="predict">
  <h2>Enter patient data</h2>
  <p>Provide the measurements of the cell nuclei.</p>
  <form id="predictionForm">
    <div id="fields"></div>
    <div class="actions">
      <button class="btn" type="submit" id="run">Run prediction</button>
      <button class="btn alt" type="button" onclick="fillSampleData()">Use default values</button>
      <button class="btn alt" type="button" onclick="clearForm()">Clear all</button>
    </div>
  </form>
</section>

<section id="resultsSection" hidden>
  <h2>Prediction results</h2>
  <div class="grid" id="resultsGrid"></div>
</section>

<footer id="contact">
  <p>© 2026 BreastCare AI</p>
  <p>Disclaimer: This is an educational project. Always consult medical professionals for diagnosis.</p>
</footer>

<script>
const models = {
  knn: ['K-Nearest Neighbors', 'Distance-based classification using nearest data points'],
  naive_bayes: ['Naive Bayes', "Probabilistic classifier based on Bayes' theorem"],
  decision_tree: ['Decision Tree', 'Tree-based model using feature-based decision rules'],
  random_forest: ['Random Forest', 'Ensemble of decision trees for robust predictions'],
  svm: ['Support Vector Machine', 'Optimal hyperplane separation for classification']
};
const art = [
  ['#5b6ee1,#2a1b6b', '<circle cx="12" cy="12" r="3"/><circle cx="4" cy="6" r="2"/><circle cx="20" cy="7" r="2"/><circle cx="7" cy="20" r="2"/><path d="M6 7l4 3M18 8l-4 3M8 18l3-4"/>'],
  ['#ff6fb5,#a3125c', '<path d="M2 19C8 19 8 5 12 5s4 14 10 14M2 21h20"/>'],
  ['#1fb6d9,#07486b', '<path d="M12 3v5M5 16V8h14v8"/><circle cx="5" cy="19" r="3"/><circle cx="19" cy="19" r="3"/>'],
  ['#2fbf83,#0b4f3c', '<path d="M7 3l5 9H2zM17 3l5 9H12zM12 11l5 9H7zM12 20v3"/>'],
  ['#f5913e,#9c2f1a', '<path d="M4 20L20 4"/><circle cx="6" cy="7" r="2"/><circle cx="11" cy="5" r="2"/><circle cx="18" cy="17" r="2"/><circle cx="13" cy="19" r="2"/>']
];
const shades = ['#b57cf5', '#6200ea', '#3700a8', '#7c3aed', '#4c1d95'];
const list = Object.values(models);
ring.innerHTML = list.map(([n, d], i) => `<button type="button" class="tile" style="background:${shades[i]}"><b>${n}</b><svg viewBox="0 0 24 24">${art[i][1]}</svg><span>${d}</span></button>`).join('');
const tiles = [...ring.children];
let order = [...tiles];
function stack() {
  order.forEach((card, p) => {
    card.style.top = (order.length - 1 - p) * 46 + 'px';
    card.style.width = 100 - p * 8 + '%';
    card.style.zIndex = order.length - p;
    card.classList.toggle('front', p === 0);
  });
}
tiles.forEach(card => card.onclick = () => {
  if (order[0] === card) order.push(order.shift());
  else order = [card, ...order.filter(c => c !== card)];
  stack();
});
stack();

const names = ['radius','texture','perimeter','area','smoothness','compactness','concavity','concave_points','symmetry','fractal_dimension'];
const groups = [
  ['Mean values', n => 'mean_' + n, [17.99,10.38,122.8,1001,0.1184,0.2776,0.3001,0.1471,0.2419,0.07871]],
  ['Standard error values', n => n + '_error', [1.095,0.9053,8.589,153.4,0.006399,0.04904,0.05373,0.01587,0.03003,0.006193]],
  ['Worst (largest) values', n => 'worst_' + n, [25.38,17.33,184.6,2019,0.1622,0.6656,0.7119,0.2654,0.4601,0.1189]]
];
const sampleData = {};
const label = id => id.split('_').map(w => w[0].toUpperCase() + w.slice(1)).join(' ');
fields.innerHTML = groups.map(([title, key, values]) => `<h3>${title}</h3><div class="grid">` +
  names.map((n, i) => {
    const id = key(n);
    sampleData[id] = values[i];
    return `<div><label for="${id}">${label(id)}</label><input type="number" step="any" id="${id}" name="${id}" placeholder="${values[i]}" required></div>`;
  }).join('') + '</div>').join('');

function fillSampleData() {
  for (const [id, v] of Object.entries(sampleData)) document.getElementById(id).value = v;
}
function clearForm() {
  predictionForm.reset();
  resultsSection.hidden = true;
}

predictionForm.addEventListener('submit', async e => {
  e.preventDefault();
  run.disabled = true;
  run.textContent = 'Processing...';
  try {
    const response = await fetch('/predict', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(Object.fromEntries(new FormData(predictionForm)))
    });
    const result = await response.json();
    if (result.success) displayResults(result.results);
    else alert('Error: ' + result.error);
  } catch (error) {
    alert('An error occurred: ' + error.message);
  } finally {
    run.disabled = false;
    run.textContent = 'Run prediction';
  }
});

function displayResults(results) {
  const cards = Object.entries(results).map(([key, r]) => {
    const name = models[key][0];
    if (r.prediction === 'Error') return `<div class="card"><h4>${name}</h4><p>This model could not make a prediction. Check the Flask terminal for the error.</p></div>`;
    const pct = (r.confidence * 100).toFixed(1);
    return `<div class="card"><h4>${name}</h4><p>Accuracy: ${r.accuracy}</p>
      <h3 class="${r.prediction}">${r.prediction}</h3><p>Confidence: ${pct}%</p>
      <div class="bar"><div style="width:${pct}%"></div></div></div>`;
  });
  resultsGrid.innerHTML = cards.join('') || '<p>No models are loaded. Check the models folder.</p>';
  resultsSection.hidden = false;
  resultsSection.scrollIntoView();
}

// Animated dotted waves and ribbon
const ctx = wave.getContext('2d');
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const bez = (p, t) => [0, 1].map(k => (1-t)**3*p[0][k] + 3*(1-t)**2*t*p[1][k] + 3*(1-t)*t*t*p[2][k] + t**3*p[3][k]);
const curves = [
  [[50,530],[150,390],[290,260],[285,130]],
  [[285,130],[285,0],[100,0],[115,140]],
  [[115,140],[125,270],[270,420],[355,550]]
];
const ribbon = [];
for (const p of curves) for (let i = 0; i < 1300; i++) {
  const t = Math.random(), a = bez(p, t), b = bez(p, t + 0.01);
  const len = Math.hypot(b[0]-a[0], b[1]-a[1]), off = (Math.random() - 0.5) * 80;
  ribbon.push([a[0] - (b[1]-a[1])/len*off, a[1] + (b[0]-a[0])/len*off, Math.random() * 7]);
}
let w, h;
function size() {
  w = wave.width = wave.clientWidth;
  h = wave.height = wave.clientHeight;
}
function dot(x, y, r, color) {
  ctx.fillStyle = color;
  ctx.fillRect(x, y, r, r);
}
function draw(ms) {
  const time = ms / 1000, small = w < 800;
  ctx.clearRect(0, 0, w, h);
  for (let row = 0; row < 24; row++) {
    for (let x = w * 0.2; x < w; x += 10) {
      const u = x / w, band = row < 12 ? 0 : 1;
      const y = h * (1.05 - 0.55*u) + Math.sin(u*9 + band*2.5 - time*0.8 + row*0.07) * h*0.11
              + (row % 12 - 6) * Math.sin(u*7 + time*0.5) * h*0.018;
      const glow = 0.6 + 0.4 * Math.sin(time*2 + x*0.05 + row);
      dot(x, y, 0.8 + u*2, `rgba(210,225,255,${(u - 0.15) * glow})`);
    }
  }
  const s = (small ? 250 : h * 0.68) / 600;
  const ox = small ? w/2 - 200*s : w * 0.7;
  const oy = (small ? h - 275 : h * 0.16) + Math.sin(time) * 8;
  for (const [x, y, phase] of ribbon) {
    const glow = 0.45 + 0.55 * Math.abs(Math.sin(time*1.5 + phase));
    dot(ox + x*s + Math.sin(time*2 + phase) * 1.5, oy + y*s, 2.2, `rgba(255,130,240,${glow})`);
  }
  if (!still) requestAnimationFrame(draw);
}
size();
requestAnimationFrame(draw);
addEventListener('resize', () => { size(); if (still) draw(0); });
</script>
</body>
</html>