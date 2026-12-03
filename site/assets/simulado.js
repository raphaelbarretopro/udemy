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
    const porAssunto = {};
    questoes.forEach(q => {
      const a = porAssunto[q.dataset.assunto] = porAssunto[q.dataset.assunto] || { n: 0, ok: 0 };
      a.n++; if (q.dataset.acertou === "1") a.ok++;
    });
    const pct = Math.round((certas / total) * 100), s = simFor(exame), ativo = s && couponActive(s);
    const gratis = ativo && /gr[aá]tis/i.test(s.cupom.preco || "");
    const frase = pct >= 80 ? "Muito bem! Agora treine com mais questões." : pct >= 60 ? "Está no caminho. Revise os assuntos com menos acertos." : "Bom começo. Leia o guia e tente de novo.";
    const r = $("#sqResultado");
    r.innerHTML = `<h2>Você acertou ${certas} de ${total} (${pct}%)</h2><p>${frase}</p>
      <ul class="sq-assuntos">${Object.entries(porAssunto).map(([n, a]) => `<li><span>${esc(n)}</span><b>${a.ok} de ${a.n}</b></li>`).join("")}</ul>
      <p class="muted small">A porcentagem é só deste treino. A prova oficial usa uma nota de 1 a 1000.</p>
      <div class="cta-row">
        ${s ? `<a class="btn btn-primary" href="${esc(courseUrl(s, s.cursos[0]))}" target="_blank" rel="noopener" data-go="${esc(s.id)}" data-curso="simulado-gratis">${gratis ? "Fazer o simulado completo grátis" : "Fazer o simulado completo"} ↗</a>` : ""}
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
      $$(".sq-op", q).forEach(x => { x.classList.remove("ok", "erro"); x.removeAttribute("aria-disabled"); });
      $(".sq-aviso", q).textContent = ""; $("details", q).open = false; $(".sq-prox", q).hidden = true;
      q.classList.remove("respondida");
    });
    $("#sqResultado").hidden = true; placar.hidden = false;
    pintarPlacar(); mostrar(0, true);
  }

  raiz.addEventListener("click", (e) => {
    const b = e.target.closest(".sq-op"); if (!b) return;
    const q = b.closest(".sq"); if (q.dataset.feita) return;
    q.dataset.feita = "1";
    const certa = +q.dataset.certa, escolha = +b.dataset.i;
    if (escolha === certa) { q.dataset.acertou = "1"; certas++; }
    $$(".sq-op", q).forEach(x => {
      x.setAttribute("aria-disabled", "true");
      if (+x.dataset.i === certa) x.classList.add("ok"); else if (x === b) x.classList.add("erro");
    });
    $(".sq-aviso", q).textContent = escolha === certa ? "✓ Você acertou." : `✗ Não foi dessa vez. A certa é a ${"ABCD"[certa]}.`;
    $("details", q).open = true;
    q.classList.add("respondida");
    $(".sq-prox", q).hidden = false;
    if (++feitas === 1) track("simulado_inicio", { exame: exame.toUpperCase() });
    pintarPlacar();
  });
  pintarPlacar();
})();
