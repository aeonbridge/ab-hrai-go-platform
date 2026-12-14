/* Celular do participante. Texto de terceiros entra só por textContent. */
(()=>{"use strict";
const $=i=>document.getElementById(i),mem={};
const ls={get(k){try{return localStorage.getItem(k)}catch(e){return mem[k]||null}},set(k,v){mem[k]=v;try{localStorage.setItem(k,v)}catch(e){}}};
const el=(t,p={},...k)=>{const n=document.createElement(t);for(const a in p){if(a==="on")n.addEventListener("click",p[a]);else if(p[a]!=null)n.setAttribute(a,p[a])}n.append(...k.filter(x=>x!=null));return n};
let pid=ls.get("hraigo.polis.pid");
if(!/^[a-f0-9]{32}$/.test(pid||"")){pid=[...crypto.getRandomValues(new Uint8Array(16))].map(b=>b.toString(16).padStart(2,"0")).join("");ls.set("hraigo.polis.pid",pid)}
let meus={},kv="";
const R=[["sustento","Sustento"],["contesto","Contesto"],["fonte","Falta fonte"]];
const G={candidatas:"Três candidatas do conselho",especificidades:"Oito do grafo",perguntas:"Perguntas “E se?”",propostas:"Propostas do conselho"};
/* slide na tela -> grupo que faz sentido reagir */
const FOCO={qn1:"especificidades",qn2:"especificidades",qn3:"especificidades",tensoes:"perguntas",lentes:"perguntas","rodada-t2":"perguntas",destaque:"perguntas",mapa:"perguntas",propostas:"propostas",dissenso:"propostas",confianca:"propostas"};
let itens=[],st=null,grupo="candidatas",aba="agora",focoVisto=null;
const est=(t,erro)=>{$("est").textContent=t;$("est").className="est"+(erro?" erro":"")};
async function api(u,b){const c=new AbortController(),t=setTimeout(()=>c.abort(),9000);
 try{const r=await fetch(u,{signal:c.signal,...(b?{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({pid,...b})}:{})});
  const j=await r.json();if(!r.ok){const e=new Error(j.erro||"Não foi possível enviar.");e.srv=true;throw e}return j}finally{clearTimeout(t)}}
const tot=id=>(st&&st.votos[id])||[0,0,0];
async function votar(id,v){const antes=meus[id]||"",novo=antes===v?"":v;meus[id]=novo;pinta();
 try{await api("/api/voto",{item:id,v:novo});ls.set(kv,JSON.stringify(meus));ler()}
 catch(e){meus[id]=antes;pinta();est(e.srv?e.message:"Sem conexão. Seu voto não foi enviado; toque de novo.",true)}}
function cartao(id,t,d){return el("div",{class:"it","data-id":id},el("h2",{},t),d?el("p",{},d):null,
 el("div",{class:"rs",role:"group","aria-label":"Sua reação"},...R.map(([k,l])=>el("button",{type:"button",class:k,"data-v":k,on:()=>votar(id,k)},l,el("b",{})))))}
/* só troca números e estados: redesenhar a lista faria o toque se perder */
function pinta(){document.querySelectorAll(".it[data-id]").forEach(c=>{const id=c.dataset.id,n=tot(id),meu=meus[id]||"";
 c.querySelectorAll("button").forEach((b,i)=>{b.setAttribute("aria-pressed",String(b.dataset.v===meu));b.lastChild.textContent=meu?String(n[i]):"";b.disabled=!!st&&!st.aberta})})}
const cartoes=g=>itens.filter(i=>i.g===g).map(i=>cartao(i.id,i.t,i.d));
function agora(){const g=(st&&FOCO[st.foco])||"candidatas";if(g===focoVisto)return;focoVisto=g;
 $("agora").replaceChildren(el("h2",{},G[g]),el("p",{},g==="candidatas"?"O conselho sintético deu mais peso a estas três. Elas merecem orientar o modelo brasileiro?":"Na tela agora. Reaja ao que você lê; dá para mudar depois."),...cartoes(g));pinta()}
function explorar(){$("filtros").replaceChildren(...Object.entries(G).map(([k,l])=>el("button",{type:"button",class:"bt","aria-pressed":String(k===grupo),on:()=>{grupo=k;explorar()}},l)));$("lista").replaceChildren(...cartoes(grupo));pinta()}
let salaV="";
function sala(){const k=st.textos.map(t=>t.id).join();if(k===salaV&&$("sala").childNodes.length)return;salaV=k;const nome=id=>(itens.find(i=>i.id===id)||{}).t||"";
 $("sala").replaceChildren(el("h2",{},"O que a sala escreveu"),...(st.textos.length?st.textos.slice().reverse().map(t=>cartao(t.id,t.texto,(lentes[t.lente]||"")+" · "+nome(t.item))):[el("p",{},"Nada aprovado ainda. Escreva a primeira contribuição.")]));pinta()}
let lentes={};
async function ler(){try{const n=await api("/api/estado");const mudou=!st||n.v!==st.v;st=n;
  est(st.aberta?`${st.pessoas} ${st.pessoas===1?"aparelho":"aparelhos"} na sala`:"Participação pausada pelo apresentador");
  if(mudou){agora();sala();pinta()}}catch(e){est("Sem conexão com a sala. Tentando de novo…",true)}}
document.querySelector("nav").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;aba=b.dataset.a;
 document.querySelectorAll("nav button").forEach(x=>x.setAttribute("aria-selected",String(x===b)));["agora","explorar","escrever","sala"].forEach(i=>$(i).hidden=i!==aba);scrollTo(0,0)});
$("texto").addEventListener("input",()=>{$("conta").textContent=$("texto").value.length+" de 280"});
$("escrever").addEventListener("submit",async e=>{e.preventDefault();$("env").disabled=true;
 try{const r=await api("/api/texto",{lente:$("lente").value,item:$("ancora").value,texto:$("texto").value});$("texto").value="";$("conta").textContent="0 de 280";
  $("ret").textContent=r.estado==="aprovada"?"Enviado. Já está na aba Sala.":"Enviado. Aparece na aba Sala quando for aprovado.";ler()}
 catch(x){$("ret").textContent=x.srv?x.message:"Sem conexão. Seu texto continua aqui; tente de novo."}$("env").disabled=false});
async function iniciar(){try{const r=await api("/api/itens");itens=r.itens;lentes=r.lentes;kv="hraigo.polis.votos."+r.sala;try{meus=JSON.parse(ls.get(kv)||"{}")}catch(e){}await api("/api/entrar",{});
  const op=(v,t)=>el("option",{value:v},t);$("lente").replaceChildren(op("","Escolha"),...Object.entries(lentes).map(([k,v])=>op(k,v)));
  $("ancora").replaceChildren(op("","Escolha"),...itens.filter(i=>i.g==="candidatas"||i.g==="especificidades").map(i=>op(i.id,i.t)));
  explorar();await ler();(function ciclo(){setTimeout(async()=>{if(!document.hidden)await ler();ciclo()},2500+Math.random()*1000)})()}
 catch(e){est(e.srv?e.message:"Sem conexão com a sala. Tentando de novo…",true);setTimeout(iniciar,3000)}}
iniciar()})();
