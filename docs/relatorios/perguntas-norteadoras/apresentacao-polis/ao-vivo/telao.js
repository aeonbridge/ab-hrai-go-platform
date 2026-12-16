/* Telão ao vivo. Só age quando a página vem do servidor da sala com a chave do apresentador;
   aberta como arquivo, a apresentação continua igual. Carrega antes de app.js para entrar na numeração. */
(()=>{"use strict";
if(!location.protocol.startsWith("http"))return;
const m=location.hash.match(/chave=([\w-]+)/);
try{if(m){sessionStorage.setItem("hraigo.chave",m[1]);history.replaceState(null,"",location.pathname)}}catch(e){}
let chave=m?m[1]:null;try{chave=chave||sessionStorage.getItem("hraigo.chave")}catch(e){}
if(!chave)return;
const $=i=>document.getElementById(i),esc=s=>String(s).replace(/[&<>"']/g,c=>"&#"+c.charCodeAt(0)+";");
const css=document.createElement("style");css.textContent=`
.av-qr{background:#fff;border-radius:calc(18*var(--u));padding:calc(18*var(--u));width:min(52vh,100%);margin:auto}.av-qr svg{display:block;width:100%;height:auto}
.av-url{font:500 clamp(calc(16*var(--u)),1.6vw,calc(24*var(--u)))/1.3 var(--mono);color:var(--ofg);overflow-wrap:anywhere}
.av-l{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.3fr);gap:calc(20*var(--u));align-items:center;padding:calc(10*var(--u)) 0;border-bottom:1px solid var(--sb)}.av-l b{font-size:clamp(calc(17*var(--u)),1.5vw,calc(21*var(--u)))}
.av-t{display:flex;height:calc(34*var(--u));border-radius:calc(8*var(--u));background:var(--sb);overflow:hidden;gap:calc(2*var(--u))}.av-t span{display:flex;align-items:center;justify-content:center;color:#070C16;font:700 calc(16*var(--u))/1 var(--sans);transition:flex-grow .5s;flex-basis:0;min-width:0;overflow:hidden}
.av-s{background:#38C2B4}.av-c{background:#FF7A59}.av-f{background:#A78BFA}.av-lg{display:flex;flex-wrap:wrap;gap:calc(20*var(--u));font-size:calc(16*var(--u));color:var(--t2)}.av-lg i{display:inline-block;width:calc(14*var(--u));height:calc(14*var(--u));border-radius:calc(4*var(--u));margin-right:calc(8*var(--u));vertical-align:-2px}
.av-p{position:fixed;top:calc(14*var(--u));right:max(2vw,calc(12*var(--u)));z-index:6;background:var(--obg);border:1px solid var(--br);color:var(--ofg);border-radius:calc(999*var(--u));padding:calc(8*var(--u)) calc(14*var(--u));font:500 calc(14*var(--u))/1 var(--mono)}.av-p.erro{background:var(--crbg);border-color:var(--crb);color:var(--crfg)}
@media (max-width:900px){.av-l{grid-template-columns:1fr}}@media (prefers-reduced-motion:reduce){.av-t span{transition:none}}`;
document.head.append(css);
const sec=(id,h,ref)=>{const s=document.createElement("section");s.id=id;s.innerHTML=h;$(ref).after(s)};
sec("entrar",`<div class="split"><div style="display:grid;gap:18px"><div class="eb">Sala ao vivo</div><h2>Entre pelo celular e conteste o que eu mostrar</h2><p class="lead">Sem cadastro e sem nome. Reaja às especificidades, abra as propostas do conselho e escreva o que falta.</p><div class="av-url" id="avurl"></div><div><span class="num" id="avn">0</span><p>aparelhos na sala</p></div></div><div class="av-qr" id="avqr" role="img" aria-label="QR code para entrar na sala"></div></div>`,"capa");
sec("sala-verifica",`<div class="eb">Sala ao vivo · a sua vez</div><h2>Estas três devem orientar o modelo brasileiro?</h2><div id="avk"></div><div class="av-lg"><span><i class="av-s"></i>Sustento</span><span><i class="av-c"></i>Contesto</span><span><i class="av-f"></i>Falta fonte</span><span id="avkn"></span></div><p class="muted" style="max-width:none">Reação da turma, um voto por aparelho. Não verifica a fonte, não é amostra da população e não substitui a decisão registrada.</p>`,"especificidades");
sec("sala-mesa",`<div class="eb">Sala ao vivo · a mesa</div><h2 id="avmh">O que a sala acrescentou</h2><div class="g g3" id="avm"></div><p class="muted">Textos da turma, anônimos e aprovados pela moderação.</p>`,"futuros");
const pill=document.createElement("div");pill.className="av-p";pill.setAttribute("role","status");pill.textContent="conectando";document.body.append(pill);
let itens=[],lentes={},v=-1,foco="";const LC={omissao:"crm",excesso:"och",vantagem:"civ"};
function pinta(s){$("avn").textContent=s.pessoas;
 const alvo=[...itens.filter(i=>i.g==="candidatas"),...itens.filter(i=>i.id==="E3")];
 $("avk").innerHTML=alvo.map(i=>{const n=s.votos[i.id]||[0,0,0];return `<div class="av-l"><div><b>${esc(i.t)}</b>${i.id==="E3"?'<div class="muted">Do grafo, contestada no conselho</div>':""}</div><div class="av-t">${n.map((x,k)=>x?`<span class="av-${"scf"[k]}" style="flex-grow:${x}">${x}</span>`:"").join("")}</div></div>`}).join("");
 $("avkn").textContent=`${s.votantes} de ${s.pessoas} aparelhos reagiram`;
 const ts=s.textos.map(t=>({...t,n:(s.votos[t.id]||[0,0,0])})).sort((a,b)=>b.n.reduce((x,y)=>x+y)-a.n.reduce((x,y)=>x+y)||b.id.localeCompare(a.id)).slice(0,6);
 const nm=id=>(itens.find(i=>i.id===id)||{}).t||"";
 $("avm").innerHTML=ts.length?ts.map(t=>`<div class="c ${LC[t.lente]}" style="overflow-wrap:anywhere"><div class="k">${esc(lentes[t.lente])}</div><p style="color:var(--t1)">${esc(t.texto)}</p><p class="muted" style="margin-top:8px">${esc(nm(t.item))} · ${t.n[0]} sustentam, ${t.n[1]} contestam, ${t.n[2]} pedem fonte</p></div>`).join(""):`<p>Nenhuma contribuição aprovada ainda.</p>`}
const H={"X-Chave":chave,"Content-Type":"application/json"};
async function ciclo(){try{
  const meio=innerHeight*.4;let f="capa";document.querySelectorAll("section").forEach(s=>{if(s.getBoundingClientRect().top<=meio)f=s.id});
  if(f!==foco){const r=await fetch("/api/controle",{method:"POST",headers:H,body:JSON.stringify({foco:f})});if(r.status===403)throw new Error("chave inválida");foco=f}
  const r=await fetch("/api/estado",{signal:AbortSignal.timeout(6000)}),s=await r.json();pill.className="av-p";pill.textContent=s.pessoas+" na sala"+(s.pendentes?` · ${s.pendentes} p/ moderar`:"")+(s.aberta?"":" · pausada");if(s.v!==v){v=s.v;pinta(s)}
 }catch(e){pill.className="av-p erro";pill.textContent=e.message==="chave inválida"?"chave inválida":"sala sem conexão"}
 setTimeout(ciclo,1500)}
async function iniciar(){try{const j=await (await fetch("/api/itens")).json();itens=j.itens;lentes=j.lentes;$("avurl").textContent=j.url.replace(/^https?:\/\//,"");
  const q=qrcode(0,"M");q.addData(j.url);q.make();$("avqr").innerHTML=q.createSvgTag({cellSize:6,margin:0,scalable:true});ciclo()}catch(e){setTimeout(iniciar,2000)}}
iniciar()})();
