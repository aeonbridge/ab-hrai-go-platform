/* HRAI-GO · cliente do banco do contêiner.
   O site foi escrito para o supabase-js e usa só: sessão anônima, select/eq/order/limit e upsert em `respostas`, e o canal
   postgres_changes. Este arquivo oferece exatamente essa parte, falando com /api do mesmo servidor (docker/server/hraigo_server.py),
   para o site rodar sem Supabase e sem mudar app.js nem sala-leitura.js. O servidor entrega este arquivo no lugar de
   vendor/supabase.js; no GitHub Pages continua valendo o supabase-js de verdade. */
(() => {
"use strict";
function createClient(url, _chave, opcoes) {
  const base = /^https?:\/\//.test(url || "") ? url.replace(/\/$/, "") : "";
  const guarda = (opcoes && opcoes.auth && opcoes.auth.storageKey) || "hraigo-auth";
  let sessao = null;
  try { sessao = JSON.parse(localStorage.getItem(guarda) || "null"); } catch (e) {}
  const salvar = s => { sessao = s; try { s ? localStorage.setItem(guarda, JSON.stringify(s)) : localStorage.removeItem(guarda); } catch (e) {} };

  const auth = {
    async getSession() { return { data: { session: sessao }, error: null }; },
    async signInAnonymously() {
      try {
        const r = await fetch(base + "/api/auth/anon", { method: "POST" });
        if (!r.ok) throw Object.assign(new Error("sessão anônima recusada (" + r.status + ")"), { status: r.status });
        const j = await r.json();
        salvar({ access_token: j.token, user: { id: j.pid } });
        return { data: { session: sessao, user: sessao.user }, error: null };
      } catch (error) { return { data: { session: null, user: null }, error }; }
    }
  };

  /* from("respostas").select(...).eq("sala", x).order("ts").limit(n)  e  .upsert(linha, {onConflict}) */
  class Consulta {
    constructor() { this.filtros = {}; this.n = 5000; }
    select() { this.op = "select"; return this; }
    eq(coluna, valor) { this.filtros[coluna] = valor; return this; }
    order() { return this; } /* o servidor já devolve por ts */
    limit(n) { this.n = n; return this; }
    upsert(linha) { this.op = "upsert"; this.linha = linha; return this; }
    then(ok, falha) { return this.executar().then(ok, falha); }
    async executar() {
      try {
        if (this.op === "upsert") {
          const r = await fetch(base + "/api/respostas", {
            method: "POST", headers: { "Content-Type": "application/json", Authorization: "Bearer " + (sessao ? sessao.access_token : "") },
            body: JSON.stringify({ sala: this.linha.sala, k: this.linha.k, v: this.linha.v, setor: this.linha.setor, ts: this.linha.ts })
          });
          if (!r.ok) { const j = await r.json().catch(() => ({})); throw Object.assign(new Error(j.erro || "falha " + r.status), { status: r.status }); }
          return { data: null, error: null };
        }
        const r = await fetch(base + "/api/respostas?sala=" + encodeURIComponent(this.filtros.sala || "") + "&limit=" + this.n);
        if (!r.ok) throw new Error("leitura falhou (" + r.status + ")");
        return { data: await r.json(), error: null };
      } catch (error) { return { data: null, error }; }
    }
  }

  /* channel(nome).on("postgres_changes", {filter: "sala=eq.X"}, cb).subscribe(estado => ...) sobre Server-Sent Events */
  function channel() {
    const ouvintes = []; let es = null;
    const ch = {
      on(_tipo, filtro, cb) { ouvintes.push({ filtro: (filtro && filtro.filter) || "", cb }); return ch; },
      subscribe(estado) {
        const m = /sala=eq\.(.+)$/.exec((ouvintes[0] || {}).filtro || ""); const sala = m && m[1];
        if (!sala) { estado && estado("CHANNEL_ERROR"); return ch; }
        let jaAbriu = false;
        const entregar = row => ouvintes.forEach(o => o.cb({ eventType: "UPSERT", new: row }));
        es = new EventSource(base + "/api/stream?sala=" + encodeURIComponent(sala));
        es.onopen = async () => {
          estado && estado("SUBSCRIBED");
          if (jaAbriu) { /* reconectou: relê a sala para recuperar o que passou enquanto estava fora */
            try { (await (await fetch(base + "/api/respostas?sala=" + encodeURIComponent(sala))).json()).forEach(entregar); } catch (e) {}
          }
          jaAbriu = true;
        };
        es.onmessage = e => { try { entregar(JSON.parse(e.data)); } catch (err) {} };
        es.onerror = () => { estado && estado("CHANNEL_ERROR"); }; /* o navegador reconecta sozinho */
        return ch;
      },
      unsubscribe() { es && es.close(); es = null; }
    };
    return ch;
  }

  return { auth, from: () => new Consulta(), channel, removeChannel: c => c && c.unsubscribe() };
}
window.supabase = { createClient };
})();
