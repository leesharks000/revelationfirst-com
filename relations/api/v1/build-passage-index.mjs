// Deterministic passage index builder. Run at repository root: node relations/api/v1/build-passage-index.mjs
import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
function build(manifest,aliases,works,sources,ubs,ubsBlob){
 const known=new Set(works.map(w=>w.id));
 const nt={MT:"Matthew",MATT:"Matthew",MR:"Mark",MK:"Mark",LU:"Luke",LK:"Luke",JOH:"John",JN:"John",JO:"John",REV:"Revelation",RE:"Revelation",GAL:"Galatians",GA:"Galatians",AC:"Acts",RO:"Romans","1CO":"1 Corinthians","2CO":"2 Corinthians",EPH:"Ephesians",PHP:"Philippians",COL:"Colossians",HEB:"Hebrews",JAS:"James","1JO":"1 John","2JO":"2 John","3JO":"3 John","1JN":"1 John","2JN":"2 John","3JN":"3 John","1PE":"1 Peter","2PE":"2 Peter","1TH":"1 Thessalonians","2TH":"2 Thessalonians","1TI":"1 Timothy","2TI":"2 Timothy",TIT:"Titus",PHM:"Philemon",JUD:"Jude"};
 const greek={"Βαρούχ":"Baruch","Βασιλειῶν_Αʹ":"1 Kingdoms","Βασιλειῶν_Βʹ":"2 Kingdoms","Βασιλειῶν_Γʹ":"3 Kingdoms","Βασιλειῶν_Δʹ":"4 Kingdoms","Γένεσις":"Genesis","Δανιήλ_(Theodotionis_versio)":"Daniel","Δανιήλ_(translatio_Graeca)":"Daniel","Δευτερονόμιον":"Deuteronomy","Ζαχαρίας":"Zechariah","Θρῆνοι":"Lamentations","Κριταί_(Cod._Alexandrinus)":"Judges","Λευϊτικόν":"Leviticus","Μακκαβαίων_Αʹ":"1 Maccabees","Μακκαβαίων_Βʹ":"2 Maccabees","Μακκαβαίων_Γʹ":"3 Maccabees","Μακκαβαίων_Δ΄":"4 Maccabees","Μαλαχίας":"Malachi","Μιχαίας":"Micah","Ναούμ":"Nahum","Παραλειπομένων_Αʹ":"1 Paralipomena","Παραλειπομένων_Βʹ":"2 Paralipomena","Παροιμίαι":"Proverbs","Σοφία_Σαλομῶντος":"Wisdom","Σοφονίας":"Zephaniah","Τωβίτ":"Tobit","Ψαλμοί":"Psalms","Ψαλμοὶ_Σαλομῶντος":"Psalms of Solomon","Ἀγγαῖος":"Haggai","Ἀμβακούμ":"Habakkuk","Ἀμώς":"Amos","Ἀριθμοί":"Numbers","Ἆσμα":"Song of Songs","Ἐκκλησιαστικός":"Sirach","Ἐσθήρ":"Esther","Ἔξοδος":"Exodus","Ἔσδρας_Βʹ":"2 Esdras","Ἠσαΐας":"Isaiah","Ἰεζεκιήλ":"Ezekiel","Ἰωήλ":"Joel","Ἰωνᾶς":"Jonah","Ἰώβ":"Job","Ἱερεμίας":"Jeremiah","Ὀβδιού":"Obadiah","Ὡσηέ":"Hosea","Ἔσδρας_Αʹ":"1 Esdras","Ῥούθ":"Ruth","Ἰουδίθ":"Judith","Ὠδαί":"Odes","Ἐπιστολὴ_Ἰερεμίου":"Epistle of Jeremiah"};
 const workId=w=>{if(typeof w!=="string")return null;w=w.trim();const k=w.replace(/^NT:/,"").replace(/\s+/g,"").toUpperCase();const canonical=nt[k]||(greek[w]?"LXX "+greek[w]:w);const id=aliases.rawToWork[canonical]||aliases.rawToWork[w]||"work:"+encodeURIComponent(canonical);return known.has(id)?id:null};
 const coord=(c,v)=>Number(c)*100000+Number(v);
 function spans(v,id){
   if(typeof v!=="string"&&typeof v!=="number")return null;let t=String(v).trim();
   if(id==="work:Thomas"){const m=t.match(/^(?:log(?:ion|ia)?\.?\s*)?(\d+)(?:\s*[-–—]\s*(\d+))?$/i);if(!m)return null;let a=+m[1],b=+(m[2]??a);return a<=b&&a>=0&&b<=114?{scheme:"logion",ranges:[[a,b]]}:null}
   t=t.replace(/^[A-Za-z0-9 ]+\s+(?=\d+:)/,"");
   const m=t.match(/^(\d+:\d+(?:\s*[-–—]\s*(?:\d+:)?\d+)?(?:\s*[,;]\s*(?:\d+:)?\d+(?:\s*[-–—]\s*(?:\d+:)?\d+)?)*)/);
   if(!m)return null;
   const suffix=t.slice(m[1].length).trim();if(suffix&&!/^[:(]/.test(suffix))return null;
   let ch=null,out=[];for(let q of m[1].split(/[,;]/)){q=q.trim();if(!q.includes(":")||/^\d+\s*[-–—]\s*\d+$/.test(q)){if(ch===null)return null;q=ch+":"+q}const k=q.match(/^(\d+):(\d+)(?:\s*[-–—]\s*(?:(\d+):)?(\d+))?$/);if(!k)return null;const a=coord(k[1],k[2]),b=coord(k[3]||k[1],k[4]||k[2]);if(a>b||+k[1]<1||+k[2]<1)return null;out.push([a,b]);ch=+(k[3]||k[1]);}
   return {scheme:"chapter-verse",ranges:out};
 }
 function rows(s,raw){if(s.format==="jsonl")return raw.split(/\r?\n/).flatMap((v,i)=>v.trim()?[[String(i+1),"line:"+String(i+1),JSON.parse(v)]]:[]);if(s.format==="john")return raw.split(/\r?\n/).flatMap((v,i)=>{const c=v.split("|").slice(1,-1).map(x=>x.trim());return c.length===7&&/^\d+$/.test(c[0])?[[c[0],"line:"+String(i+1),{john:c[2],revelation:c[1]}]]:[]});const j=JSON.parse(raw),a=s.format==="rows"?j.rows:j;return a.map((r,i)=>[String(i),(s.format==="rows"?"/rows":"")+"/"+i,r])}
 const result={schema:"RF-PASSAGE-INDEX/1",sourceCommit:manifest.sourceCommit,coordinateEncoding:"chapter*100000+verse; closed intervals; logion uses integer directly",standing:"source-record index, not unique relations, historical direction, edition alignment, or exhaustive coverage",sourceFiles:{},records:{},works:{},unresolvedWorks:{},counts:{}};
 function addRecord(id,source,pointer,participants){
   const unique=[...new Map(participants.map(p=>[JSON.stringify(p),p])).values()];
   result.records[id]=[source,pointer,unique];
   for(const p of unique){const [w,l,s,r,raw]=p;if(!w){const k=raw||"(missing)";result.unresolvedWorks[k]=(result.unresolvedWorks[k]||0)+1;continue}const x=result.works[w]??={addressed:[],unresolved:[]};if(r)x.addressed.push([id,s,r]);else x.unresolved.push(id)}
 }
 for(const [s,raw] of sources){
   result.sourceFiles[s.id]={path:s.path,blob:s.blob,kind:s.kind,commit:manifest.sourceCommit};
   const rr=rows(s,raw);if(rr.length!==s.count)throw Error(s.id+" count "+rr.length+" != "+s.count);result.counts[s.id]=rr.length;
   for(const [key,pointer,r] of rr){
     const p=[];
     const add=(w,l,raw=w)=>{if(typeof w!=="string"||!w.trim()||w==="—")return;const id=workId(w),a=spans(l,id);p.push([id,l??null,a?.scheme??null,a?.ranges??null,raw])};
     const ref=v=>{if(typeof v!=="string"||!v.trim()||v==="—")return;const a=v.match(/^(.*?)\s+(\d.*)$/u);if(a)add(a[1],a[2]);else add(v,null)};
     const lxx=v=>{if(typeof v!=="string"||!v.trim())return;const a=v.match(/^(.+?)\s+(\d+:\d+.*|prologue:.*)$/u);const label=a?.[1];const book=greek[label]||{"Wisdom":"Wisdom","Deuteronomy":"Deuteronomy","Tobit":"Tobit","Micah":"Micah","Genesis":"Genesis","Baruch":"Baruch","Job":"Job","Proverbs":"Proverbs","Jeremiah":"Jeremiah","Psalms":"Psalms","Exodus":"Exodus","Ezekiel":"Ezekiel","1 Esdras":"1 Esdras","1 Kingdoms":"1 Kingdoms","1 Maccabees":"1 Maccabees","1 Paralipomena":"1 Paralipomena","2 Esdras":"2 Esdras","2 Kingdoms":"2 Kingdoms","2 Maccabees":"2 Maccabees","2 Paralipomena":"2 Paralipomena","3 Kingdoms":"3 Kingdoms","3 Maccabees":"3 Maccabees","4 Kingdoms":"4 Kingdoms","4 Maccabees":"4 Maccabees","Amos":"Amos","Daniel":"Daniel","Ecclesiastes":"Ecclesiastes","Epistle of Jeremiah":"Epistle of Jeremiah","Esther":"Esther","Habakkuk":"Habakkuk","Haggai":"Haggai","Hosea":"Hosea","Isaiah":"Isaiah","Joel":"Joel","Jonah":"Jonah","Joshua":"Joshua","Judges":"Judges","Judith":"Judith","Lamentations":"Lamentations","Leviticus":"Leviticus","Malachi":"Malachi","Nahum":"Nahum","Numbers":"Numbers","Obadiah":"Obadiah","Odes":"Odes","Psalms of Solomon":"Psalms of Solomon","Ruth":"Ruth","Sirach":"Sirach","Song of Songs":"Song of Songs","Zechariah":"Zechariah","Zephaniah":"Zephaniah","Gen":"Genesis","Exod":"Exodus","Ex":"Exodus","Lev":"Leviticus","Num":"Numbers","Deut":"Deuteronomy","Josh":"Joshua","Judg":"Judges","Ps":"Psalms","Pss":"Psalms","Prov":"Proverbs","Eccl":"Ecclesiastes","Song":"Song of Songs","Isa":"Isaiah","Is":"Isaiah","Jer":"Jeremiah","Lam":"Lamentations","Ezek":"Ezekiel","Dan":"Daniel","Hos":"Hosea","Obad":"Obadiah","Mic":"Micah","Nah":"Nahum","Hab":"Habakkuk","Zeph":"Zephaniah","Hag":"Haggai","Hagg":"Haggai","Zech":"Zechariah","Mal":"Malachi","Wis":"Wisdom","Sir":"Sirach","Tob":"Tobit","Jdt":"Judith","Bar":"Baruch"}[label]||(label==="The_Old_Testament_in_Greek"?"Joshua":null);if(book)add("LXX "+book,a[2],label);else p.push([null,v,null,null,"LXX:"+String(label||v)])};
     if(s.id==="r1"||s.id==="r2"){for(const t of r.texts||[]){if(t==="Septuagint"||t==="LXX"){lxx(r.loci?.[t]);}else add(t,r.loci?.[t]);}}
     else if(s.id==="matthew"){add("Revelation",r.rev);add("Matthew",r.matt)}
     else if(s.id==="thomas"){add("Thomas",r.unit);for(const v of r.refs||[])ref(v)}
     else if(s.id==="galatians"){add("Galatians",r.locus);add(r.source,r.place)}
     else if(s.id==="john"){add("John",r.john);if(r.revelation!=="—")add("Revelation",r.revelation)}
     else if(s.id==="hologram"){ref(r.source);for(const t of r.targets||[])ref(t);for(const t of r.books||[])add(t,null)}
     else {const loc=r.nt_resolved||r.nt||(r.rev_resolved||r.rev_printed?"REV "+(r.rev_resolved||r.rev_printed):r.gal?"GAL "+r.gal:null);if(loc)ref(loc);if(r.lxx)lxx(r.lxx);else if(r.ot||r.ot_printed)p.push([null,r.ot||r.ot_printed,null,null,"unresolved OT reference"])}
     addRecord(s.id+":"+key,s.id,pointer,p);
   }
 }
 const groups=ubs.trim().split(/\r?\n/).map(JSON.parse);result.sourceFiles.ubs={path:"relations/external/ubs/groups.jsonl",blob:ubsBlob,kind:"received group",license:"CC BY-SA 4.0"};result.counts.ubs=groups.length;
 for(const [i,g] of groups.entries()){const pp=g.participants.map(p=>{const m=p.reference.match(/^(\S+)\s+(.*)$/),id=aliases.ubsToWork[m?.[1]]??null,a=spans(m?.[2],id);return [id,m?.[2]??p.reference,a?.scheme??null,a?.ranges??null,"UBS:"+String(m?.[1]||p.reference)]});addRecord(g.id,"ubs","line:"+(i+1),pp);}
 for(const x of Object.values(result.works)){x.unresolved=[...new Set(x.unresolved)];}
 return result;
}
const read=p=>JSON.parse(fs.readFileSync(p,'utf8'));
const m=read('relations/inventory/manifest.json'),a=read('relations/api/v1/aliases.json'),w=read('relations/api/v1/works.json');
const blob=b=>createHash('sha1').update('blob '+b.length+String.fromCharCode(0)).update(b).digest('hex');
const sources=m.sources.filter(s=>s.id!=='whole').map(s=>{const b=execFileSync('git',['show',m.sourceCommit+':'+s.path],{maxBuffer:64*1024*1024});if(blob(b)!==s.blob)throw Error('blob mismatch '+s.id);return [s,b.toString('utf8')]});
const u=fs.readFileSync('relations/external/ubs/groups.jsonl');const result=build(m,a,w,sources,u.toString('utf8'),blob(u));
const output='relations/api/v1/passage-index.json';fs.writeFileSync(output,JSON.stringify(result)+'\n');console.log(Object.keys(result.records).length+' source records; '+Object.keys(result.works).length+' indexed works');
