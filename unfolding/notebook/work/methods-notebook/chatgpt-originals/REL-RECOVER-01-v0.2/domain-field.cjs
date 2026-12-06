// REL-RECOVER-01 domain-field pilot. Development annotations; no validation or direction claim.
// node domain-field.cjs ord.json 69-Ga-morphgnt.txt 87-Re-morphgnt.txt
function run(ord,g,r){
const dictionary={
 authorization:"αποστολ αποστελλ πεμπ αγγελ δουλ διακον προφητ μαρτυρ εξουσι εντολ",
 transmission:"αποκαλυπτ αποκαλυψ ευαγγελ κηρυσσ διδασκ διδαχ ακου λαλ λεγ γραφ βιβλ λογ παραλαμβ παραδο",
 covenant:"νομ εντολ διαθηκ δικαι κρι κρισ παραβ παραπτω αμαρ",
 curse_blessing:"αναθεμα καταθεμα καταρα ευλογ μακαρι ουαι πληγ",
 descent_kinship:"πατηρ μητηρ υιος τεκν σπερμ αδελφ κληρονομ γενεα",
 birth:"ωδιν τικτ γεννα κοιλι γαστρ στερι μητρ",
 identity_mark:"σφραγ χαραγ στιγμα περιτομ ακροβυστ ονομα",
 freedom_bondage:"δουλ ελευθε δεσμ δεω αιχμαλω φυλακ κλει συγκλει",
 place:"πολι ιερουσαλημ σιων ναος οικ σκην",
 vertical:"ουραν ανω αναβαιν καταβαιν υψ",
 exile:"ερημ φευγ διωκ εκβαλλ βαλλ μετατιθ",
 time:"καιρ χρον ετος ενιαυτ ημερα μην ωρα ταχυ",
 life_death:"ζαω ζωη νεκρ θανατ αποκτειν σφαζ σταυρ",
 embodiment:"σωμα σαρκ αιμα πνευμ ψυχ",
 clothing:"ενδυ ιματ στολ γυμν λευκ πλυν",
 allegiance:"πιστ πιστευ προσκυν λατρευ ειδωλ",
 wealth:"πλουτ πτωχ χρημ θησαυρ",
 redemption:"αγορα εξαγορα =λυω λυτρ σωζ σωτηρ",
 agriculture:"καρπ ξυλ δενδρ θεριζ σπειρ δρεπαν αμπελ",
 burden:"βασταζ βαρ φορτι κοπ",
 group:"εθν λαος φυλ ισραηλ ιουδαι ελλην εκκλησι",
 conflict:"πολεμ μαχ διωκ εχθρ νικ πλαν απατ",
 new_creation:"καιν κτιζ κτισ ποιε",
 gender:"γυν ανηρ αρσην αρσεν θηλυ νυμφ",
 measurement:"μετρ κανον καλαμ ραβδ",
 correction:"μετανο παιδευ παιδαγω ελεγ ζηλ",
 vision:"ορα βλεπ οφθαλμ θεωρ δεικν",
 worship:"δοξ τιμ αμην ευχαρισ προσευχ",
 joy_love:"αγαπ χαιρ =χαρα =χαρισ ειρην"
};
const norm=s=>s.normalize("NFD").replace(/\p{M}/gu,"").toLowerCase().replace(/ς/g,"σ");
const D=Object.entries(dictionary).map(([k,v])=>[k,v.split(" ").map(norm)]);
const parse=s=>{let m=new Map;for(let l of s.trim().split("\n")){let a=l.split(/\s+/),ref=+a[0].slice(2,4)+":"+ +a[0].slice(4,6);if(!m.has(ref))m.set(ref,[]);if(/^(N-|V-|A-|D-)$/.test(a[1]))m.get(ref).push(a[6]);}return [...m].map(([ref,t])=>({ref,t:[...new Set(t)],c:+ref.split(":")[0]}))};
let G=parse(g),R=parse(r),ri=new Map(R.map((v,i)=>[v.ref,i]));let gold=JSON.parse(ord).places,L=G.map(v=>(gold[v.ref]?.R||[]).map(x=>ri.get(x)).filter(x=>x!==undefined));const features=t=>D.filter(([k,st])=>t.some(x=>st.some(y=>y.startsWith("=")?norm(x)===y.slice(1):norm(x).startsWith(y)))).map(x=>x[0]);
let A=G.map(v=>features(v.t)),B=R.map(v=>features(v.t));let n=G.length+R.length;const df=(arr)=>{let m=new Map;for(let a of arr)for(let x of a)m.set(x,(m.get(x)||0)+1);return m};let ld=df([...G,...R].map(x=>x.t)),dd=df([...A,...B]);const sim=(a,b,counts)=>{let w=x=>Math.log((n+1)/(1+(counts.get(x)||0)))**2;return a.filter(x=>b.includes(x)).reduce((s,x)=>s+w(x),0)/Math.sqrt(Math.max(1,a.reduce((s,x)=>s+w(x),0))*Math.max(1,b.reduce((s,x)=>s+w(x),0)))};
const win=(A,V,i,w)=>[...new Set(A.slice(Math.max(0,i-w),i+w+1).flatMap((a,k)=>V[Math.max(0,i-w)+k].c===V[i].c?a:[]))];let AW=A.map((_,i)=>win(A,G,i,2)),BW=B.map((_,i)=>win(B,R,i,3));
const pairs=a=>a.flatMap((x,i)=>a.slice(i+1).map(y=>[x,y].sort().join("+")));let AP=AW.map(pairs),BP=BW.map(pairs),pd=df([...AP,...BP]);
let results={},no=G.flatMap((v,i)=>L[i].filter(j=>!v.t.some(t=>R[j].t.includes(t))).map(j=>[i,j]));
let novel=[];for(let i=0;i<G.length;i++){if(!L[i].length)continue;let scores={lexical:[],domain:[],field:[],domain_field:[],combined:[]};for(let j=0;j<R.length;j++){let lex=sim(G[i].t,R[j].t,ld),dom=sim(A[i],B[j],dd),field=sim(AP[i],BP[j],pd),local=sim(AW[i],BW[j],dd);scores.lexical.push(lex);scores.domain.push(dom);scores.field.push(field);scores.domain_field.push(dom+.5*local+.5*field);scores.combined.push(lex+dom+.5*local+.5*field)}
for(let [name,s] of Object.entries(scores)){let ids=R.map((_,j)=>j).sort((a,b)=>s[b]-s[a]||a-b),ranks=L[i].map(j=>ids.indexOf(j)+1);(results[name]??=[]).push({g:G[i].ref,i,ranks,best:Math.min(...ranks),top:ids.slice(0,10).map(j=>({r:R[j].ref,score:s[j],direct:A[i].filter(x=>B[j].includes(x)),field:AW[i].filter(x=>BW[j].includes(x))}))});if(name==="domain_field")for(let j of ids.slice(0,3))if(!L[i].includes(j)&&!G[i].t.some(t=>R[j].t.includes(t)))novel.push({g:G[i].ref,r:R[j].ref,score:s[j],direct:A[i].filter(x=>B[j].includes(x)),field:AW[i].filter(x=>BW[j].includes(x))})}}
let out={dictionary,counts:{G:G.length,R:R.length,mapped:L.filter(x=>x.length).length,links:L.flat().length,noExact:no.length},coverage:{G:A.filter(x=>x.length).length,R:B.filter(x=>x.length).length},results:Object.fromEntries(Object.entries(results).map(([name,a])=>[name,{hit:[1,5,10,20,50].map(k=>a.filter(x=>x.best<=k).length),recall:[1,5,10,20,50].map(k=>a.reduce((s,x)=>s+x.ranks.filter(r=>r<=k).length,0)),zero:[5,10,20,50].map(k=>no.filter(([i,j])=>a.find(v=>v.i===i).ranks[L[i].indexOf(j)]<=k).length),mrr:a.reduce((s,x)=>s+1/x.best,0)/a.length}])),recoveries:results.domain_field.flatMap(x=>x.ranks.map((rank,k)=>({i:x.i,j:L[x.i][k],rank}))).filter(x=>x.rank<=20&&no.some(([i,j])=>i===x.i&&j===x.j)).map(x=>({g:G[x.i].ref,r:R[x.j].ref,rank:x.rank,domains:A[x.i].filter(y=>B[x.j].includes(y)),field:AW[x.i].filter(y=>BW[x.j].includes(y))})),novel:novel.sort((a,b)=>b.score-a.score).slice(0,25),perQuery:results};return out;
}
const fs=require('fs');console.log(JSON.stringify(run(...process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'))),null,2));
