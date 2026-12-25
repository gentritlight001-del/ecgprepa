// Fonds de carte de l'atlas : lit une vue sur l'entrée standard (JSON), écrit les tracés et les points projetés.
// Modules : npm i world-atlas topojson-client d3-geo dans le dossier donné en argument.
import fs from 'fs'; import { createRequire } from 'module';
const rq = createRequire(process.argv[2] + '/'), t = rq('topojson-client'), d3 = rq('d3-geo');
const F = n => { const W = rq(`world-atlas/countries-${n}.json`); return t.feature(W, W.objects.countries).features; };
const net = (d, m) => (d.match(/M[^M]+/g) || []).map(sub => {
  let q = []; const z = sub.endsWith('Z');
  for (const p of sub.replace('Z', '').slice(1).split('L').map(s => s.split(',').map(v => Math.round(+v)))) { const e = q[q.length - 1]; if (!e || e[0] !== p[0] || e[1] !== p[1]) q.push(p); }
  const X = q.map(p => p[0]), Y = q.map(p => p[1]);
  if (z && (Math.max(...X) - Math.min(...X)) * (Math.max(...Y) - Math.min(...Y)) < m) return '';
  if (q.length < 2) return '';
  return `M${q[0].join(' ')}l` + q.slice(1).map((p, i) => `${p[0] - q[i][0]} ${p[1] - q[i][1]}`).join(' ').replace(/ -/g, '-') + (z ? 'z' : ''); }).join('');
const out = JSON.parse(fs.readFileSync(0)).map(c => {
  const monde = c.vue === 'monde';
  const pr = monde ? d3.geoEquirectangular().rotate([-15, 0]).scale(238).translate([560, 330]).clipExtent([[-60, 0], [1240, 560]])
    : d3.geoMercator().scale(c.vue[0]).center(c.vue[1]).translate([280, 320]).clipExtent([[-8, -8], [568, 648]]);
  const g = d3.geoPath(pr).digits(1), o = { terre: '', pays: {}, grille: monde ? '' : net(g(d3.geoGraticule().step([10, 10])()) || '', 0), lieux: c.lieux.map(p => pr(p).map(Math.round)), noms: c.noms.map(p => pr(p).map(Math.round)) };
  const vus = new Set();
  for (const f of F(monde ? '110m' : '50m')) { const n = f.properties.name; if (n === 'Antarctica') continue; const d = net(g(f) || '', monde ? 4 : 9); vus.add(n); if (!d) continue; const k = Object.keys(c.pays).find(k => c.pays[k].includes(n)); if (k) o.pays[k] = (o.pays[k] || '') + d; else o.terre += d; }
  for (const k in c.pays) for (const n of c.pays[k]) if (!vus.has(n)) console.error('pays inconnu : ' + n);
  return o; });
console.log(JSON.stringify(out));
