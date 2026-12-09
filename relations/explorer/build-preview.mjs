import fs from 'node:fs';
import {staticModel} from './static-model.mjs';
import {MODEL} from './model.mjs';
const home=new URL('../../index.html',import.meta.url),html=fs.readFileSync(home,'utf8');
const start=html.indexOf('<a class="rf-graph-preview"'),a=html.indexOf('<svg',start),b=html.indexOf('</svg>',a)+6;
if(start<0||a<0||b<6)throw Error('Home graph preview not found');
fs.writeFileSync(home,html.slice(0,a)+staticModel()+html.slice(b));
fs.writeFileSync(new URL('./working-model.json',import.meta.url),JSON.stringify({schema:'RF-SPATIAL-MODEL/1',date:'2026-12-09',...MODEL},null,2)+'\n');
console.log('Home preview and machine model regenerated from the shared spatial model.');
