/* Simulado grátis: uma pergunta por vez, resposta na hora, botão para a próxima e resultado por assunto.
   Sem JavaScript, as perguntas aparecem todas na página. */
(() => {
  "use strict";
  const { $, $$, esc, simFor, couponActive, courseUrl, track } = window.RB;
  const raiz = $("main[data-simulado]");
  if (!raiz) return;
  const exame = raiz.dataset.simulado, questoes = $$(".sq", raiz), total = questoes.length;
  let feitas = 0, certas = 0;
  const placar = $(".sq-placar", raiz), lista = $(".sq-wrap", raiz);

  const mostrar = (i, rolar) => {
    questoes.forEach((q, j) => q.classList.toggle("atual", j === i));
    if (!rolar) return;
    const topo = lista.getBoundingClientRect().top + scrollY - 76;
    scrollTo({ top: topo, behavior: "instant" });
    const t = $("h2", questoes[i]); t.tabIndex = -1; t.focus({ preventScroll: true });
  };
  questoes.forEach((q, i) => {
    const b = document.createElement("button");
    b.type = "button"; b.className = "btn btn-primary btn-block sq-prox"; b.hidden = true;
    b.textContent = i === total - 1 ? "Ver meu resultado →" : "Próxima pergunta →";
    b.addEventListener("click", () => i === total - 1 ? resultado() : mostrar(i + 1, true));
    $(".sq-aviso", q).after(b);
  });
  lista.classList.add("um-por-vez");
  mostrar(0);

  const pintarPlacar = () => {
    $("#sqFeitas").textContent = feitas; $("#sqCertas").textContent = certas;
    $("#sqBarra").style.width = (feitas / total) * 100 + "%";
  };
  const resultado = () => {
    // Uma barra por área oficial da prova, como no relatório de notas da Microsoft
    const areas = [];
    questoes.forEach(q => {
      const a = areas[q.dataset.area] = areas[q.dataset.area] || { nome: q.dataset.nome, peso: q.dataset.peso, n: 0, ok: 0 };
      a.n++; if (q.dataset.acertou === "1") a.ok++;
    });
    const barras = areas.map(a => {
      const v = Math.round((a.ok / a.n) * 100);
      return `<li><p><span>${esc(a.nome)}</span><b>${v}%</b></p><div class="sq-barra" aria-hidden="true"><i style="width:${v}%"></i></div><small>Vale ${esc(a.peso)} da prova</small></li>`;
    }).join("");
    const pct = Math.round((certas / total) * 100), s = simFor(exame), ativo = s && couponActive(s);
    const gratis = ativo && /gr[aá]tis/i.test(s.cupom.preco || "");
    const frase = pct >= 80 ? "Muito bem! Agora treine com mais questões." : pct >= 60 ? "Está no caminho. Revise as áreas com a barra menor." : "Bom começo. Leia o guia e tente de novo.";
    // Só aparece quando o simulado já está cadastrado como disponível em dados.js
    const curso = s && s.cursos && s.cursos[0];
    const udemy = curso ? `<div class="sq-udemy"><h3>Próximo passo: simulado ${esc(s.codigo)} na Udemy</h3>
      <p>${curso.questoes ? `${curso.questoes} questões em português` : "Mais questões em português"}, com explicação.${gratis ? " O cupom deste link deixa o curso grátis enquanto houver vagas." : ativo ? " O link já leva o cupom de desconto." : ""}</p>
      <a class="btn btn-primary btn-block" href="${esc(courseUrl(s, curso))}" target="_blank" rel="noopener" data-go="${esc(s.id)}" data-curso="simulado-gratis">Ir para o simulado na Udemy ↗</a></div>` : "";
    const r = $("#sqResultado");
    r.innerHTML = `<h2>Resultado do simulado ${esc(exame.toUpperCase())}</h2>
      <p class="sq-nota"><b>${pct}%</b><span>Você acertou ${certas} de ${total}. ${pct >= 70 ? "Acima" : "Abaixo"} da meta do treino, que é 70%.</span></p>
      <p>${frase}</p>
      <h3>Desempenho por área de conhecimento</h3>
      <ul class="sq-areas">${barras}</ul>
      <div class="sq-escala" aria-hidden="true"><span>0%</span><span>50%</span><span>100%</span></div>
      ${udemy}
      <p class="muted small">Este resultado é só do treino. Na prova oficial, a nota vai de 1 a 1000 e a aprovação é com 700, que não é o mesmo que acertar 70%.</p>
      <div class="cta-row">
        <a class="btn btn-ghost" href="/certificacoes/${esc(exame)}/">Ler o guia da ${esc(exame.toUpperCase())}</a>
        <button type="button" class="btn btn-ghost" id="sqDeNovo">Refazer</button>
      </div>`;
    questoes.forEach(q => q.classList.remove("atual"));
    placar.hidden = true; r.hidden = false;
    $("#sqDeNovo").addEventListener("click", deNovo);
    scrollTo({ top: lista.getBoundingClientRect().top + scrollY - 90, behavior: "instant" });
    r.focus({ preventScroll: true });
    track("simulado_fim", { exame: exame.toUpperCase(), acertos: certas });
  };

  function deNovo() {
    feitas = certas = 0;
    questoes.forEach(q => {
      delete q.dataset.feita; delete q.dataset.acertou;
      $$(".sq-op", q).forEach(x => { x.classList.remove("ok", "erro"); x.removeAttribute("aria-disabled"); if (x.hasAttribute("aria-pressed")) x.setAttribute("aria-pressed", "false"); });
      partes(q).forEach(p => p.classList.remove("ok", "erro"));
      $$("select,input", q).forEach(x => { x.disabled = false; if (x.type === "radio") x.checked = false; else x.value = ""; });
      $$(".sq-vaga", q).forEach(v => esvaziar(q, v));
      $$(".sq-peca,.sq-vaga", q).forEach(x => x.removeAttribute("aria-disabled")); pegar(q, null);
      const c = $(".sq-conf", q); if (c) { c.hidden = false; c.disabled = true; }
      $(".sq-aviso", q).textContent = ""; $("details", q).open = false; $(".sq-prox", q).hidden = true;
      q.classList.remove("respondida");
    });
    $("#sqResultado").hidden = true; placar.hidden = false;
    pintarPlacar(); mostrar(0, true);
  }

  // Cada formato: lê a resposta (lista de índices, null = falta) e pinta as partes certas e erradas
  const certasDe = q => q.dataset.certa.split(",").map(Number);
  const marcadas = q => $$(".sq-op[aria-pressed=true]", q).map(b => +b.dataset.i);
  const partes = q => $$(".sq-parte", q);
  const lerParte = p => {
    const s = $("select", p), r = $("input:checked", p), v = $(".sq-vaga", p);
    const x = s ? s.value : v ? v.dataset.i : r && r.value;
    return x == null || x === "" ? null : +x;
  };
  const pronta = q => q.dataset.tipo === "multipla" ? marcadas(q).length === certasDe(q).length : partes(q).every(p => lerParte(p) !== null);
  const atualizar = q => { const c = $(".sq-conf", q); if (c) c.disabled = !pronta(q); };

  questoes.forEach(q => {
    if (q.dataset.tipo === "unica") return;
    const b = document.createElement("button");
    b.type = "button"; b.className = "btn btn-primary btn-block sq-conf"; b.disabled = true; b.textContent = "Conferir resposta";
    b.addEventListener("click", () => conferir(q));
    $(".sq-aviso", q).before(b);
    q.addEventListener("change", () => atualizar(q));
  });

  function fechar(q, ok, texto) {
    q.dataset.feita = "1";
    if (ok) { q.dataset.acertou = "1"; certas++; }
    $(".sq-aviso", q).textContent = texto;
    $("details", q).open = true;
    q.classList.add("respondida");
    $(".sq-prox", q).hidden = false;
    if (++feitas === 1) track("simulado_inicio", { exame: exame.toUpperCase() });
    pintarPlacar();
  }
  function conferir(q) {
    if (q.dataset.feita || !pronta(q)) return;
    const c = certasDe(q);
    let acertos, total;
    if (q.dataset.tipo === "multipla") {
      const m = marcadas(q);
      $$(".sq-op", q).forEach(x => {
        const i = +x.dataset.i; x.setAttribute("aria-disabled", "true");
        if (c.includes(i)) x.classList.add("ok"); else if (m.includes(i)) x.classList.add("erro");
      });
      acertos = m.filter(i => c.includes(i)).length; total = c.length;
    } else {
      const ps = partes(q); total = ps.length; acertos = 0;
      ps.forEach((p, k) => {
        const ok = lerParte(p) === c[k]; if (ok) acertos++;
        p.classList.add(ok ? "ok" : "erro");
        $$("select,input", p).forEach(x => x.disabled = true);
      });
      $$(".sq-peca,.sq-vaga", q).forEach(x => x.setAttribute("aria-disabled", "true"));
    }
    const b = $(".sq-conf", q), tinhaFoco = document.activeElement === b; b.hidden = true;
    fechar(q, acertos === total, acertos === total ? "✓ Você acertou." : `✗ Não foi dessa vez. Você acertou ${acertos} de ${total}.`);
    if (tinhaFoco) $(".sq-prox", q).focus({ preventScroll: true });
  }

  // Arrastar e soltar: mouse, dedo ou teclado. Cada peça só pode ficar em um lugar.
  const pegar = (q, peca) => $$(".sq-peca", q).forEach(x => x.setAttribute("aria-pressed", String(x === peca)));
  const pecaDe = (q, i) => $(`.sq-peca[data-i="${i}"]`, q);
  const esvaziar = (q, v) => {
    if (v.dataset.i == null) return;
    pecaDe(q, v.dataset.i).hidden = false;
    delete v.dataset.i; v.textContent = "Solte aqui"; v.classList.remove("cheia"); v.removeAttribute("aria-label");
  };
  const colocar = (q, v, peca) => {
    esvaziar(q, v);
    v.dataset.i = peca.dataset.i; v.textContent = peca.textContent; v.classList.add("cheia");
    v.setAttribute("aria-label", `${v.dataset.nome}: ${peca.textContent}. Toque para tirar.`);
    peca.hidden = true; pegar(q, null); atualizar(q);
  };
  const vagaEm = (q, x, y) => {
    const el = document.elementFromPoint(x, y), a = el && el.closest(".sq-alvo");
    return a && q.contains(a) ? $(".sq-vaga", a) : null;
  };
  let soltou = 0;
  raiz.addEventListener("pointerdown", (ev) => {
    const orig = ev.target.closest(".sq-peca,.sq-vaga.cheia"); if (!orig || ev.button) return;
    const q = orig.closest(".sq"); if (q.dataset.feita) return;
    const deVaga = orig.classList.contains("sq-vaga"), peca = deVaga ? pecaDe(q, orig.dataset.i) : orig;
    let fantasma = null, alvo = null;
    const mover = (m) => {
      if (m.pointerId !== ev.pointerId) return;
      if (!fantasma) {
        if (Math.hypot(m.clientX - ev.clientX, m.clientY - ev.clientY) < 7) return;
        fantasma = document.createElement("div"); fantasma.className = "sq-fantasma"; fantasma.textContent = peca.textContent;
        document.body.append(fantasma); orig.classList.add("saindo");
      }
      m.preventDefault();
      fantasma.style.transform = `translate(${m.clientX}px,${m.clientY}px) translate(-50%,-60%)`;
      if (m.clientY > innerHeight - 70) scrollBy({ top: 14, behavior: "instant" }); else if (m.clientY < 150) scrollBy({ top: -14, behavior: "instant" });
      const n = vagaEm(q, m.clientX, m.clientY);
      if (n !== alvo) { if (alvo) alvo.classList.remove("sobre"); if (n) n.classList.add("sobre"); alvo = n; }
    };
    const fim = (f) => {
      if (f.pointerId !== ev.pointerId) return;
      removeEventListener("pointermove", mover); removeEventListener("pointerup", fim); removeEventListener("pointercancel", fim);
      if (!fantasma) return;
      fantasma.remove(); orig.classList.remove("saindo"); if (alvo) alvo.classList.remove("sobre");
      if (f.type === "pointercancel") return;
      soltou = Date.now();               // o clique que vem depois de soltar não conta
      if (alvo === orig) return;
      if (deVaga) esvaziar(q, orig);
      if (alvo) colocar(q, alvo, peca); else atualizar(q);
    };
    addEventListener("pointermove", mover, { passive: false }); addEventListener("pointerup", fim); addEventListener("pointercancel", fim);
  });
  function cliqueArrastar(b, q) {
    if (Date.now() - soltou < 60) return;
    if (b.classList.contains("sq-peca")) return pegar(q, b.getAttribute("aria-pressed") === "true" ? null : b);
    const naMao = $(".sq-peca[aria-pressed=true]", q);
    if (naMao) colocar(q, b, naMao); else { esvaziar(q, b); atualizar(q); }
  }

  raiz.addEventListener("click", (e) => {
    const d = e.target.closest(".sq-peca,.sq-vaga");
    if (d) { const q = d.closest(".sq"); if (!q.dataset.feita) cliqueArrastar(d, q); return; }
    const b = e.target.closest(".sq-op"); if (!b) return;
    const q = b.closest(".sq"); if (q.dataset.feita) return;
    if (q.dataset.tipo === "multipla") {
      const on = b.getAttribute("aria-pressed") === "true", max = certasDe(q).length;
      if (!on && marcadas(q).length >= max) { $(".sq-aviso", q).textContent = `Escolha só ${max}. Desmarque uma para trocar.`; return; }
      b.setAttribute("aria-pressed", String(!on)); $(".sq-aviso", q).textContent = "";
      return atualizar(q);
    }
    const certa = +q.dataset.certa, escolha = +b.dataset.i;
    $$(".sq-op", q).forEach(x => {
      x.setAttribute("aria-disabled", "true");
      if (+x.dataset.i === certa) x.classList.add("ok"); else if (x === b) x.classList.add("erro");
    });
    fechar(q, escolha === certa, escolha === certa ? "✓ Você acertou." : `✗ Não foi dessa vez. A certa é a ${"ABCDE"[certa]}.`);
  });
  pintarPlacar();
})();
