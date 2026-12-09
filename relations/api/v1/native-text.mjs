// Native raw text selection, with physical segment ordinals (not inferred book identity).
export function nativeTextSelection(rows,file,range) {
 if(!range||!['philo','josephus'].includes(file.seat))return null;
 let t=range.trim().replace(/[–—]/g,'-');
 if(/^line\s/i.test(t))return null;
 if(file.seat==='philo'){
  const sm=t.match(/^segment\s+(\d+)\s*:\s*(\d+)(?:\s*-\s*(\d+))?$/i);
  const m=sm||t.match(/^(?:§\s*|\S+_\S*\s+)?(\d+)(?:\s*-\s*(\d+))?$/);
  if(!m)return null;
  const a=+(sm?m[2]:m[1]),b=+(sm?m[3]||m[2]:m[2]||m[1]);if(a<1||b<a)throw Error('Invalid section range.');
  let prev=null,seg=0;const out=[];
  for(const r of rows){const k=r.ref.match(/\s(\d+)$/);if(!k)continue;const n=+k[1];if(prev===null||n<prev)seg++;prev=n;if((!sm||seg===+m[1])&&n>=a&&n<=b)out.push({...r,segment:seg})}
  return out;
 }
 const pre=file.file.split('/').at(-1).replace('.txt','');t=t.replace(/^(AJ|BJ|CA|Vita)\s+/,'');
 const life=pre==='Vita';const m=life?t.match(/^(\d+)(?:\s*-\s*(\d+))?$/):t.match(/^(\d+)\.(\d+)(?:\s*-\s*(?:(\d+)\.)?(\d+))?$/);
 if(!m)return null;const a=life?+m[1]:+m[1]*100000+ +m[2],b=life?+(m[2]||m[1]):+(m[3]||m[1])*100000+ +(m[4]||m[2]);if(a<1||b<a)throw Error('Invalid section range.');
 return rows.filter(r=>{if(!r.ref.startsWith(pre+' '))return false;const p=r.ref.slice(pre.length+1).match(life?/^(\d+)$/:/^(\d+)\.(\d+)$/);if(!p)return false;const n=life?+p[1]:+p[1]*100000+ +p[2];return n>=a&&n<=b});
}
