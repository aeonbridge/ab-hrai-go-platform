/* HRAI-GO no Polis — v2. Sem rede: dados em data.js, Motion e three.js (r128) em vendor/. */
{
const D=window.HR||{Q:[],T:[],TD:[],E:[],S:[],ST:[],seats:[]};
const M=window.Motion||null;
const RM=matchMedia("(prefers-reduced-motion: reduce)").matches;
const esc=s=>String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const $=id=>document.getElementById(id);
const fmt=(v,d)=>Number(v).toLocaleString("pt-BR",{minimumFractionDigits:d||0,maximumFractionDigits:d||0});
const RC={T1:0,T2:1,T3:2,T5:4};
const lensTone={Especulativa:"iri",Investigativa:"",Produtiva:"civ",Interpretiva:"och",Subjetiva:"crm"};

/* ---------- conteúdo estático gerado ---------- */
const ring=[["Corpus","5 jurisdições"],["Grafo","ontologia comum"],["Resposta","QN1 · QN2 · QN3"],["Polis","contexto e tensões"],["Lentes e conselho","hipóteses de modelo"],["Decisão","humana, registrada"]];
$("nodes").innerHTML=ring.map(([t,s],i)=>{const a=-Math.PI/2+i*Math.PI/3,x=280+150*Math.cos(a),y=210+150*Math.sin(a);
 const tone=i===4?["#1C1535","#A78BFA","#C9B6FD"]:i===5?["#0A2320","#38C2B4","#8FE0D6"]:["#0C1525","#E8A33D","#EAF0F7"];
 return `<g class="nd"><rect x="${x-78}" y="${y-30}" width="156" height="60" rx="14" fill="${tone[0]}" stroke="${tone[1]}" stroke-width="1.5"/><text x="${x}" y="${y-4}" text-anchor="middle" fill="${tone[2]}" font-family="Bricolage Grotesque" font-weight="700" font-size="17">${esc(t)}</text><text x="${x}" y="${y+16}" text-anchor="middle" fill="#9DACBF" font-family="IBM Plex Mono" font-size="11.5">${esc(s)}</text></g>`}).join("");

const pipe=[["Semente","relatório da resposta inicial",""],["B0","síntese e 10 tensões",""],["B1 a B5","cadeia, território, entidades, sinais, pessoas",""],["Pacote por tensão","modo Atual: B0 + B3","och"],["Cinco lentes","31 perguntas em 4 rodadas, 27 especulativas","iri"],["Avaliação","0 respondentes, sem simulação","crm"]];
$("pipe").innerHTML=pipe.map(([t,s,c])=>`<div class="c ${c}"><h3>${esc(t)}</h3><p>${esc(s)}</p></div>`).join("");

const tb=[["B0","Qual é a situação e onde estão os conflitos?","Síntese e 10 tensões. Chegou às lentes."],["B1","Quem produz o quê, e para quem?","Cadeia de valor. Não chegou às lentes."],["B2","Onde a situação acontece no território?","0 localidades: bloco vazio."],["B3","Quais entidades pesam mais?","Mapa de saliência com 17 entidades. Chegou às lentes."],["B4","Que sinais de mudança afetam quem?","Não chegou às lentes."],["B5","Quem são as pessoas-chave?","Não chegou às lentes."]];
$("tb").innerHTML=tb.map(r=>`<tr>${r.map(x=>`<td>${esc(x)}</td>`).join("")}</tr>`).join("");

/* tensões: as 10, com as 4 rodadas destacadas */
const byR={};D.Q.forEach(q=>{(byR[q.r]=byR[q.r]||[]).push(q)});
$("tl").innerHTML=D.T.map((t,i)=>{const c="T"+(i+1),n=(byR[c]||[]).length,sp=(byR[c]||[]).filter(q=>q.l==="Especulativa").length;
 return `<button class="tn${n?" on":""}" type="button" aria-expanded="false"><span class="i">${c}</span><span class="t">${esc(t)}</span>${n?`<span class="tag ${n?"och":""}">${n} perguntas${sp<n?`, ${sp} esp.`:""}</span>`:`<span class="tag">sem rodada</span>`}<span class="dsc">${esc(D.TD[i]||"")}</span></button>`}).join("");
$("tl").addEventListener("click",e=>{const b=e.target.closest(".tn");if(!b)return;b.setAttribute("aria-expanded",b.getAttribute("aria-expanded")==="true"?"false":"true")});

/* mapa de saliência: órbita (mais perto do centro, mais saliente) e lista ordenada */
const CORES=["Formulação estratégica","Infraestrutura pública","Coordenação regulatória","Dados de interesse público","Dependência internacional"];
const TCOL={"Governo":"#38C2B4","Instituição":"#A78BFA","Empresa":"#E8A33D","Pessoa":"#FF7A59"};
const tcol=t=>TCOL[t]||"#9DACBF";
const EO=D.E.map((e,i)=>({...e,i})).sort((a,b)=>b.s-a.s);
const SMIN=Math.min(.75,Math.floor(Math.min(...EO.map(e=>e.s))*20)/20),R0=104,R1=282,CX=320,CY=320;
const rad=s=>R0+(1-s)/(1-SMIN)*(R1-R0);
{
 const rings=[];for(let v=.95;v>=SMIN-1e-9;v-=.05)rings.push(+v.toFixed(2));
 const step=(330/Math.max(EO.length,1))*Math.PI/180;
 const nodes=EO.map((e,j)=>{const a=-Math.PI/2+.25+j*step,r=rad(e.s),x=CX+r*Math.cos(a),y=CY+r*Math.sin(a),c=tcol(e.ty),intl=e.sc&&e.sc!=="Nacional";
  return `<g class="no" data-i="${e.i}" tabindex="0" role="button" aria-label="${esc((j+1)+". "+e.n+", saliência "+fmt(e.s,2))}"><circle class="h" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="24" stroke="${c}"${intl?' stroke-dasharray="3 3" style="opacity:1"':""}/><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="18.5" fill="${c}"/><text x="${x.toFixed(1)}" y="${y.toFixed(1)}">${j+1}</text></g>`}).join("");
 $("orbita").innerHTML=rings.map(v=>`<circle class="rg" cx="${CX}" cy="${CY}" r="${rad(v).toFixed(1)}"/><text class="rl" x="${CX+6}" y="${(CY-rad(v)-6).toFixed(1)}">${fmt(v,2)}</text>`).join("")+`<circle cx="${CX}" cy="${CY}" r="5" fill="#FF7A59"/>`+nodes;
}
$("sal").innerHTML=EO.map((e,j)=>`<button class="sb" type="button" role="listitem" data-i="${e.i}"><span class="n" style="background:${tcol(e.ty)}">${j+1}</span><span class="nm" title="${esc(e.n)}">${esc(e.n)}</span><span class="tr"><i style="width:${(e.s*100).toFixed(0)}%;background:${tcol(e.ty)}"></i></span><span class="v">${esc(fmt(e.s,2))}</span></button>`).join("");
$("salleg").innerHTML=Object.keys(TCOL).filter(t=>D.E.some(e=>e.ty===t)).map(t=>`<span><i style="background:${TCOL[t]}"></i>${esc(t)}</span>`).join("")+(D.E.some(e=>e.sc&&e.sc!=="Nacional")?`<span><i class="tr"></i>Alcance internacional</span>`:"");
const showEnt=i=>{const e=D.E[i];
 document.querySelectorAll(".sb").forEach(b=>b.classList.toggle("sel",+b.dataset.i===i));
 document.querySelectorAll("#orbita .no").forEach(n=>{n.classList.toggle("sel",+n.dataset.i===i);n.classList.toggle("dim",+n.dataset.i!==i)});
 $("salp").innerHTML=`<div class="k">${esc(e.ty)} · ${esc(e.sc)} · ${esc(CORES[e.k])}</div><h3>${esc(e.n)}</h3>${e.f?`<p class="muted" style="margin-bottom:calc(6*var(--u))">${esc(e.f)}</p>`:""}<p>${esc(e.ro)}</p>`};
$("sal").addEventListener("click",e=>{const b=e.target.closest(".sb");if(b)showEnt(+b.dataset.i)});
$("orbita").addEventListener("click",e=>{const n=e.target.closest(".no");if(n)showEnt(+n.dataset.i)});
$("orbita").addEventListener("keydown",e=>{const n=e.target.closest(".no");if(n&&(e.key==="Enter"||e.key===" ")){e.preventDefault();showEnt(+n.dataset.i)}});

const lg=[["Investigativa","O que se sabe?","1 pergunta"],["Especulativa","E se?","27 perguntas"],["Produtiva","E agora?","1 pergunta"],["Interpretiva","O que isso significa?","1 pergunta"],["Subjetiva","O que não está sendo dito?","1 pergunta"]];
$("lg").innerHTML=lg.map(([t,q,n])=>`<div class="c ${t==="Especulativa"?"iri":""}"><div class="k">${esc(t)}</div><p style="color:var(--t1);font-size:calc(18*var(--u))">${esc(q)}</p><p class="muted" style="margin-top:calc(8*var(--u))">${esc(n)}</p></div>`).join("");

const t2=[["Investigativa","Qual é a lacuna entre o orçamento declarado da ANPD e o apoio previsto no PBIA?","não verificado","crm"],["Especulativa","E se o ativo estratégico do PBIA for a capacidade de auditoria e supervisão, não a infraestrutura?","",""],["Produtiva","Que realocação entre PBIA e ANPD decidir em 12 meses, e com que indicador?","",""],["Interpretiva","A governança virou uma função residual do plano?","",""],["Subjetiva","O que o silêncio sobre a assimetria orçamentária diz?","",""]];
$("t2").innerHTML=t2.map(([l,q,tag,c])=>`<div class="row ${l==="Especulativa"?"iri":""}"><span class="l">${esc(l)}</span><p>${esc(q)}</p>${tag?`<span class="tag ${c}">${esc(tag)}</span>`:"<span></span>"}</div>`).join("");

$("dims").innerHTML=["Novidade","Rede","Acionabilidade","Tensão"].map(d=>`<div class="c"><div class="k">${esc(d)}</div><div class="num" style="font-size:calc(36*var(--u));color:#4E5F78">–</div><p class="muted">sem nota, 1 a 5</p></div>`).join("");

const eses=[["QN1","E se o ativo real da soberania for controlar contratos e manutenção da pilha, não ter a nuvem no país?"],["QN1","E se a matriz renovável atrair data centers sem deixar benefício no território?"],["QN3","E se o déficit de talentos virar a nova dependência externa, via consultorias estrangeiras?"],["QN3","E se o Cade virar o regulador de IA de facto antes de o SIA funcionar?"]];
$("eses").innerHTML=eses.map(([q,t])=>`<div class="row iri"><span class="l">${esc(q)}</span><p>${esc(t)}</p><span class="tag iri">hipótese</span></div>`).join("");

/* protocolo do conselho */
const RR=[["R1","Expectativas às cegas: cada assento diz o que um modelo nacional de governança precisa considerar, sem ver o modelo."],["R2","Revisão do modelo: o modelo é revelado e os achados saem em três lentes."],["R3","Exame cruzado: contestar, apoiar ou pedir evidência."],["R4","Revisão por evidência: manter, revisar ou retirar cada achado."],["R5","Propostas de mudança: incluir, modificar, remover ou manter partes do modelo."],["R6","Estresse de contexto: os achados resistem se o PL passar, se o orçamento for cortado?"],["R7","Minoria e auditoria: dissenso preservado, fundamentação e genericidade auditadas."]];
const CO=window.CO;
const PT=CO?CO.part:null;
$("rr").innerHTML=RR.map(([r,t],i)=>`<div class="rr" data-r="${i}"><b>${r}</b><p>${esc(t)}${PT?` <span class="tag ${PT[i][1]?"crm":"civ"}">${PT[i][0]} de ${PT[i][0]+PT[i][1]} responderam</span>`:""}</p></div>`).join("");
const LN={omission:["Omissão","QN3","crm"],excess:["Excesso","QN2","och"],advantage:["Vantagem","QN1","civ"]};
const CVN={extrapolatesSources:"extrapola as fontes",groundedInSources:"fundamentada",unsupported:"sem apoio"};
const brl=v=>"US$ "+v.toFixed(2).replace(".",",");
if(CO){const n=CO.counts;
 $("cons").innerHTML=[["Teses na R2",n.r2,`${CO.lens[0]} de omissão · ${CO.lens[1]} de excesso · ${CO.lens[2]} de vantagem`,""],["Contestações",n.ch,`e ${n.sup} apoios entre assentos`,"crm"],["Propostas consolidadas",n.prop,`${n.am} emendas na R5 · ${n.rev} teses revistas na R4`,"civ"],["Opiniões minoritárias",n.min,"preservada no relatório, sem resolução","iri"]]
  .map(([k,v,t,c])=>`<div class="c ${c}"><div class="k">${esc(k)}</div><div class="num" data-n="${v}">${v}</div><p class="muted">${esc(t)}</p></div>`).join("");
 $("parttb").innerHTML=`<thead><tr><th>Rodada</th><th>Chamados</th><th>Perdidos</th></tr></thead><tbody>${RR.map(([r,t],i)=>`<tr><td><b style="color:var(--t1)">${r}</b> ${esc(t.split(":")[0])}</td><td style="color:${PT[i][1]?"var(--crfg)":"var(--cfg)"}">${PT[i][0]+PT[i][1]}</td><td>${PT[i][1]||"–"}</td></tr>`).join("")}</tbody>`;
 const h=x=>x.slice(11,16);
 $("runmeta").textContent=`Execução ${CO.run.id}, de ${h(CO.run.start)} a ${h(CO.run.end)} UTC. Uma réplica, ${CO.run.models} modelos, ${CO.run.events} eventos com a cadeia de hashes íntegra. Custo registrado ${brl(CO.run.cost)}, com teto de US$ ${CO.run.cap}. O piloto do mesmo dia, com 45 turnos perdidos, não entra aqui.`;
 const LX={omission:"O que falta: contestação fora do digital onde o acesso é desigual, regra de compra pública de IA com saída de fornecedor e financiamento que sobreviva a 2028.",
  excess:"O que sobra: contar projeto de lei como cobertura vigente, tratar localização do servidor como soberania e implantar IA pública antes do canal de contestação.",
  advantage:"A vantagem é o gov.br como protocolo único da contestação, não como porta única. Contestados, dois assentos deixaram de tratar a matriz renovável, sozinha, como vantagem."};
 $("lensc").innerHTML=["omission","excess","advantage"].map((l,i)=>{const [nm,q,c]=LN[l];const ps=CO.props.filter(p=>p.l===l).sort((a,b)=>b.sup-a.sup||b.spv-a.spv).slice(0,4);
  return `<div class="c ${c}"><div class="k">${nm} · ${q} · ${CO.lens[i]} teses</div><p>${esc(LX[l])}</p><ul class="b" style="margin-top:calc(10*var(--u))">${ps.map(p=>`<li><b style="color:var(--t1)">${esc(p.id)}${p.gm?" · "+esc(p.gm):""}</b> ${esc(p.t)} <span class="muted">(${p.sup} assento${p.sup>1?"s":""}, ${p.spv} provedor${p.spv>1?"es":""})</span></li>`).join("")}</ul></div>`}).join("");
 $("proptb").innerHTML=`<thead><tr><th>Proposta</th><th>Lente</th><th>Componente</th><th>O que muda</th><th>Apoio</th><th>Crítico</th></tr></thead><tbody>${CO.props.map(p=>{const [nm,,c]=LN[p.l]||["–","",""];
  return `<tr><td><b style="color:var(--t1)">${esc(p.id)}</b></td><td><span class="tag ${c}">${esc(nm)}</span></td><td>${p.gm?esc(p.gm)+" · ":""}${p.ch==="add"?"incluir":"modificar"}${p.gt?`<br><span class="muted" style="font-size:calc(13*var(--u))">${esc(p.gt)}</span>`:""}</td><td style="color:var(--t1)">${esc(p.t)}${p.x?` <span class="tag crm">contestada</span>`:""}</td><td>${p.sup} · ${p.spv} prov.</td><td>${esc(CVN[p.cv]||"–")}</td></tr>`}).join("")}</tbody>`;
 const MN=CO.min[0],T1=MN&&CO.tens.find(t=>t.on===MN.id);
 $("dissc").innerHTML=`<div class="c crm"><div class="k">Lacunas na matriz de cobertura</div><p>Os assentos esperaram, às cegas, três temas que nenhum componente do modelo cobre:</p><ul class="b">${CO.gaps.map(g=>`<li>${esc(g)}</li>`).join("")}</ul><p class="muted" style="margin-top:calc(8*var(--u))">Cobertos só por componentes propostos ou inferidos: ${esc(CO.frag.join(", ").toLowerCase())}.</p></div>
 <div class="c iri"><div class="k">Minoria preservada · pesquisa</div><p>Ciência aberta em três camadas para modelos em português: corpora e pesos abertos, saúde em acesso controlado e repartição de benefícios da biodiversidade.</p>${T1?`<p class="muted" style="margin-top:calc(8*var(--u))">Contestação da infraestrutura: falta estimativa de capacidade, energia e custo; sem ela, disputa computação escassa com pequenas empresas e pesquisa regional.</p>`:""}</div>
 <div class="c civ"><div class="k">Estresse de contexto · R6</div><p>Os 20 assentos testaram um achado em 4 ramos: PL 2338 aprovado sem vigência, PL parado, corte do PBIA e novo governo. A maioria continua válida, com outra prioridade. Pelo menos três não passam inteiros, entre eles reservar parcela do PBIA para supervisão se o plano for cortado. Quatro vezes um assento disse não saber.</p><p class="muted" style="margin-top:calc(8*var(--u))">Um assento apontou que o ramo de corte do PBIA fala em corte a partir de 2027, mas altera só o financiamento pós-2028.</p></div>
 <div class="rows" style="grid-column:1/-1"><div class="k">${CO.tens.length===1?"Uma tensão continua aberta":CO.tens.length+" tensões continuam abertas"} · ${n.rev} teses foram revistas depois de contestadas</div>${CO.tens.map(t=>`<div class="row"><span class="l">${esc(t.id)}</span><p>${esc(t.a)}</p><span class="tag crm">${t.n} contestação${t.n>1?"ões":""}</span></div>`).join("")}</div>`;
 const PO=["openai","anthropic","xai","gemini"].filter(k=>CO.prov[k]);const PC0={anthropic:"#D97757",openai:"#EAF0F7",xai:"#7C8BA1",gemini:"#4C8DF6"},PN0={anthropic:"Anthropic",openai:"OpenAI",xai:"xAI",gemini:"Google"};
 $("provtb").innerHTML=`<thead><tr><th>Provedor</th><th>Chamadas</th><th>Custo</th><th>Turnos perdidos</th><th>Fundamentada</th><th>Autoapoio</th></tr></thead><tbody>${PO.map(k=>{const v=CO.prov[k];const pc=x=>x==null?"–":Math.round(x*100)+"%";
  return `<tr><td><i style="display:inline-block;width:calc(10*var(--u));height:calc(10*var(--u));border-radius:50%;background:${PC0[k]};margin-right:calc(8*var(--u))"></i><b style="color:var(--t1)">${esc(PN0[k])}</b></td><td>${v.calls}</td><td>${brl(v.cost)}</td><td>${v.fail}</td><td>${pc(v.grd)}</td><td>${pc(v.self)}</td></tr>`}).join("")}</tbody>`;
 const cv=n.crit,TC=Object.values(cv).reduce((a,b)=>a+b,0),EX=TC-cv.groundedInSources;
 $("confc").innerHTML=[["crm",`${EX} de ${TC} vão além das fontes`,"Auditoria do crítico, que também é modelo, sobre as afirmações a partir da R2. No piloto foram 63 de 96. As emendas extrapolam mais que as teses; a taxa de “fundamentada” vai de 45% na xAI a 14% no Google."],
  ["och","Autoapoio","xAI deu 5 de 9 apoios a si mesma e OpenAI, 3 de 7; ao acaso seria 1 em 4. E 27 das 39 contestações miraram assentos do Google. As amostras são pequenas."],
  ["","Uma réplica, mundo fictício","Frente ao piloto, 20 das 28 propostas reaparecem; é sinal fraco, com os mesmos modelos. Os números do pacote, como 140 fiscais, são inventados: a direção pode valer, a magnitude não."]]
  .map(([c,k,t])=>`<div class="c ${c}"><div class="k">${esc(k)}</div><p>${esc(t)}</p></div>`).join("");
}else $("cons").innerHTML=`<div class="c"><p class="muted">Os dados do conselho não carregaram.</p></div>`;

const lim=[["0 respondentes","As 31 perguntas são hipóteses geradas por modelo, sem avaliação de ninguém.","crm"],["Uma réplica","O conselho completou as sete rodadas uma vez só. Não dá para medir estabilidade, nem o efeito do contexto curado.","crm"],["Modo Completo indisponível","As lentes leram só a síntese e as entidades.",""],["0 localidades","O bloco de território ficou vazio.",""],["Fuga da tensão","T1, T3 e T5 geram quase os mesmos seis temas; em T5, só 1 de 7 perguntas trata de dados do SUS.",""],["Status pouco confiável","A tela marcou T1 como falha, mas a rodada terminou minutos depois com 7 perguntas.",""]];
$("lim").innerHTML=lim.map(([k,t,c])=>`<div class="c ${c}"><div class="k">${esc(k)}</div><p>${esc(t)}</p></div>`).join("");

/* ---------- apêndice A: índice + uma seção por rodada ---------- */
const order=["T1","T2","T3","T5"];
$("apxidx").innerHTML=order.map(c=>{const qs=byR[c]||[],i=RC[c];return `<a class="c" href="#apx-${c.toLowerCase()}" style="text-decoration:none"><div class="k">${c} · ${qs.length} perguntas</div><p style="color:var(--t1)">${esc(D.T[i]||"")}</p></a>`}).join("");
let after=$("apendice");
order.forEach((c,k)=>{const qs=byR[c]||[];const s=document.createElement("section");s.id="apx-"+c.toLowerCase();s.className="apx";
 s.innerHTML=`<div class="eb">Apêndice A.${k+1} · rodada ${c}</div><h2>${esc(D.T[RC[c]]||"")}</h2><div class="g ${qs.length>8?"g4":"g3"}">${qs.map(q=>`<button class="qc" type="button" data-q="${D.Q.indexOf(q)}"><span class="tag ${lensTone[q.l]||""}">${esc(q.l)}</span><b>${esc(q.t)}</b></button>`).join("")}</div>`;
 after.after(s);after=s});
const dlg=$("dlg");
document.addEventListener("click",e=>{const b=e.target.closest(".qc");if(!b)return;const q=D.Q[+b.dataset.q];if(!q)return;
 $("dlgk").textContent=`Rodada ${q.r} · lente ${q.l} · hipótese gerada por modelo`;$("dlgt").textContent=q.t;$("dlgq").textContent=q.q;$("dlgw").textContent=q.w||"—";$("dlgh").textContent=q.h||"—";
 if(dlg.showModal)dlg.showModal();else dlg.setAttribute("open","")});
dlg.addEventListener("click",e=>{if(e.target===dlg)dlg.close()});

/* ---------- rodapé e contador ---------- */
const S=[...document.querySelectorAll("section")],N=S.length,pad=n=>String(n).padStart(2,"0");
const ctx=new Set(["blocos","snapshot","tensoes","saliencia","lentes","rodada-t2","destaque","mapa","apendice","apx-t1","apx-t2","apx-t3","apx-t5"]);
const csl=new Set(["conselho-modelo","conselho","protocolo","resultado","especificidades"]);
S.forEach((s,i)=>{const f=document.createElement("div");f.className="foot";
 const src=ctx.has(s.id)?"Contexto Polis “Governança de IA no Brasil como estratégia de nação”, v1, capturado em 14/12/2026":csl.has(s.id)?"Cenário GOV-BR-001 e mundo “Brasil fictício”, repositório ab-hrai-go-platform":"";
 f.innerHTML=`<span class="m"><i></i>HRAI-GO</span><span class="src">${esc(src)}</span><span>${pad(i+1)} / ${pad(N)}</span>`;s.appendChild(f)});

/* ---------- navegação ---------- */
const cur=()=>{const y=innerHeight*.4;let k=0;S.forEach((s,i)=>{if(s.getBoundingClientRect().top<=y)k=i});return k};
const go=d=>{const k=Math.max(0,Math.min(N-1,cur()+d));S[k].scrollIntoView({behavior:RM?"auto":"smooth"})};
$("up").addEventListener("click",()=>go(-1));$("dn").addEventListener("click",()=>go(1));
addEventListener("keydown",e=>{if(dlg.open)return;const t=e.target;if(t&&(t.tagName==="INPUT"||t.tagName==="TEXTAREA"))return;
 if(["ArrowDown","ArrowRight","PageDown"].includes(e.key)||(e.key===" "&&!(t&&t.tagName==="BUTTON"))){e.preventDefault();go(1)}
 else if(["ArrowUp","ArrowLeft","PageUp"].includes(e.key)){e.preventDefault();go(-1)}
 else if(e.key==="Home"){e.preventDefault();S[0].scrollIntoView()}else if(e.key==="End"){e.preventDefault();S[N-1].scrollIntoView()}});

/* ---------- movimento (Motion), só quando disponível e sem redução de movimento ---------- */
const EASE=[0.22,1,0.36,1];
const countUp=el=>{const to=parseFloat(el.dataset.n),d=+(el.dataset.d||0);if(!M||RM||isNaN(to)){el.textContent=fmt(to,d);return}
 M.animate(0,to,{duration:1.3,ease:EASE,onUpdate:v=>{el.textContent=fmt(v,d)}})};
const canAnim=M&&!RM&&typeof IntersectionObserver!=="undefined"&&!matchMedia("print").matches;
if(canAnim){
 const parts=s=>[...s.children].filter(c=>!c.classList.contains("foot"));
 S.forEach(s=>parts(s).forEach(c=>{c.style.opacity="0";c.style.transform="translateY(18px)"}));
 const seen=new WeakSet();
 const io=new IntersectionObserver(es=>es.forEach(en=>{if(!en.isIntersecting||seen.has(en.target))return;seen.add(en.target);const s=en.target;
  try{
   M.animate(parts(s),{opacity:[0,1],y:[18,0]},{duration:.7,ease:EASE,delay:M.stagger(.08)});
   s.querySelectorAll("[data-n]").forEach(countUp);
   if(s.id==="saliencia")M.animate([...s.querySelectorAll(".sb .tr i")],{scaleX:[0,1]},{duration:.9,ease:EASE,delay:M.stagger(.04,{startDelay:.3})});
   if(s.id==="saliencia")M.animate([...s.querySelectorAll("#orbita .no")],{opacity:[0,1]},{duration:.5,delay:M.stagger(.05,{startDelay:.2})});
   if(s.id==="tensoes")M.animate([...s.querySelectorAll(".tn")],{opacity:[0,1],x:[-12,0]},{duration:.5,ease:EASE,delay:M.stagger(.05,{startDelay:.2})});
   if(s.id==="ciclo")M.animate([...s.querySelectorAll(".nd")],{opacity:[0,1]},{duration:.5,delay:M.stagger(.12,{startDelay:.2})});
   if(s.id==="mapa"||s.id==="rodada-t2")M.animate([...s.querySelectorAll(".row")],{opacity:[0,1],x:[24,0]},{duration:.55,ease:EASE,delay:M.stagger(.1,{startDelay:.25})});
  }catch(err){parts(s).forEach(c=>{c.style.opacity="";c.style.transform=""})}
  setTimeout(()=>parts(s).forEach(c=>{if(getComputedStyle(c).opacity==="0"){c.style.opacity="";c.style.transform=""}}),2600);
 }),{threshold:.2});
 S.forEach(s=>io.observe(s));
 addEventListener("beforeprint",()=>S.forEach(s=>parts(s).forEach(c=>{c.style.opacity="";c.style.transform=""})));
 /* faísca percorrendo o ciclo */
 const sp=$("spark");let a0=performance.now();
 const spin=t=>{const a=-Math.PI/2+((t-a0)/1000)*0.5;sp.setAttribute("cx",(280+150*Math.cos(a)).toFixed(1));sp.setAttribute("cy",(210+150*Math.sin(a)).toFixed(1));requestAnimationFrame(spin)};
 requestAnimationFrame(spin);
}else{$("spark").style.display="none"}

/* ---------- sala 3D do conselho (three.js r128) ---------- */
const STC={regulators:"#E8A33D",publicOperators:"#F5D49A",business:"#FF7A59",research:"#A78BFA",civilSociety:"#38C2B4",workers:"#5FA8FF",affectedGroups:"#FF6FAE",infrastructure:"#9DACBF"};
const PVC={anthropic:"#D97757",openai:"#EAF0F7",xai:"#7C8BA1",gemini:"#4C8DF6"};
const PVN={anthropic:"Anthropic",openai:"OpenAI",xai:"xAI",gemini:"Google"};
const PVK=["anthropic","gemini","openai","xai"];
/* conselho a partir da ontologia instanciada (ontologies/scse/conselho/GOV-BR-001.ttl) e da execução de 14/12 */
if(CO&&CO.onto&&$("cm")){
 const O=CO.onto.n,G=CO.gov||{},calls=CO.calls||[],ok=calls.filter(c=>c[8]).length,crit=Object.values(CO.counts.crit||{}).reduce((x,y)=>x+y,0);
 const mins=Math.round((Date.parse(CO.run.end)-Date.parse(CO.run.start))/60000),tok=calls.reduce((x,c)=>x+c[5]+c[6],0);
 const sq=(n,c)=>Array.from({length:n},()=>`<i style="background:${c}"></i>`).join("");
 const card=(k,n,h,body,ft,cls)=>`<div class="c ${cls||""}"><div class="k">${k}</div><div class="num">${n}</div><h3>${h}</h3>${body}<div class="ft">${ft}</div></div>`;
 $("cmtag").textContent="Execução real · "+new Date(CO.run.start).toLocaleDateString("pt-BR",{timeZone:"UTC"});
 $("cm").innerHTML=[
  card("01 · Cenário",fmt(O.ScenarioDefinition),"cenário instanciado: GOV-BR-001",
   `<div class="sq" aria-label="${O.PolicyTension} tensões, ${O.CoverageGap} lacunas, ${O.ScenarioBranch} ramos">${sq(O.PolicyTension,"#E8A33D")}${sq(O.CoverageGap,"#FF7A59")}${sq(O.ScenarioBranch,"#A78BFA")}</div><ul><li>${O.PolicyTension} tensões-semente (scse:PolicyTension)</li><li>${O.CoverageGap} lacunas de cobertura</li><li>${O.ScenarioBranch} ramos de cenário para a R6</li></ul>`,
   "scse:ScenarioDefinition · GOV-BR-001"),
  card("02 · Congelar","1","snapshot imutável do mundo e do modelo",
   `<ul><li>modelo ${esc(G.modelId||"")} v${esc(G.modelVersion||"")}</li><li>contexto ${esc(G.contextId||"")}</li><li>taxonomia ${esc(G.taxonomyId||"")} v${esc(G.taxonomyVersion||"")}</li><li>${G.blindFirstRound?"R1 às cegas: o modelo fica oculto":"R1 com o modelo à vista"}</li><li>contexto curado em ${CO.ctx.length} versões, por código</li></ul>`,
   "sha256 "+esc((CO.snap||"").slice(0,12))+"…"),
  card("03 · Conselho",fmt(O.CouncilSeat),"assentos em "+O.StakeholderStratum+" estratos",
   `<div class="ml">${D.S.map(s=>`<div><i style="background:${STC[s.id]||"#888"}"></i>${esc(s.l)}<span>${s.n}</span></div>`).join("")}</div>`,
   "scse:ShadowCouncil · scse:CouncilSeat"),
  card("04 · Modelos",fmt(CO.mdl.length),"modelos de "+new Set(CO.mdl.map(m=>m.pv)).size+" provedores, com o custo de cada um",
   `<div class="ml">${CO.mdl.map(m=>`<div><i style="background:${PVC[m.pv]||"#888"}"></i>${esc(m.m)}<span>US$ ${fmt(m.cost,2)}</span></div>`).join("")}</div>`,
   "via OpenRouter · cinco assentos por provedor"),
  card("05 · Execução",fmt(calls.length),"chamadas reais · "+(calls.length-ok)+" falhas",
   `<ul><li>${CO.rt.length} rodadas e a auditoria do crítico</li><li>${fmt(CO.ev.length)} eventos na sala</li><li>${fmt(crit)} revisões do crítico</li><li>${CO.counts.prop} propostas de mudança</li><li>${fmt(tok/1e6,2)} milhões de tokens</li></ul>`,
   "US$ "+fmt(CO.run.cost,2)+" de teto US$ "+fmt(CO.run.cap,0)+" · "+mins+" min","civ")
 ].join("");
 $("saltag").textContent=calls.length+" chamadas reais · US$ "+fmt(CO.run.cost,2);
}
const stratum=id=>D.S.find(s=>s.id===id)||{};
$("strata").innerHTML=D.S.map(s=>`<button class="chip" type="button" data-s="${esc(s.id)}" aria-pressed="false"><i style="background:${STC[s.id]||"#888"}"></i>${esc(s.l)} · ${s.n}</button>`).join("");
let selectSeat=()=>{};
const seatCard=i=>{const t=D.seats[i];if(!t)return;const s=stratum(t.st);
 const li=a=>(a||[]).map(x=>`<li>${esc(x)}</li>`).join("");
 $("seatp").innerHTML=`<div class="k" style="color:${STC[t.st]}">${esc(s.l)} · assento ${esc(t.id.split("-").pop())} de ${s.n}</div><h3>${esc(t.v)}</h3>
 <p class="muted">${esc(PVN[t.pv]||t.pv)} · ${esc(t.m)} · perfil ${t.t==="deep"?"profundo":"padrão"} · modelo usado em 14/12</p>${CO&&CO.seat[i]?`<div class="k2">Nesta execução</div><p style="font-size:calc(14.5*var(--u))">${CO.seat[i].n} afirmações depois da R1${CO.seat[i].f?` · ${CO.seat[i].f} turno${CO.seat[i].f>1?"s":""} perdido${CO.seat[i].f>1?"s":""} por crédito`:""}</p><ul class="b">${CO.seat[i].x.map(([r,l,t])=>`<li>${LN[l]?`<b style="color:var(--t1)">${LN[l][0]}</b> `:""}${esc(t)}</li>`).join("")}</ul>`:""}
 <div class="k2">Posições documentadas</div><ul class="b">${li(s.pos)}</ul>
 <div class="k2">Interesses</div><p style="font-size:calc(14.5*var(--u))">${esc((s.int||[]).join(", "))}</p>
 <div class="k2">Ponto cego</div><p style="font-size:calc(14.5*var(--u))">${esc((s.bs||[]).join("; "))}</p>
 <div class="k2">Conflito de interesse</div><p style="font-size:calc(14.5*var(--u))">${esc(s.coi)}</p>`;
 document.querySelectorAll("#strata .chip").forEach(c=>c.setAttribute("aria-pressed",c.dataset.s===t.st?"true":"false"));
 selectSeat(i)};
$("strata").addEventListener("click",e=>{const b=e.target.closest(".chip");if(!b)return;const i=D.seats.findIndex(x=>x.st===b.dataset.s);if(i>=0)seatCard(i)});

const host=$("sala"),msg=$("salamsg");
const T=window.THREE;
let room=null;
const glOK=(()=>{try{const c=document.createElement("canvas");return !!(window.WebGLRenderingContext&&(c.getContext("webgl")||c.getContext("experimental-webgl")))}catch(e){return false}})();
if(!T||!glOK){msg.textContent="A sala 3D precisa de WebGL, que este navegador não ofereceu. Os estratos ao lado continuam abrindo a carta de cada assento.";$("play").style.display="none"}
else{
 try{room=buildRoom()}catch(err){msg.textContent="Não consegui montar a sala 3D neste navegador. Os estratos ao lado continuam abrindo a carta de cada assento.";$("play").style.display="none"}
}

function buildRoom(){
 const col=h=>new T.Color(h);
 const renderer=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});
 renderer.setPixelRatio(Math.min(devicePixelRatio||1,2));
 host.insertBefore(renderer.domElement,host.firstChild);
 const scene=new T.Scene();scene.fog=new T.Fog(0x070C16,20,44);
 const cam=new T.PerspectiveCamera(42,1,.1,100);
 scene.add(new T.AmbientLight(0x8899bb,.6));
 const key=new T.PointLight(0xF0B556,1.5,34);key.position.set(0,7,0);scene.add(key);
 const dl=new T.DirectionalLight(0xffffff,.45);dl.position.set(6,10,4);scene.add(dl);
 const grid=new T.PolarGridHelper(9.5,16,8,64,0x1C2B45,0x142036);grid.position.y=-.01;scene.add(grid);
 const table=new T.Mesh(new T.CylinderGeometry(3.3,3.3,.32,72),new T.MeshStandardMaterial({color:0x0C1525,metalness:.35,roughness:.55}));table.position.y=.16;scene.add(table);
 const rim=new T.Mesh(new T.TorusGeometry(3.3,.05,8,120),new T.MeshBasicMaterial({color:0xE8A33D}));rim.rotation.x=Math.PI/2;rim.position.y=.33;scene.add(rim);
 const core=new T.Mesh(new T.IcosahedronGeometry(.62,0),new T.MeshStandardMaterial({color:0xE8A33D,emissive:0x5a3a08,metalness:.6,roughness:.3,flatShading:true}));core.position.y=1.15;scene.add(core);
 const coreW=new T.LineSegments(new T.EdgesGeometry(new T.IcosahedronGeometry(.8,0)),new T.LineBasicMaterial({color:0xF5D49A,transparent:true,opacity:.45}));coreW.position.copy(core.position);scene.add(coreW);
 /* três lentes sobre a mesa */
 const LENS=[["#FF7A59","Omissão"],["#E8A33D","Excesso"],["#38C2B4","Vantagem"]];
 const lensM=LENS.map(([c],i)=>{const a=i*Math.PI*2/3+Math.PI/6;const m=new T.Mesh(new T.BoxGeometry(.95,.07,.55),new T.MeshStandardMaterial({color:col(c),emissive:col(c),emissiveIntensity:.25}));m.position.set(Math.cos(a)*2.3,.37,Math.sin(a)*2.3);m.rotation.y=-a;scene.add(m);return m});
 /* assentos */
 const R=5.7,seats=[];
 D.seats.forEach((t,i)=>{const a=i/D.seats.length*Math.PI*2;const g=new T.Group();g.position.set(Math.cos(a)*R,0,Math.sin(a)*R);
  const h=t.t==="deep"?1.15:.85;
  const ped=new T.Mesh(new T.CylinderGeometry(.36,.46,h,28),new T.MeshStandardMaterial({color:col(STC[t.st]||"#888"),emissive:col(STC[t.st]||"#888"),emissiveIntensity:.12,metalness:.2,roughness:.5}));ped.position.y=h/2;ped.userData.i=i;g.add(ped);
  const head=new T.Mesh(new T.SphereGeometry(.24,20,14),new T.MeshStandardMaterial({color:0xEAF0F7,emissive:col(STC[t.st]||"#888"),emissiveIntensity:.35}));head.position.y=h+.3;head.userData.i=i;g.add(head);
  const pr=new T.Mesh(new T.TorusGeometry(.66,.045,8,48),new T.MeshBasicMaterial({color:col(PVC[t.pv]||"#888")}));pr.rotation.x=Math.PI/2;pr.position.y=.03;g.add(pr);
  const sel=new T.Mesh(new T.TorusGeometry(.85,.03,8,56),new T.MeshBasicMaterial({color:0xF0B556,transparent:true,opacity:0}));sel.rotation.x=Math.PI/2;sel.position.y=.04;g.add(sel);
  scene.add(g);seats.push({g,ped,head,sel,top:new T.Vector3(g.position.x,h+.3,g.position.z)})});
 /* lasers: um feixe por evento registrado na execução */
 const UP=new T.Vector3(0,1,0),C=core.position.clone();
 const add=c=>({color:col(c),transparent:true,opacity:0,blending:T.AdditiveBlending,depthWrite:false});
 const pg=new T.SphereGeometry(.09,10,8);
 const beams=[0,1].map(()=>{const m=new T.Mesh(new T.CylinderGeometry(.035,.035,1,10,1,true),new T.MeshBasicMaterial(add("#F0B556")));
  const k=new T.Mesh(new T.CylinderGeometry(.012,.012,1,8,1,true),new T.MeshBasicMaterial(add("#FFFFFF")));m.add(k);m.visible=false;scene.add(m);
  const ps=[0,1,2].map(()=>{const q=new T.Mesh(pg,new T.MeshBasicMaterial(add("#F0B556")));q.visible=false;scene.add(q);return q});
  return {m,k,ps,a:new T.Vector3(),b:new T.Vector3(),on:0,think:false}});
 const aim=(B,a,b,c)=>{B.a.copy(a);B.b.copy(b);const d=new T.Vector3().subVectors(b,a),L=d.length();B.m.position.copy(a).addScaledVector(d,.5);B.m.scale.set(1,L,1);B.m.quaternion.setFromUnitVectors(UP,d.normalize());B.m.material.color.set(col(c));B.ps.forEach(q=>q.material.color.set(col(c)));B.m.visible=true;B.ps.forEach(q=>q.visible=true)};
 const lensPos=lensM.map(m=>m.position.clone().setY(.5)),LC=LENS.map(l=>l[0]),N=seats.length;
 const sc=i=>STC[D.seats[i].st]||"#9DACBF";
 /* reprodução dos eventos reais da execução de 14/12/2026 */
 const EV=(window.CO&&window.CO.ev)||[];
 const critPos=new T.Vector3(0,3.5,0);
 const crit=new T.Mesh(new T.OctahedronGeometry(.22,0),new T.MeshBasicMaterial({color:0xEAF0F7,wireframe:true}));crit.position.copy(critPos);scene.add(crit);
 const KC={u:"#9DACBF",s:"#38C2B4",c:"#FF7A59",e:"#C9B6FD",r:"#F5D49A",w:"#F5D49A",b:"#FFB39F",m:"#FF6FAE",k:"#EAF0F7"};
 const KN={a:"tese",u:"incerteza declarada",s:"apoio",c:"contestação",e:"pedido de evidência",r:"revisão",w:"retirada",p:"emenda",b:"estresse de contexto",m:"opinião minoritária",k:"auditoria do crítico",f:"turno perdido"};
 const ptOf=x=>x===-1?C:(x===-2?critPos:(x<=-10?lensPos[-10-x]:(seats[x]?seats[x].top:C)));
 const glow=new Array(N).fill(0),fg=new Array(N).fill(0),lg=[0,0,0];let cg=0;
 const RED=new T.Color(0xFF3B2F),pedCol=seats.map(s=>s.ped.material.emissive.clone());
 const dur=k=>k==="k"?.12:(k==="f"?.22:(k==="a"?.2:.32));
 /* relógio da execução: as chamadas HTTP reais (início, fim, tokens, custo) ditam o ritmo; cada ação aparece quando
    a chamada do seu assento volta (campo 8 de CO.ev, gerado por scripts/build_apresentacao_conselho.py) */
 const CALLS=(window.CO&&window.CO.calls)||[],RT=(window.CO&&window.CO.rt)||[],T0=window.CO?Date.parse(window.CO.run.start):0;
 const TEND=CALLS.reduce((m,c)=>Math.max(m,c[1]),0),ORD=CALLS.map((_,i)=>i).sort((x,y)=>CALLS[x][1]-CALLS[y][1]);
 const EVT=EV.map((e,i)=>[e,i]).sort((x,y)=>(x[0][7]||0)-(y[0][7]||0)||x[1]-y[1]).map(x=>x[0]);
 const MX={tin:Math.max(1,...CALLS.map(c=>c[5])),tout:Math.max(1,...CALLS.map(c=>c[6])),lat:Math.max(1,...CALLS.map(c=>c[1]-c[0])),cost:Math.max(1e-6,...CALLS.map(c=>c[7]))};
 const SPEEDS=[15,30,60,120];let spi=1;
 let clk=0,ei=0,oi=0,rk=-1,cur=0,paused=false,shotT=0,queue=[],done=0,cost=0,tok=0,ended=false,endT=0,pvF=-1;
 const phaseAt=t=>{if(RT.length&&t>=RT[RT.length-1][1])return RT.length;for(let k=RT.length-1;k>=0;k--)if(t>=RT[k][0])return k;return 0};
 const PHN=k=>k<RR.length?RR[k][0]+" · "+RR[k][1].split(":")[0]:"Auditoria · o crítico confere a fundamentação dos achados";
 const hud=(e,i)=>{$("rnd").textContent=RR[e[0]][0]+" · "+RR[e[0]][1].split(":")[0]+" · "+KN[e[1]]+" · evento "+(i+1)+" de "+EV.length;$("evt").textContent=e[5]||""};
 const fire=e=>{const [r,k,a,b0,l]=e;
  if(k==="f"){beams.forEach(B=>B.think=false);if(a>=0)fg[a]=1;return}
  let b=b0;if(b===a&&k!=="b")b=-1;
  const color=KC[k]||(l>=0?LC[l]:(a>=0?sc(a):"#F0B556"));
  cur=1-cur;const B=beams[cur];aim(B,ptOf(a),ptOf(b),color);B.think=true;beams[1-cur].think=false;
  [a,b].forEach(x=>{if(x>=0)glow[x]=1;else if(x===-1)cg=1;else if(x<=-10)lg[-10-x]=1});if(l>=0)lg[l]=1};
 const stats=()=>{$("hT").textContent=new Date(T0+clk*1000).toISOString().slice(11,19);$("hN").innerHTML=done+"<small>/"+CALLS.length+"</small>";
  $("hC").textContent="US$ "+cost.toLocaleString("pt-BR",{minimumFractionDigits:2,maximumFractionDigits:2});$("hK").textContent=Math.round(tok/1000).toLocaleString("pt-BR")+" mil"};
 const bar=(l,v,m,txt,c)=>`<div class="cb"><span>${l}</span><span class="tr"><i style="width:${Math.max(3,Math.min(100,v/m*100)).toFixed(0)}%;background:${c}"></i></span><b>${txt}</b></div>`;
 const callCard=i=>{const c=CALLS[i];if(!c)return;const pv=PVK[c[2]]||"",t=c[3]>=0?D.seats[c[3]]:null,s=t?stratum(t.st):null;
  const acts=EV.filter(e=>e[7]===c[1]&&(c[3]>=0?(e[2]===c[3]||(e[1]==="b"&&e[3]===c[3])):e[1]==="k")).slice(0,3);
  $("callp").innerHTML=`<div class="k" style="color:${t?STC[t.st]:"var(--t2)"}">${esc(PHN(c[4]))}</div><h3>${t?esc(s.l)+" · assento "+esc(t.id.split("-").pop()):"Crítico independente"}</h3>
   <p class="muted" style="margin-bottom:calc(8*var(--u))"><i style="display:inline-block;width:calc(9*var(--u));height:calc(9*var(--u));border-radius:50%;background:${PVC[pv]||"#888"};margin-right:calc(6*var(--u))"></i>${esc(c[9])} · ${esc(PVN[pv]||pv)}</p>
   ${bar("Leu",c[5],MX.tin,fmt(c[5])+" tok","#A78BFA")}${bar("Escreveu",c[6],MX.tout,fmt(c[6])+" tok","#38C2B4")}${bar("Levou",c[1]-c[0],MX.lat,fmt(c[1]-c[0],0)+" s","#E8A33D")}${bar("Custou",c[7],MX.cost,"US$ "+c[7].toFixed(3).replace(".",","),"#FF7A59")}
   ${acts.length?`<ul>${acts.map(e=>`<li>${esc(e[5])}</li>`).join("")}</ul>`:""}`};
 const reset=()=>{clk=0;ei=0;oi=0;rk=-1;queue=[];done=0;cost=0;tok=0;ended=false;endT=0;shotT=0;beams.forEach(B=>B.think=false);stats()};
 const settle=()=>{while(oi<ORD.length&&CALLS[ORD[oi]][1]<=clk){const c=CALLS[ORD[oi]];done++;cost+=c[7];tok+=c[5]+c[6];if(c[3]>=0)glow[c[3]]=Math.max(glow[c[3]],.9);callCard(ORD[oi]);oi++}};
 const advance=dt=>{
  if(ended){endT+=dt;if(endT>8)reset();return}
  clk=Math.min(TEND,clk+dt*SPEEDS[spi]);
  const ph=phaseAt(clk);
  if(ph!==rk){if(ph>0&&ph<RR.length)sendRound(ph);rk=ph;$("rnd").textContent=PHN(ph);if(ph>=RR.length)$("evt").textContent="As sete rodadas terminaram. O crítico, um modelo de outro provedor, confere se cada achado se apoia nas fontes."}
  settle();
  while(ei<EVT.length&&(EVT[ei][7]||0)<=clk){queue.push(EVT[ei]);ei++}
  shotT-=dt;if(queue.length&&shotT<=0){if(queue.length>12)queue.splice(0,queue.length-12);const e=queue.shift();fire(e);$("evt").textContent=e[5]||"";shotT=.18}
  if(clk>=TEND&&!queue.length&&ei>=EVT.length){ended=true;endT=0;beams.forEach(B=>B.think=false);$("rnd").textContent="Fim da execução · "+CALLS.length+" chamadas · "+EV.length+" eventos · recomeça em instantes"}
  stats()};
 const toEnd=()=>{clk=TEND;settle();ei=EVT.length;queue=[];rk=RR.length;ended=true;endT=-30;beams.forEach(B=>B.think=false);stats();
  $("rnd").textContent="Fim da execução · "+CALLS.length+" chamadas · "+EV.length+" eventos";$("evt").textContent="Custo e tokens finais da execução de 14/12/2026."};
 /* feixes finos: uma chamada em curso por assento (e o crítico) */
 const live=seats.map(s=>{const m=new T.Mesh(new T.CylinderGeometry(.016,.016,1,6,1,true),new T.MeshBasicMaterial(add("#F0B556")));m.visible=false;scene.add(m);
  const p=new T.Mesh(pg,new T.MeshBasicMaterial(add("#FFFFFF")));p.scale.setScalar(.7);p.visible=false;scene.add(p);return {m,p}});
 const liveC={m:new T.Mesh(new T.CylinderGeometry(.016,.016,1,6,1,true),new T.MeshBasicMaterial(add("#EAF0F7"))),p:new T.Mesh(pg,new T.MeshBasicMaterial(add("#FFFFFF")))};
 liveC.m.visible=liveC.p.visible=false;scene.add(liveC.m);scene.add(liveC.p);
 const lbls=$("lbls"),lbEl=new Map(),tmpV=new T.Vector3();
 const liveStep=now=>{const on=new Map();let critOn=null;
  for(const c of CALLS){if(c[0]>clk)break;if(c[1]>clk&&!ended){if(c[3]>=0)on.set(c[3],c);else critOn=c}}
  const put=(L,from,to,c,f)=>{const d=new T.Vector3().subVectors(to,from),len=d.length();L.m.position.copy(from).addScaledVector(d,.5);L.m.scale.set(1,len,1);L.m.quaternion.setFromUnitVectors(UP,d.normalize());
   L.m.material.color.set(col(PVC[PVK[c[2]]]||"#F0B556"));L.m.material.opacity=.55;L.m.visible=true;L.p.visible=true;L.p.material.opacity=.95;L.p.position.lerpVectors(from,to,f)};
  live.forEach((L,k)=>{const c=on.get(k);const dim=pvF>=0&&c&&c[2]!==pvF;if(!c||dim){L.m.visible=L.p.visible=false;return}put(L,seats[k].top,C,c,((now/900)+k*.13)%1)});
  if(critOn)put(liveC,critPos,C,critOn,(now/700)%1);else liveC.m.visible=liveC.p.visible=false;
  /* rótulos: quem está com chamada em curso, e o assento escolhido */
  const want=new Set([...on.keys()].filter(k=>pvF<0||on.get(k)[2]===pvF));if(selected>=0)want.add(selected);
  const w=host.clientWidth,h=host.clientHeight;
  lbEl.forEach((el,k)=>{if(!want.has(k)){el.remove();lbEl.delete(k)}});
  want.forEach(k=>{let el=lbEl.get(k);const t=D.seats[k];
   if(!el){el=document.createElement("div");el.className="lb";lbls.appendChild(el);lbEl.set(k,el)}
   const c=on.get(k),n=CALLS.filter(x=>x[3]===k&&x[1]<=clk).length;
   el.innerHTML=`${esc(stratum(t.st).l)}<small>${c?esc(c[9])+" · ":""}${n} chamada${n===1?"":"s"}</small>`;el.classList.toggle("sel",k===selected);
   tmpV.copy(seats[k].top).setY(seats[k].top.y+.55).project(cam);el.style.left=((tmpV.x+1)/2*w).toFixed(0)+"px";el.style.top=((1-tmpV.y)/2*h).toFixed(0)+"px";el.style.display=tmpV.z<1?"":"none"})};
 /* provedores: destacar os assentos de um provedor */
 const pvBox=$("pvf");
 if(pvBox){pvBox.innerHTML=`<button type="button" data-p="-1" aria-pressed="true">Todos</button>`+PVK.map((p,k)=>{const n=CALLS.filter(c=>c[2]===k),cst=n.reduce((x,c)=>x+c[7],0);return `<button type="button" data-p="${k}" aria-pressed="false"><i style="background:${PVC[p]}"></i>${PVN[p]}<small>US$ ${fmt(cst,2)}</small></button>`}).join("");
  pvBox.addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;pvF=+b.dataset.p;pvBox.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",x===b?"true":"false"));
   seats.forEach((s,k)=>{const off=pvF>=0&&D.seats[k].pv!==PVK[pvF];[s.ped,s.head].forEach(o=>{o.material.transparent=true;o.material.opacity=off?.18:1})});if(!run)draw()})}
 /* envio entre rodadas: os assentos devolvem a rodada ao motor (ida) e o motor manda o contexto a quem fala na próxima (volta) */
 const FAN_IN=1.1,FAN_OUT=1.5,TO=(window.CO&&window.CO.to)||[],CX=(window.CO&&window.CO.ctx)||[];
 const fan=seats.map(()=>{const m=new T.Mesh(new T.CylinderGeometry(.022,.022,1,8,1,true),new T.MeshBasicMaterial(add("#F0B556")));
  const p=new T.Mesh(pg,new T.MeshBasicMaterial(add("#FFFFFF")));m.visible=p.visible=false;scene.add(m);scene.add(p);return {m,p}});
 let fanT=-1,fanFrom=[],fanTo=[],fanOut=false;
 const fanAim=(i,color)=>{const F=fan[i],d=new T.Vector3().subVectors(seats[i].top,C),L=d.length();F.m.position.copy(C).addScaledVector(d,.5);F.m.scale.set(1,L,1);F.m.quaternion.setFromUnitVectors(UP,d.normalize());F.m.material.color.set(col(color))};
 const everyone=seats.map((_,i)=>i);
 const sendText=r=>{const n=(TO[r]||everyone).length,x=CX.find(c=>c.r===r),who=n+(n===1?" assento":" assentos");
  if(r===0)return "O motor envia a pergunta do cenário a "+who+", sem mostrar o modelo.";
  if(r===1)return "O motor envia a "+who+" o modelo de governança e as expectativas agregadas da R1.";
  return x?"O motor envia a "+who+" o contexto curado v"+x.v+": "+x.k+" grupos de achados, "+(x.c?x.c+" contestações ("+x.a+" já respondidas)":"nenhuma contestação ainda")+(r===3||r===6?"; cada um vê só os próprios grupos":"")+". Hash "+x.h+".":"O motor envia a "+who+" o histórico completo dos achados."};
 const sendRound=r=>{fanFrom=r>0?(TO[r-1]||everyone):[];fanTo=TO[r]||everyone;fanT=fanFrom.length?0:FAN_IN;fanOut=false;beams.forEach(B=>B.think=false);
  $("rnd").textContent=(r>0?RR[r-1][0]+" para ":"")+RR[r][0]+" · envio entre rodadas";$("evt").textContent=sendText(r);return FAN_IN+FAN_OUT-fanT};
 const fanStep=dt=>{if(fanT<0)return;fanT+=dt;const out=fanT>=FAN_IN;
  if(out&&!fanOut){fanOut=true;cg=1}
  const ids=out?fanTo:fanFrom,t=out?(fanT-FAN_IN)/FAN_OUT:fanT/FAN_IN;
  fan.forEach((F,i)=>{const j=ids.indexOf(i);if(j<0||t>=1){F.m.visible=F.p.visible=false;return}
   const f=Math.max(0,Math.min(1,(t-.35*j/ids.length)/.65)),on=Math.sin(Math.PI*f);
   fanAim(i,out?"#F0B556":sc(i));F.m.visible=F.p.visible=on>.01;F.m.material.opacity=.75*on;F.p.material.opacity=on;
   F.p.position.lerpVectors(out?C:seats[i].top,out?seats[i].top:C,f);if(out&&f>.8&&f<1)glow[i]=Math.max(glow[i],.8)});
  if(fanT>=FAN_IN+FAN_OUT){fanT=-1;fan.forEach(F=>{F.m.visible=F.p.visible=false})}};
 /* câmera orbital com arraste */
 let az=.6,el=.62,r=19,auto=!RM,drag=null,moved=0,run=false,vis=false,last=performance.now(),playing=-1,selected=-1;
 const place=()=>{cam.position.set(Math.cos(az)*Math.cos(el)*r,Math.sin(el)*r,Math.sin(az)*Math.cos(el)*r);cam.lookAt(0,-.5,0)};
 const size=()=>{const w=host.clientWidth,h=host.clientHeight;if(!w||!h)return;renderer.setSize(w,h,false);cam.aspect=w/h;r=w<520?23:19;cam.updateProjectionMatrix();place();draw()};
 const ro=new ResizeObserver(size);ro.observe(host);
 const draw=()=>renderer.render(scene,cam);
 host.addEventListener("pointerdown",e=>{if(e.target.closest(".stage-bar"))return;drag={x:e.clientX,y:e.clientY,az,el};moved=0;host.style.cursor="grabbing"});
 addEventListener("pointermove",e=>{if(!drag)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;moved=Math.max(moved,Math.abs(dx)+Math.abs(dy));az=drag.az+dx*.006;el=Math.max(.2,Math.min(1.25,drag.el+dy*.004));auto=false;place();if(!run)draw()});
 addEventListener("pointercancel",()=>{drag=null;host.style.cursor=""});
 addEventListener("pointerup",e=>{if(!drag)return;host.style.cursor="";drag=null;if(moved>6)return;
  const rc=host.getBoundingClientRect();const p=new T.Vector2((e.clientX-rc.left)/rc.width*2-1,-((e.clientY-rc.top)/rc.height)*2+1);
  const ray=new T.Raycaster();ray.setFromCamera(p,cam);const hit=ray.intersectObjects(seats.flatMap(s=>[s.ped,s.head]))[0];if(hit)seatCard(hit.object.userData.i)});
 selectSeat=i=>{selected=i;seats.forEach((s,k)=>{s.sel.material.opacity=k===i?.95:(D.seats[k].st===D.seats[i].st?.35:0)});if(!run)draw()};
 const rows=[...document.querySelectorAll("#rr .rr")];
 const label=k=>RR[k][0]+" · "+RR[k][1].split(":")[0];
 const hl=k=>rows.forEach((rw,j)=>rw.classList.toggle("on",j===k));
 if(RM)$("play").addEventListener("click",()=>{playing=(playing+1)%RR.length;rk=playing;
   const i=EV.findIndex(e=>e[0]===rk&&e[1]!=="f");const B=beams[0];
   if(i>=0){const e=EV[i];let b=e[3];if(b===e[2])b=-1;aim(B,ptOf(e[2]),ptOf(b),KC[e[1]]||(e[4]>=0?LC[e[4]]:sc(Math.max(0,e[2]))));B.m.material.opacity=.7;B.k.material.opacity=.9;B.ps.forEach(q=>q.visible=false);hud(e,i)}
   else{B.m.visible=false;$("rnd").textContent=label(playing);$("evt").textContent="Nenhum assento respondeu nesta rodada."}
   fan.forEach((F,k)=>{F.p.visible=false;F.m.visible=(TO[rk]||everyone).includes(k);if(F.m.visible){fanAim(k,"#F0B556");F.m.material.opacity=.22}});
   $("evt").textContent=sendText(rk)+" "+$("evt").textContent;
   clk=RT[rk]?RT[rk][1]:TEND;oi=0;done=0;cost=0;tok=0;settle();stats();
   hl(playing);$("play").textContent="Próxima rodada";draw()});
 if(RM){$("spd").style.display="none";$("fim").style.display="none"}
 else{$("play").textContent="Pausar";$("play").addEventListener("click",()=>{if(ended){reset();paused=false}else paused=!paused;$("play").textContent=paused?"Retomar":"Pausar";if(!paused)start()});
  $("spd").addEventListener("click",()=>{spi=(spi+1)%SPEEDS.length;$("spd").textContent=SPEEDS[spi]+"×"});
  $("fim").addEventListener("click",()=>{toEnd();liveStep(performance.now());draw()})}
 const tick=now=>{if(!run)return;const dt=Math.min(.05,(now-last)/1000);last=now;
  if(auto&&!drag){az+=dt*.06;place()}
  core.rotation.y+=dt*.4;coreW.rotation.y-=dt*.25;core.rotation.x+=dt*.15;
  seats.forEach((s,k)=>{if(k===selected){s.head.position.y=(D.seats[k].t==="deep"?1.15:.85)+.3+Math.sin(now/300)*.05}});
  if(!paused){advance(dt);fanStep(dt)}
  liveStep(now);
  hl(rk);crit.rotation.y+=dt*.8;
  beams.forEach(B=>{B.on=B.think?Math.min(1,B.on+dt*6):B.on*Math.pow(.02,dt);B.m.material.opacity=.7*B.on;B.k.material.opacity=.9*B.on;if(B.on<.01&&!B.think)B.m.visible=false;
   B.ps.forEach((q,k)=>{const f=((now/350)+k/3)%1;q.position.lerpVectors(B.a,B.b,f);q.material.opacity=B.think?.95*B.on:0;q.visible=B.on>.01})});
  if(!paused){const dg=Math.pow(.15,dt);for(let k=0;k<N;k++){glow[k]*=dg;fg[k]*=dg}lg.forEach((v,j)=>lg[j]*=dg);cg*=dg}
  seats.forEach((s,k)=>{s.ped.material.emissive.copy(pedCol[k]).lerp(RED,fg[k]);s.ped.material.emissiveIntensity=.12+glow[k]*.6+fg[k]*.9;s.head.material.emissiveIntensity=.35+glow[k]*.9});
  lensM.forEach((m,j)=>{m.position.y=.37+lg[j]*.28;m.material.emissiveIntensity=.25+lg[j]*1.15});
  core.material.emissiveIntensity=1+cg*1.6;
  draw();requestAnimationFrame(tick)};
 const start=()=>{if(run||!vis||RM)return;run=true;last=performance.now();requestAnimationFrame(tick)};
 const stop=()=>{run=false};
 const sec=$("conselho");
 new IntersectionObserver(es=>{vis=es[0].isIntersecting;if(vis)start();else stop()},{threshold:.15}).observe(sec);
 document.addEventListener("visibilitychange",()=>{if(document.hidden)stop();else start()});
 msg.remove();size();
 if(RM)draw();
 return {draw};
}
}

/* Cada slide escolhe a própria escala (--u, 1px no desenho de 1440×810) para ocupar a tela sem transbordar:
   em telas grandes o texto cresce até o conteúdo preencher cerca de 80% da altura; abaixo de 900 px de largura fica o
   layout de celular. Slides mais altos que a tela (como as propostas) ficam na escala 1 e rolam. */
(()=>{
 const secs=()=>[...document.querySelectorAll("section")];
 const alto=s=>{let y0=1e9,y1=-1e9;for(const c of s.children){if(c.classList.contains("foot"))continue;const r=c.getBoundingClientRect();if(!r.height)continue;y0=Math.min(y0,r.top);y1=Math.max(y1,r.bottom)}return y1>y0?y1-y0:0};
 const ajustar=()=>{const W=innerWidth,H=innerHeight,S=secs();
  S.forEach(s=>s.style.removeProperty("--u"));
  if(W<=900)return;
  /* a coluna para de crescer em 92% da largura; depois disso só o texto cresce, e as linhas quebram mais */
  const teto=Math.min(2.4,H/810*1.9);
  S.forEach(s=>{let u=1;
   for(let k=0;k<5;k++){s.style.setProperty("--u",u+"px");const h=alto(s);if(!h)break;u=Math.max(.75,Math.min(teto,u*Math.pow(H*.72/h,k<2?1:.6)))}
   for(let k=0;k<4;k++){s.style.setProperty("--u",u+"px");const h=alto(s);if(!h||h<=H*.76||u<=.75)break;u=Math.max(.75,u*H*.72/h)}
   /* slide que não cabe nem na escala 1 vai rolar de qualquer jeito: escala pela largura, para não ficar miúdo */
   if(u<=.76){s.style.setProperty("--u",".75px");if(alto(s)>H*1.05)u=Math.max(1,Math.min(1.5,W/1600))}
   s.style.setProperty("--u",u.toFixed(3)+"px")});
  dispatchEvent(new Event("hraigo:escala"))};
 let t=0;const agenda=()=>{clearTimeout(t);t=setTimeout(ajustar,120)};
 (document.fonts&&document.fonts.ready?document.fonts.ready:Promise.resolve()).then(ajustar);
 addEventListener("resize",agenda);
 window.HRAIGO_AJUSTAR=ajustar;
})();
