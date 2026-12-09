// Run at repository root: node relations/api/v1/build-extended-corpus.mjs
import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {buildExtended} from './extended-corpus.mjs';
const pin="7908d9ac15019aa1bae91449492f8a2b38f78f59",repo="leesharks000/revelationfirst-com";
const specs={
  "pairs": {
    "path": "unfolding/notebook/work/philo/matt-philo-pairs.json",
    "blob": "b899512cbbde9afa428e7f316bdd26b8d0de0f11"
  },
  "matt1": {
    "path": "unfolding/notebook/work/dss/check.json",
    "blob": "dda887b0e00226e253f57a608e5319aafc275970"
  },
  "matt2": {
    "path": "unfolding/notebook/work/dss/check2.json",
    "blob": "88d11851b4f198da54f9da71427ad6f208a0cdd9"
  },
  "rev": {
    "path": "unfolding/notebook/work/dss/rev/rev_check.json",
    "blob": "fcfb8856c8204ab1201cfc92d2ee2762868d45dc"
  },
  "revCorr": {
    "path": "unfolding/notebook/work/dss/rev/rev_corrections.json",
    "blob": "49e6d3252b540c0aff8594fa5575c5bb8284af90"
  }
};
const blob=b=>createHash('sha1').update('blob '+b.length+String.fromCharCode(0)).update(b).digest('hex');
const get=(p,sha)=>{const b=execFileSync('git',['show',pin+':'+p],{maxBuffer:64*1024*1024});if(sha&&blob(b)!==sha)throw Error('blob mismatch '+p);return JSON.parse(b.toString('utf8'))};
const inputs=Object.fromEntries(Object.entries(specs).map(([k,s])=>[k,{...s,data:get(s.path,s.blob)}]));
const out=buildExtended(inputs,get('relations/api/v1/works.json',"66011e2143daf7f183f534afb0bae0f953822326"),get('relations/api/v1/text-catalog.json',"7e0274bcf8536fbaf9a55eae42d72b701a17e824"),pin,repo);
for(const [k,p] of [['lexical',"relations/api/v1/extended-lexical.json"],['dss',"relations/api/v1/extended-scrolls.json"]])fs.writeFileSync(p,JSON.stringify(out[k])+'\n');
console.log(out.lexical.counts,out.dss.counts);
