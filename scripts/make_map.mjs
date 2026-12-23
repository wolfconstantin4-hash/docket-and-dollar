import fs from 'fs'; import {feature} from 'topojson-client'; import {geoPath} from 'd3-geo';
const t=JSON.parse(fs.readFileSync('node_modules/us-atlas/states-albers-10m.json'));
const fc=feature(t,t.objects.states); const p=geoPath().digits(1);
const out={}; for(const f of fc.features){out[f.properties.name]={d:p(f),c:p.centroid(f).map(v=>Math.round(v))}}
fs.writeFileSync('data/us_states_albers.json',JSON.stringify(out));
console.log(Object.keys(out).length, JSON.stringify(out).length);
