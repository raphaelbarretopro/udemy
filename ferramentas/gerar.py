# -*- coding: utf-8 -*-
"""
Gera as páginas de certificações Microsoft a partir de:
  ferramentas/conteudo_pt.py  (textos em português)
  ferramentas/base_learn.json (dados oficiais do Microsoft Learn: pesos, duração, idiomas)

Saída (dentro de site/):
  assets/certificacoes.json          dados usados pelo quiz e pelo catálogo
  certificacoes/index.html           guia com todas as certificações
  certificacoes/<codigo>/index.html  página de cada certificação
  <codigo>/index.html                atalho curto (raphaelbarreto.com.br/az-104)
  sitemap.xml

Uso:  python ferramentas/gerar.py
"""
import json, os, re, subprocess, sys
from html import escape as e
from datetime import date

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(RAIZ, "site")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from conteudo_pt import C, TRILHAS
from conteudo_extra import EXTRA
from conteudo_extra2 import EXTRA2
from conteudo_extra3 import EXTRA3
EXTRA.update(EXTRA2)
EXTRA.update(EXTRA3)
from conteudo_extra4 import EXTRA4
from conteudo_extra5 import EXTRA5
EXTRA.update(EXTRA4)
EXTRA.update(EXTRA5)
from simulados_gratis import SIMULADOS_GRATIS
from simulados_formatos import FORMATOS
from simulado_pl900 import PL900
from simulado_ab900 import AB900
from simulado_dp900 import DP900
for _c, _qs in SIMULADOS_GRATIS.items():
    SIMULADOS_GRATIS[_c] = [FORMATOS.get(_c, {}).get(_i, _q) for _i, _q in enumerate(_qs)]
SIMULADOS_GRATIS["PL-900"] = PL900
SIMULADOS_GRATIS["AB-900"] = AB900
SIMULADOS_GRATIS["DP-900"] = DP900
from artigos import ARTIGOS

BASE = json.load(open(os.path.join(RAIZ, "ferramentas", "base_learn.json"), encoding="utf-8"))
DOMINIO = "https://raphaelbarreto.com.br"
ATUALIZADO = "dezembro de 2026"
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
MESES_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
NIVEIS = ["Fundamentals", "Associate", "Expert", "Specialty", "Business"]
NIVEL_INFO = {
    "Fundamentals": ("Fundamentos", "Porta de entrada. Vocabulário, conceitos e casos de uso de um produto. Não exige experiência e não expira."),
    "Associate": ("Associado", "Ligada a uma função do dia a dia: administrar, desenvolver, analisar, implementar. Exige prática."),
    "Expert": ("Especialista", "Arquitetura e decisões de nível sênior. Normalmente exige uma certificação Associate antes."),
    "Specialty": ("Especialidade", "Foco em uma carga de trabalho específica, como SAP, Azure Virtual Desktop ou Cosmos DB."),
    "Business": ("Negócios", "Para profissionais de negócio e líderes: valor, adoção e uso responsável da IA. Não é técnica."),
}
ORDEM_NIVEL = {n: i for i, n in enumerate(NIVEIS)}

def data_br(iso):
    y, m, d = map(int, iso.split("-"))
    return f"{d:02d}/{m:02d}/{y}"

def data_en_br(txt):
    if not txt: return None
    m = re.match(r"([A-Za-z]+) (\d+), (\d{4})", txt)
    return f"{int(m.group(2))} de {MESES[MESES_EN.index(m.group(1))]} de {m.group(3)}" if m else None

def ponto_medio(peso):
    a, b = re.findall(r"\d+", peso)[:2]
    return (int(a) + int(b)) / 2

# ---------------------------------------------------------------- dados combinados
CERTS = []
for cod, c in C.items():
    b = BASE[cod]
    CERTS.append(dict(
        codigo=cod, id=cod.lower(), nomePt=c["nome_pt"], nome=b["nome"], trilha=c["trilha"], nivel=c["nivel"],
        status=c["status"], aposenta=c["aposenta"], resumo=c["resumo"], publico=c["publico"], prereq=c["prereq"],
        antes=c["antes"], depois=c["depois"], minutos=b["minutos"], ptbr=b["ptbr"],
        guiaAtualizado=data_en_br(b["guia_atualizado"]),
        dominios=[dict(nome=n, peso=p, topicos=t) for (n, t), p in zip(c["dominios"], b["pesos"])],
        learn=f"https://learn.microsoft.com/pt-br/credentials/certifications/{b['slug']}/",
        exame=f"https://learn.microsoft.com/pt-br/credentials/certifications/exams/{cod.lower()}/",
        guia=f"https://learn.microsoft.com/pt-br/credentials/certifications/resources/study-guides/{cod.lower()}",
        selo=b["selo"],
    ))
ANO = ATUALIZADO.split()[-1]

# Simulados já lançados e perfis do autor, lidos de site/assets/dados.js
_DADOS = open(os.path.join(SITE, "assets", "dados.js"), encoding="utf-8").read()
COM_SIMULADO = {m.group(1).upper() for m in re.finditer(r'id: "([a-z]{2}-\d{3})", trilha: "microsoft".*?status: "([a-z-]+)"', _DADOS, re.S) if m.group(2) == "disponivel"}
PERFIS = [u for u in re.findall(r'^\s*(?:instagram|linkedin|youtube|udemyPerfil): "(https?://[^"]+)"', _DADOS, re.M)]
PESSOA = {"@type": "Person", "@id": f"{DOMINIO}/#raphael", "name": "Raphael Barreto", "url": f"{DOMINIO}/sobre/",
          "image": f"{DOMINIO}/assets/raphael.webp", "jobTitle": "Microsoft Certified Educator",
          "description": "Profissional de TI há 21 anos, instrutor no SENAI-RJ (FIRJAN), Microsoft Certified Educator e AWS Academy Educator."}
if PERFIS: PESSOA["sameAs"] = PERFIS
SITE_LD = {"@type": "WebSite", "@id": f"{DOMINIO}/#site", "name": "Raphael Barreto · Simulados Microsoft", "url": f"{DOMINIO}/",
           "inLanguage": "pt-BR", "publisher": {"@id": f"{DOMINIO}/#raphael"}}

def ld_script(*nos):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": list(nos)}, ensure_ascii=False) + "</script>"

ORDEM_TRILHA = list(TRILHAS)
CERTS.sort(key=lambda c: (ORDEM_TRILHA.index(c["trilha"]), ORDEM_NIVEL[c["nivel"]], c["codigo"]))
POR = {c["codigo"]: c for c in CERTS}
# Encerradas pela Microsoft: a página continua no ar com o aviso, mas saem do catálogo, das rotas e das contagens
TODAS = CERTS
CERTS = [c for c in TODAS if c["status"] != "aposentada"]
ATIVAS = {c["codigo"] for c in CERTS}
for c in TODAS:
    c["depois"] = [x for x in c["depois"] if x in ATIVAS]
    c["antes"] = [x for x in c["antes"] if x in ATIVAS]

# ---------------------------------------------------------------- partes comuns
def head(titulo, desc, url, extra="", imagem="/assets/og/certificacoes.jpg"):
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{e(titulo)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <meta name="author" content="Raphael Barreto">
  <meta name="theme-color" content="#07080f">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{e(titulo)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{DOMINIO}{url}">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:image" content="{DOMINIO}{imagem}">
  <meta property="og:image:secure_url" content="{DOMINIO}{imagem}">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:alt" content="{e(titulo)}">
  <meta property="og:site_name" content="Raphael Barreto · Simulados Microsoft">
  <meta name="twitter:image" content="{DOMINIO}{imagem}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="canonical" href="{DOMINIO}{url}">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/style.css">
  <link rel="stylesheet" href="/assets/guia.css">
  <link rel="stylesheet" href="/assets/efeitos.css">
  <link rel="stylesheet" href="/assets/social.css">
  {extra}
</head>
<body>
  <div class="bg" aria-hidden="true"><div class="blob b1"></div><div class="blob b2"></div><div class="blob b3"></div><div class="grid"></div><canvas id="agentes"></canvas><div class="spot"></div></div>
  <div class="demo-bar" id="demoBar" hidden>Modo demonstração · os cupons exibidos são exemplos</div>
  <header class="topbar">
    <a class="brand" href="/" aria-label="Início"><span class="brand-mark">RB</span><span class="brand-name">Raphael Barreto</span></a>
    <nav class="topnav" aria-label="Seções">
      <a href="/">Simulados</a>
      <a href="/certificacoes/" class="nav-hot">Certificações <span class="nav-badge">{len(CERTS)}</span></a>
      <a href="/certificacoes/#quiz">Qual fazer?</a>
      <a href="/artigos/">Artigos</a>
    </nav>
    <a class="btn btn-sm btn-glow" href="#alerta">Receber cupons</a>
  </header>
"""

def lead_form(titulo, texto, codigo=None, opcoes=False):
    oculto = f'<input type="hidden" name="interesses" value="{e(codigo)}">' if codigo else ""
    seletor = ""
    if opcoes:
        ops = "".join(f'<option value="{c["codigo"]}">{c["codigo"]} · {e(c["nomePt"])}</option>' for c in CERTS)
        seletor = f'<label>Qual certificação você quer fazer?<select name="interesses"><option value="">Escolha uma certificação</option>{ops}</select></label>'
    return f"""
  <section class="section" id="alerta">
    <div class="lead-box glass reveal">
      <div class="lead-copy">
        <span class="eyebrow">Alerta de cupom</span>
        <h2>{titulo}</h2>
        <p>{texto}</p>
        <ul class="ticks"><li>Cupom de estreia para quem está na lista</li><li>Aviso no dia do lançamento</li><li>Sem spam. Sai quando quiser.</li></ul>
      </div>
      <form class="lead-form" data-lead novalidate>
        <label>Seu nome<input name="nome" autocomplete="given-name" required placeholder="Como posso te chamar?"></label>
        <label>WhatsApp ou e-mail<input name="contato" required placeholder="(21) 99999-9999 ou voce@email.com"></label>
        {seletor}{oculto}
        <label class="consent"><input type="checkbox" name="consent" required><span>Aceito receber cupons e novidades de Raphael Barreto. Veja a <a href="/privacidade/" target="_blank">política de privacidade</a>.</span></label>
        <input type="text" name="site" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn btn-primary btn-block" type="submit">Quero ser avisado</button>
        <p class="form-msg" role="status"></p>
      </form>
    </div>
  </section>"""

def rodape(scripts):
    s = "\n".join(f'  <script src="/assets/{x}"></script>' for x in ["dados.js", "comum.js", "efeitos.js"] + scripts)
    return f"""
  <footer class="footer">
    <div class="social" id="social"></div>
    <p>Conteúdo independente baseado no Microsoft Learn, atualizado em {ATUALIZADO}. Não afiliado à Microsoft.<br>Os selos exibidos são os selos oficiais das certificações e pertencem à Microsoft Corporation.<br>Nomes de exames, datas, idiomas e preços podem mudar: confirme no Microsoft Learn antes de agendar.</p>
    <p><a href="/certificacoes/">Certificações</a> · <a href="/artigos/">Artigos</a> · <a href="/sobre/">Sobre</a> · <a href="/privacidade/">Privacidade</a></p>
    <p>© <span id="ano"></span> Raphael Barreto</p>
  </footer>
  <div class="dock" id="dock"><a class="btn btn-primary btn-block" href="/certificacoes/#quiz">🎯 Descobrir minha certificação</a></div>
  <div class="toast" id="toast" role="status" aria-live="polite"></div>
{s}
</body>
</html>
"""

def badge_nivel(n): return f'<span class="lvl lvl-{n.lower()}">{n}</span>'

def badge_status(c):
    if c["status"] == "aposentando": return f'<span class="tag warn">Aposenta em {data_br(c["aposenta"])}</span>'
    if c["status"] == "aposentada": return f'<span class="tag warn">Encerrada em {data_br(c["aposenta"])}</span>'
    if c["status"] == "beta": return '<span class="tag soon">Beta</span>'
    return ""

def chip_pt(c):
    if c["ptbr"] is True: return '<span class="tag">🇧🇷 Prova em português</span>'
    if c["ptbr"] is False: return '<span class="tag muted-tag">Prova em inglês</span>'
    return ""

def card_cert(c):
    t = TRILHAS[c["trilha"]][0]
    dur = f'{c["minutos"]} min' if c["minutos"] else ""
    busca = " ".join([c["codigo"], c["nomePt"], c["nome"], t, c["nivel"], c["resumo"]]).lower()
    return f"""<div class="ccard-box"><a class="ccard {'aws' if False else ''}" href="/certificacoes/{c['id']}/" data-cert="{c['id']}" data-trilha="{c['trilha']}" data-nivel="{c['nivel']}" data-pt="{'1' if c['ptbr'] else '0'}" data-busca="{e(busca)}">
  <div class="ccard-top"><img class="selo-sm" src="{c['selo']}" alt="" loading="lazy" width="44" height="44"><span class="ccode">{c['codigo']}</span>{badge_nivel(c['nivel'])}</div>
  <h3>{e(c['nomePt'])}</h3>
  <p class="cname">{e(c['nome'])}</p>
  <div class="tags">{badge_status(c)}{'<span class="tag">⏱ ' + dur + '</span>' if dur else ''}{'<span class="tag">🇧🇷 PT-BR</span>' if c['ptbr'] else ''}<span class="sim-slot"></span></div>
</a><div class="ig ig-card" data-social="{c['id']}" data-nome="{e(c['nomePt'])}"></div></div>"""

def link_cert(cod):
    c = POR.get(cod)
    if not c: return f"<span>{e(cod)}</span>"
    return f'<a class="pchip" data-node="{c["codigo"]}" href="/certificacoes/{c["id"]}/"><b>{c["codigo"]}</b> {e(c["nomePt"])}</a>'

# ---------------------------------------------------------------- rotas por trilha
ROTAS = [
    ("azure", ["AZ-900"], ["AZ-104", "AZ-802"], ["AZ-305", "AZ-700", "AZ-140", "AZ-120"], "Operação e arquitetura de nuvem no Azure. Depois da AZ-104, escolha entre arquitetura, redes ou especialidades."),
    ("dev", ["AZ-900", "AI-901"], ["AI-200", "AZ-104"], ["AZ-401", "AZ-400"], "Desenvolvimento na nuvem e entrega contínua. A AZ-400 se aposenta em 01/02/2027; a AZ-401 está em beta."),
    ("ia", ["AI-901"], ["AI-103", "AI-300"], ["AI-500"], "Apps generativos, agentes, MLOps e sistemas multiagente."),
    ("dados", ["DP-900"], ["PL-300", "DP-300", "DP-700", "DP-750", "DP-420"], ["DP-600", "DP-800"], "Power BI, bancos de dados, Fabric, Databricks, Cosmos DB e IA no SQL."),
    ("seguranca", ["SC-900"], ["SC-200", "SC-300", "SC-401", "SC-500"], ["SC-100"], "Operações de segurança, identidade, proteção de dados e nuvem."),
    ("m365", ["AB-900"], ["MD-102", "MS-700", "AB-650"], ["MS-721"], "Dispositivos, Teams, Copilot e administração do locatário. A MS-102 foi encerrada pela Microsoft em 30/11/2026."),
    ("power", ["PL-900"], ["AB-410", "AB-620"], ["AB-400", "AB-100"], "Apps, automação, agentes no Copilot Studio e extensões com código."),
    ("dynamics", ["MB-800", "MB-230", "AB-210", "MB-310", "AB-330"], ["MB-820", "AB-250", "MB-500"], ["AB-100"], "ERP e CRM: comece pelo módulo com que você trabalha. A AB-100 aceita qualquer uma dessas Associate como pré-requisito."),
    ("negocios", ["AB-730"], ["AB-731"], ["AB-100"], "Uso, liderança e arquitetura de IA em negócios."),
]
# Conexões extras que não vêm de "antes/depois" (mesma plataforma ou pré-requisito oficial da AB-100)
LIGACOES_EXTRAS = {"dynamics": ["MB-310>MB-500", "AB-330>MB-500", "AB-210>AB-250", "MB-820>AB-100", "AB-250>AB-100", "MB-500>AB-100"]}

def arestas(tk, cols):
    """Liga cada certificação às da coluna seguinte quando uma é pré-requisito ou próximo passo da outra."""
    ed = []
    for i in range(len(cols) - 1):
        for b in cols[i + 1]:
            for a in cols[i]:
                if a in POR and b in POR and (b in POR[a]["depois"] or a in POR[b]["antes"]):
                    ed.append(f"{a}>{b}")
    for x in LIGACOES_EXTRAS.get(tk, []):
        if x not in ed: ed.append(x)
    return ";".join(ed)

ESCOLHA = [
    ("Começar em nuvem Microsoft", ["AZ-900"]), ("Começar em IA", ["AI-901"]), ("Começar em dados", ["DP-900"]),
    ("Começar em segurança", ["SC-900"]), ("Começar em Power Platform", ["PL-900"]), ("Começar em Microsoft 365 e Copilot", ["AB-900"]),
    ("Administrar o Azure", ["AZ-104"]), ("Arquitetar soluções no Azure", ["AZ-305"]), ("Desenvolver na nuvem com IA", ["AI-200"]),
    ("DevOps e entrega contínua", ["AZ-401", "AZ-400"]), ("Criar apps e agentes de IA", ["AI-103"]), ("Colocar modelos em produção (MLOps)", ["AI-300"]),
    ("Relatórios e dashboards", ["PL-300"]), ("Engenharia de dados", ["DP-700", "DP-750"]), ("Banco de dados SQL", ["DP-300", "DP-800"]),
    ("Operações de segurança (SOC)", ["SC-200"]), ("Identidade e acesso", ["SC-300"]), ("Proteção de dados e conformidade", ["SC-401"]),
    ("Segurança de nuvem e IA", ["SC-500"]), ("Dispositivos e Intune", ["MD-102"]), ("Microsoft Teams", ["MS-700", "MS-721"]),
    ("Agentes no Copilot Studio", ["AB-620"]), ("ERP Business Central", ["MB-800", "MB-820"]), ("CRM e vendas com IA", ["AB-210", "MB-230", "AB-250"]),
    ("Usar IA no trabalho (não técnico)", ["AB-730"]), ("Liderar a adoção de IA", ["AB-731"]),
]

# ---------------------------------------------------------------- página guia
def pagina_guia():
    total = len(CERTS)
    pt = sum(1 for c in CERTS if c["ptbr"])
    grupos = ""
    for tk, (tn, ic) in TRILHAS.items():
        cs = [c for c in CERTS if c["trilha"] == tk]
        grupos += f"""
    <div class="cgroup" data-grupo="{tk}">
      <h3 class="cgroup-title"><span>{ic}</span> {e(tn)} <small>{len(cs)}</small></h3>
      <div class="cgrid">{''.join(card_cert(c) for c in cs)}</div>
    </div>"""
    chips_t = "".join(f'<button type="button" class="fchip" data-f="trilha" data-v="{k}">{v[1]} {e(v[0])}</button>' for k, v in TRILHAS.items())
    chips_n = "".join(f'<button type="button" class="fchip" data-f="nivel" data-v="{n}">{n}</button>' for n in NIVEIS)
    aposent = [c for c in CERTS if c["status"] == "aposentando"]
    betas = [c for c in CERTS if c["status"] == "beta"]
    alertas = "".join(f'<li><a href="/certificacoes/{c["id"]}/"><b>{c["codigo"]}</b> {e(c["nomePt"])}</a> se aposenta em <b>{data_br(c["aposenta"])}</b>.</li>' for c in sorted(aposent, key=lambda c: c["aposenta"]))
    alertas += "".join(f'<li><a href="/certificacoes/{c["id"]}/"><b>{c["codigo"]}</b> {e(c["nomePt"])}</a> foi encerrada em <b>{data_br(c["aposenta"])}</b>.</li>' for c in TODAS if c["status"] == "aposentada")
    alertas += "".join(f'<li><a href="/certificacoes/{c["id"]}/"><b>{c["codigo"]}</b> {e(c["nomePt"])}</a> está em <b>beta</b>.</li>' for c in betas)
    rotas = ""
    for tk, ini, meio, fim, nota in ROTAS:
        tn, ic = TRILHAS[tk]
        col = lambda xs: "".join(link_cert(x) for x in xs)
        rotas += f"""
      <div class="route reveal">
        <h3><span>{ic}</span> {e(tn)}</h3>
        <div class="route-steps graph" data-graph data-edges="{arestas(tk, [ini, meio, fim])}">
          <div class="rstep gcol"><small>Começo</small>{col(ini)}</div>
          <div class="rstep gcol"><small>Depois</small>{col(meio)}</div>
          <div class="rstep gcol"><small>Avançado</small>{col(fim)}</div>
        </div>
        <p class="muted small">{e(nota)}</p>
      </div>"""
    escolha = "".join(f'<tr><td>{e(o)}</td><td>{" ".join(link_cert(x) for x in xs)}</td></tr>' for o, xs in ESCOLHA)
    SELO_NIVEL = {n: next(c["selo"] for c in CERTS if c["nivel"] == n) for n in NIVEIS}
    niveis = "".join(f'<div class="lvlcard glass reveal"><img class="selo-md" src="{SELO_NIVEL[n]}" alt="Selo {n}" loading="lazy" width="96" height="96">{badge_nivel(n)}<h3>{NIVEL_INFO[n][0]}</h3><p>{NIVEL_INFO[n][1]}</p><small class="muted">{sum(1 for c in CERTS if c["nivel"]==n)} certificações</small></div>' for n in NIVEIS)
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Certificações Microsoft",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{DOMINIO}/certificacoes/{c['id']}/", "name": f"{c['codigo']} {c['nome']}"} for i, c in enumerate(CERTS)]}
    ld["@id"] = f"{DOMINIO}/certificacoes/#lista"; del ld["@context"]
    bc = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
        {"@type": "ListItem", "position": 2, "name": "Certificações", "item": DOMINIO + "/certificacoes/"}]}
    html = head(f"Certificações Microsoft {ANO}: as {total} explicadas em português",
                f"As {total} certificações Microsoft explicadas em português: o que cai, pesos da prova, rotas por área e um quiz para escolher a sua.",
                "/certificacoes/", ld_script(PESSOA, SITE_LD, ld, bc))
    html += f"""
  <main id="topo">
    <section class="hero hero-guide">
      <nav class="crumbs reveal" aria-label="Você está em"><a href="/">Início</a><span>/</span><b>Certificações</b></nav>
      <span class="eyebrow reveal">Atualizado em {ATUALIZADO}</span>
      <h1 class="reveal">Todas as certificações <span class="grad">Microsoft</span></h1>
      <p class="lead reveal">As {total} certificações ativas no Microsoft Learn, organizadas por trilha e nível. Clique em qualquer uma para ver o que cai na prova, para quem é e por onde começar.</p>
      <div class="cta-row reveal">
        <a class="btn btn-primary magnetic" href="#quiz">Descobrir a certificação certa para mim →</a>
        <a class="btn btn-ghost" href="#catalogo">Ver todas</a>
      </div>
      <dl class="stats reveal">
        <div><dt>{total}</dt><dd>certificações</dd></div>
        <div><dt>{len(TRILHAS)}</dt><dd>trilhas</dd></div>
        <div><dt>{pt}</dt><dd>prova em PT-BR</dd></div>
        <div><dt><span id="nSim">0</span></dt><dd>com simulado</dd></div>
      </dl>
    </section>

    <section class="section" id="avisos">
      <div class="notice glass reveal">
        <div><span class="eyebrow">Fique de olho</span><h2>Mudanças no calendário</h2></div>
        <ul>{alertas}<li>A <b>AI-900</b> foi substituída pela <a href="/certificacoes/ai-901/"><b>AI-901</b></a>, e o exame do Power Platform Developer agora é a <a href="/certificacoes/ab-400/"><b>AB-400</b></a>.</li></ul>
      </div>
    </section>

    <section class="section" id="vitrine">
      <div class="guide-feature solo reveal">
        <div class="gf-vitrine">
          <header class="section-head"><span class="eyebrow ms">Vitrine</span><h2>Escolha pela trilha</h2><p>Toque em um selo para ver o resumo da certificação.</p></header>
          <div data-vitrine></div>
        </div>
      </div>
    </section>

    <section class="section" id="catalogo">
      <header class="section-head reveal">
        <span class="eyebrow ms">Catálogo</span>
        <h2>Encontre sua certificação</h2>
        <p>Filtre por trilha, nível ou idioma, ou busque pelo código ou nome.</p>
      </header>
      <div class="filters glass reveal">
        <label class="search"><span aria-hidden="true">🔎</span><input id="busca" type="search" placeholder="Busque: AZ-104, Power BI, segurança, Copilot…" autocomplete="off"></label>
        <div class="frow"><span class="flabel">Trilha</span><div class="fchips">{chips_t}</div></div>
        <div class="frow"><span class="flabel">Nível</span><div class="fchips">{chips_n}</div></div>
        <div class="frow toggles">
          <label class="tgl"><input type="checkbox" id="soPt"><span></span>Prova em português</label>
          <label class="tgl"><input type="checkbox" id="soSim"><span></span>Com simulado na Udemy</label>
          <label class="tgl" id="tglMetas" hidden><input type="checkbox" id="soMetas"><span></span><em id="nMetas" style="font-style:normal">Minhas metas</em></label>
          <button type="button" class="link-btn" id="limpar">Limpar filtros</button>
          <span class="count" id="contagem" aria-live="polite">{total} certificações</span>
        </div>
      </div>
      <div id="grupos">{grupos}</div>
      <p class="empty" id="vazio" hidden>Nenhuma certificação com esses filtros. <button type="button" class="link-btn" data-limpar>Limpar filtros</button></p>
    </section>

    <section class="section" id="quiz">
      <div class="quiz glass reveal">
        <div class="quiz-head">
          <span class="eyebrow">Menos de 1 minuto</span>
          <h2>Qual certificação escolher?</h2>
          <p class="muted">Responda 3 perguntas e receba a recomendação e a rota completa entre as {total} certificações Microsoft.</p>
          <div class="progress" aria-hidden="true"><i id="quizBar"></i></div>
        </div>
        <div id="quizBody" aria-live="polite"></div>
      </div>
    </section>

    <section class="section" id="escolher">
      <header class="section-head reveal"><span class="eyebrow">Atalho</span><h2>Qual certificação para cada objetivo</h2></header>
      <div class="table-wrap glass reveal"><table class="tbl"><thead><tr><th>Seu objetivo</th><th>Considere</th></tr></thead><tbody>{escolha}</tbody></table></div>
    </section>

    <section class="section" id="rotas">
      <header class="section-head reveal"><span class="eyebrow">Caminhos</span><h2>Rotas de certificação</h2><p>Do primeiro exame ao nível avançado em cada área.</p></header>
      <div class="routes">{rotas}</div>
    </section>

    <section class="section" id="niveis">
      <header class="section-head reveal"><span class="eyebrow">Entenda</span><h2>Fundamentals, Associate, Expert, Specialty e Business</h2></header>
      <div class="lvlgrid">{niveis}</div>
    </section>

    <section class="section" id="agendar">
      <div class="two glass reveal">
        <div>
          <span class="eyebrow">Antes de pagar</span>
          <h2>Checklist para agendar a prova</h2>
          <p class="muted">O preço varia por país e aparece na página do exame no Microsoft Learn. A inscrição é feita pelo botão “Agendar exame” da própria página, normalmente pela Pearson VUE.</p>
        </div>
        <ul class="checklist">
          <li><b>Código exato</b> Confirme o nome da certificação e o código do exame.</li>
          <li><b>Situação</b> Veja se o exame está ativo, em beta ou perto de se aposentar.</li>
          <li><b>Preço</b> Confira o valor para o Brasil na página do exame.</li>
          <li><b>Idioma</b> Verifique se a prova é oferecida em português.</li>
          <li><b>Formato</b> Escolha entre prova online ou em centro de testes.</li>
          <li><b>Documento</b> Seu nome no perfil do Microsoft Learn deve ser igual ao do documento.</li>
          <li><b>Treino</b> Faça simulados até passar com folga dos 700 pontos.</li>
        </ul>
      </div>
    </section>
{lead_form('Quer um simulado de outra certificação? <span class="grad">Me conta.</span>', 'Os próximos simulados serão lançados de acordo com a procura. Escolha a certificação e receba o cupom de estreia quando ela chegar à Udemy.', opcoes=True)}
  </main>"""
    html += rodape(["vitrine.js", "quiz.js", "guia.js", "grafo.js", "social.js"])
    return html

# ---------------------------------------------------------------- página de cada certificação
def preparo(c):
    n = c["nivel"]
    dicas = {
        "Fundamentals": "Foque em vocabulário, categorias de serviço, casos de uso e no “quando usar o quê”. A prova cobra entendimento, não configuração.",
        "Associate": "Combine teoria com prática: crie uma conta gratuita ou use os laboratórios do Microsoft Learn e execute as tarefas de cada domínio.",
        "Expert": "Espere cenários longos e decisões de arquitetura com trade-offs. Revise requisitos de custo, segurança e disponibilidade em cada escolha.",
        "Specialty": "A prova é profunda em uma única carga de trabalho. Pratique implantações reais e conheça bem os limites e as integrações do produto.",
        "Business": "Pense como gestor: valor de negócio, adoção, governança e uso responsável. Use os recursos de IA no seu trabalho enquanto estuda.",
    }
    return dicas[n]

def secoes_extra(c):
    """Seções escritas à mão (conteudo_extra.py) para as certificações mais buscadas.
    Devolve (html, [(âncora, título do índice)])."""
    x = EXTRA.get(c["codigo"])
    if not x: return "", []
    cod = c["codigo"]
    def linka(txt):  # transforma códigos de outras certificações em links
        t = e(txt)
        return re.sub(r"\b([A-Z]{2}-\d{3})\b", lambda m: f'<a href="/certificacoes/{m.group(1).lower()}/">{m.group(1)}</a>' if m.group(1) in POR and m.group(1) != cod else m.group(1), t)
    linhas = "".join(f"<tr><th>Semana {i}<small>{e(t)}</small></th><td>{linka(o)}</td><td>{linka(p)}</td></tr>" for i, (t, o, p) in enumerate(x["semanas"], 1))
    conf = "".join(f"<div class=\"conf\"><b>{e(t)}</b><p>{linka(d)}</p></div>" for t, d in x["confusoes"])
    outro, tit, pars = x["compara"]
    comp = "".join(f"<p>{linka(p)}</p>" for p in pars)
    html = f"""
        <section id="plano" class="block reveal">
          <h2>Plano de estudo da {cod} em {len(x['semanas'])} semanas</h2>
          <p class="muted">Ritmo pensado para cerca de 1 hora por dia. Se você já trabalha com o assunto, junte semanas; se está começando do zero, estique.</p>
          <div class="table-wrap"><table class="tbl plano"><thead><tr><th>Semana</th><th>O que estudar</th><th>Como praticar</th></tr></thead><tbody>{linhas}</tbody></table></div>
        </section>
        <section id="confunde" class="block reveal">
          <h2>O que mais confunde na prova {cod}</h2>
          <div class="confs">{conf}</div>
          <p class="dica-prova"><b>Dica para o dia da prova:</b> {linka(x['dica'])}</p>
        </section>
        <section id="vale" class="block reveal">
          <h2>A {cod} vale a pena?</h2>
          <p>{linka(x['vale'])}</p>
        </section>
        <section id="compara" class="block reveal">
          <h2>{linka(tit)}</h2>
          {comp}
        </section>"""
    toc = [("plano", "Plano de estudo"), ("confunde", "O que mais confunde"), ("vale", "Vale a pena?"), ("compara", f"{cod} x {outro}")]
    return html, toc

def faq_cert(c):
    """Perguntas frequentes geradas com os dados reais de cada exame.
    Devolve [(pergunta, resposta_html, resposta_texto)] — o texto vai para o JSON-LD."""
    cod, nome = c["codigo"], c["nome"]
    nomes = lambda xs: ", ".join(f"{x} ({POR[x]['nomePt']})" for x in xs if x in POR)
    links = lambda xs: ", ".join(f'<a href="/certificacoes/{x.lower()}/">{x}</a> ({e(POR[x]["nomePt"])})' for x in xs if x in POR)
    itens = []
    def add(p, html, txt): itens.append((p, html, txt))

    # 1. Idioma
    if c["ptbr"]:
        t = f"Sim. A prova {cod} pode ser feita em português do Brasil, no centro de provas ou online, com supervisão remota."
    elif c["ptbr"] is False:
        t = f"Não. Hoje a prova {cod} é oferecida só em inglês (e em alguns outros idiomas, sem português). Quem não tem inglês fluente pode pedir tempo extra de 30 minutos ao agendar."
    else:
        t = f"Confirme na página oficial do exame {cod}, no Microsoft Learn, quais idiomas estão disponíveis no momento."
    add(f"A prova {cod} tem em português?", e(t), t)

    # 2. Duração e nota
    if c["minutos"]:
        t = f"A prova {cod} dura {c['minutos']} minutos e a nota mínima para passar é 700, numa escala de 1 a 1000."
    else:
        t = f"A nota mínima para passar na {cod} é 700, numa escala de 1 a 1000. A duração aparece na página oficial do exame no Microsoft Learn."
    add(f"Quanto tempo dura a prova {cod} e qual a nota para passar?", e(t), t)

    # 3. Pré-requisito
    if c["prereq"]:
        req = c["prereq"].rstrip(".")
        t = f"Sim. Para receber a certificação {nome}, é preciso {req[0].lower() + req[1:]}."
        h = e(t)
    elif c["antes"]:
        t = f"Não há pré-requisito obrigatório para a {cod}. Mesmo assim, ajuda ter feito antes {nomes(c['antes'])}."
        h = f"Não há pré-requisito obrigatório para a {cod}. Mesmo assim, ajuda ter feito antes {links(c['antes'])}."
    else:
        t = f"Não. A {cod} não tem pré-requisito e é um ponto de partida: dá para fazer sem nenhuma certificação anterior."
        h = e(t)
    add(f"Precisa de pré-requisito para a {cod}?", h, t)

    # 4. Validade
    if c["nivel"] == "Fundamentals":
        t = f"Não. As certificações Fundamentals, como a {cod}, não expiram."
    elif c["nivel"] == "Business":
        t = f"Confirme no Microsoft Learn as regras de validade da {nome}; as certificações de negócio seguem regras próprias."
    else:
        t = f"Sim, vale por um ano. A renovação é gratuita, feita online no Microsoft Learn nos seis meses antes do vencimento, sem precisar refazer a prova {cod}."
    add(f"A certificação {cod} expira?", e(t), t)

    # 5. O que mais cai
    if c["dominios"]:
        ord_ = sorted(c["dominios"], key=lambda d: -ponto_medio(d["peso"]))
        topo = [d for d in ord_ if ponto_medio(d["peso"]) == ponto_medio(ord_[0]["peso"])]
        if len(topo) == 1:
            t = f"O assunto com mais peso na {cod} é “{topo[0]['nome']}”, com {topo[0]['peso']} das questões. Ao todo, a prova cobre {len(c['dominios'])} áreas."
        else:
            t = f"As áreas com mais peso na {cod} são " + " e ".join(f"“{d['nome']}” ({d['peso']})" for d in topo) + f". Ao todo, a prova cobre {len(c['dominios'])} áreas."
        add(f"O que mais cai na prova {cod}?", e(t), t)

    # 6. Próximo passo
    if c["depois"]:
        ini = "o caminho mais comum é" if len(c["depois"]) == 1 else "os caminhos mais comuns são"
        t = f"Depois da {cod}, {ini} {nomes(c['depois'])}."
        h = f"Depois da {cod}, {ini} {links(c['depois'])}."
    else:
        t = f"A {cod} está no topo desta trilha. O próximo passo costuma ser uma certificação de outra área que complemente o seu trabalho."
        h = e(t)
    add(f"Qual certificação fazer depois da {cod}?", h, t)

    # 7. Simulado
    if cod in COM_SIMULADO:
        t = f"Sim. O simulado da {cod} na Udemy tem questões no estilo da prova real, com a explicação de cada alternativa em português, e costuma ter cupom de desconto nesta página."
    else:
        t = f"Ainda não há simulado da {cod} nesta página. Entre na lista no fim da página para receber o aviso e o cupom de estreia quando ele for lançado."
    add(f"Tem simulado da {cod} em português?", e(t), t)

    # 8. Aposentadoria / beta
    if c["status"] == "aposentada":
        t = f"Não. A Microsoft encerrou a certificação e o exame {cod} em {data_br(c['aposenta'])}."
        h = e(t)
        if c["depois"]:
            t += f" Para quem vai estudar agora, vale olhar {nomes(c['depois'])}."
            h += f" Para quem vai estudar agora, vale olhar {links(c['depois'])}."
        return [(f"Ainda dá para fazer a {cod}?", h, t)]
    if c["status"] == "aposentando" and c["aposenta"]:
        t = f"Sim. A Microsoft vai aposentar a {cod} em {data_br(c['aposenta'])}. Quem já tem a certificação continua com ela até a data de validade."
        h = e(t)
        if c["depois"]:
            t += f" Para quem ainda vai estudar, vale olhar {nomes(c['depois'])}."
            h += f" Para quem ainda vai estudar, vale olhar {links(c['depois'])}."
        add(f"A {cod} vai ser aposentada?", h, t)
    elif c["status"] == "beta":
        t = f"Sim. A {cod} está em beta: o conteúdo ainda pode mudar e o resultado sai algumas semanas depois da prova, não na hora."
        add(f"A prova {cod} está em beta?", e(t), t)
    return itens

def pagina_cert(c):
    tn, ic = TRILHAS[c["trilha"]]
    dur = f'{c["minutos"]} minutos' if c["minutos"] else "Confirme na página do exame"
    idioma = "Disponível em português (Brasil)" if c["ptbr"] else ("Somente em inglês" if c["ptbr"] is False else "Confirme na página do exame")
    validade = {"Fundamentals": "Não expira"}.get(c["nivel"], "Renovação anual gratuita, online, no Microsoft Learn" if c["nivel"] != "Business" else "Confirme no Microsoft Learn")
    alerta = ""
    if c["status"] == "aposentando":
        alerta = f'<div class="alert reveal">⚠️ Esta certificação e o exame se aposentam em <b>{data_br(c["aposenta"])}</b>. Depois dessa data, não será possível obtê-la. {"Veja as alternativas em “Onde ela se encaixa”." if c["depois"] else ""}</div>'
    elif c["status"] == "aposentada":
        alerta = f'<div class="alert reveal">⛔ A Microsoft encerrou esta certificação e o exame em <b>{data_br(c["aposenta"])}</b>. Não é mais possível fazer a prova. {"Veja a alternativa em “Onde ela se encaixa”." if c["depois"] else ""} O conteúdo abaixo fica só para consulta.</div>'
    elif c["status"] == "beta":
        alerta = '<div class="alert info reveal">🧪 Exame em <b>beta</b>: o conteúdo ainda pode mudar e o resultado sai algumas semanas depois da prova.</div>'
    linhas = [("Selo", f'<img class="selo-sm" src="{c["selo"]}" alt="" width="44" height="44"> {e(c["nome"])}'), ("Certificação", e(c["nome"])), ("Código do exame", c["codigo"]), ("Nível", badge_nivel(c["nivel"])), ("Trilha", f"{ic} {e(tn)}"),
              ("Duração", dur), ("Nota mínima", "700 de 1000"), ("Idioma", idioma), ("Pré-requisito", e(c["prereq"]) if c["prereq"] else "Nenhum"),
              ("Validade", validade)]
    if c["guiaAtualizado"]: linhas.append(("Conteúdo da prova", f"Versão de {c['guiaAtualizado']}"))
    tabela = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in linhas)
    doms = ""
    for i, d in enumerate(c["dominios"], 1):
        tops = "".join(f"<li>{e(t)}</li>" for t in d["topicos"])
        doms += f"""
        <div class="dom reveal">
          <div class="dom-head"><span class="dom-n">{i:02d}</span><h3>{e(d['nome'])}</h3><span class="dom-w">{d['peso']}</span></div>
          <div class="bar"><i style="--w:{ponto_medio(d['peso'])}%"></i></div>
          {f'<ul class="dom-tops">{tops}</ul>' if tops else ''}
        </div>"""
    antes = "".join(link_cert(x) for x in c["antes"]) or '<span class="muted small">Ponto de partida, sem etapa anterior</span>'
    depois = "".join(link_cert(x) for x in c["depois"]) or '<span class="muted small">Topo desta trilha</span>'
    # 6 da mesma trilha em rodízio (todas recebem links) + até 3 vizinhas de outras trilhas
    mesma = [x for x in TODAS if x["trilha"] == c["trilha"] and (x["codigo"] in ATIVAS or x is c)]
    i = mesma.index(c)
    rel = (mesma[i + 1:] + mesma[:i])[:6]
    viz = [x for x in CERTS if x is not c and x not in rel and x["trilha"] != c["trilha"]
           and (x["codigo"] in c["depois"] + c["antes"] or c["codigo"] in x["depois"] + x["antes"])]
    rel += viz[:3]
    relacionadas = "".join(card_cert(x) for x in rel)
    toc = [("oque", "O que é"), ("resumo", "Resumo do exame"), ("publico", "Para quem é"), ("conteudo", "O que cai na prova"),
           ("preparar", "Como se preparar"), ("rota", "Onde ela se encaixa"), ("faq", "Perguntas frequentes"), ("links", "Links oficiais"), ("comentarios", "Comentários")]
    extra_html, extra_toc = secoes_extra(c)
    if extra_toc:
        i = [a for a, _ in toc].index("preparar") + 1
        toc = toc[:i] + extra_toc + toc[i:]
    tocs = "".join(f'<a href="#{a}">{b}</a>' for a, b in toc)
    curto = c['nome'].replace('Microsoft Certified: ', '').replace('Microsoft 365 Certified: ', '')
    url = f"{DOMINIO}/certificacoes/{c['id']}/"
    if c["codigo"] in COM_SIMULADO:
        titulo = f"{c['codigo']} {curto}: simulado e guia em português"
        if len(titulo) > 62: titulo = f"{c['codigo']}: simulado e guia em português ({ANO})"
        desc = f"Simulado da {c['codigo']} com explicação de cada alternativa e cupom na Udemy, mais o que cai na prova, pesos oficiais, duração e idioma."
    else:
        titulo = f"{c['codigo']} {curto}: o que cai na prova"
        if len(titulo) > 62: titulo = f"{c['codigo']}: guia da prova em português ({ANO})"
        desc = f"{c['codigo']} ({c['nomePt']}): o que cai na prova, pesos oficiais, duração, idioma e por onde começar a estudar, em português."
        if c["status"] == "aposentada":
            titulo = f"{c['codigo']} foi encerrada: o que fazer agora"
            desc = f"A Microsoft encerrou a {c['codigo']} ({c['nomePt']}) em {data_br(c['aposenta'])}. Veja o que muda e qual certificação estudar no lugar."
        if len(desc) > 160: desc = f"{c['codigo']}: o que cai na prova, pesos oficiais, duração, idioma e por onde começar a estudar, em português."
    cred = {"@type": "EducationalOccupationalCredential", "@id": url + "#credencial", "name": c["nome"], "alternateName": c["codigo"],
            "credentialCategory": "certification", "educationalLevel": c["nivel"],
            "competencyRequired": [d["nome"] for d in c["dominios"]], "recognizedBy": {"@type": "Organization", "name": "Microsoft"}, "url": c["learn"]}
    art = {"@type": "Article", "@id": url + "#guia", "headline": titulo, "description": desc, "inLanguage": "pt-BR",
           "dateModified": date.today().isoformat(), "author": {"@id": f"{DOMINIO}/#raphael"}, "publisher": {"@id": f"{DOMINIO}/#raphael"},
           "isPartOf": {"@id": f"{DOMINIO}/#site"}, "image": f"{DOMINIO}/assets/og/{c['id']}.jpg", "about": {"@id": url + "#credencial"},
           "mainEntityOfPage": url}
    perguntas = faq_cert(c)
    faq_ld = {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
        {"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": txt}} for p, _, txt in perguntas]}
    faq_html = "".join(f'<details class="faq-item"><summary>{e(p)}</summary><p>{h}</p></details>' for p, h, _ in perguntas)
    bc = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
        {"@type": "ListItem", "position": 2, "name": "Certificações", "item": DOMINIO + "/certificacoes/"},
        {"@type": "ListItem", "position": 3, "name": c["codigo"], "item": f"{DOMINIO}/certificacoes/{c['id']}/"}]}
    html = head(titulo, desc, f"/certificacoes/{c['id']}/",
                ld_script(PESSOA, SITE_LD, art, cred, bc, faq_ld),
                imagem=f"/assets/og/{c['id']}.jpg")
    html += f"""
  <main id="topo" data-cert="{c['id']}" class="cert-page t-{c['trilha']}">
    <section class="cert-hero">
      <nav class="crumbs reveal" aria-label="Você está em"><a href="/">Início</a><span>/</span><a href="/certificacoes/">Certificações</a><span>/</span><b>{c['codigo']}</b></nav>
      <div class="cert-hero-grid">
        <div>
          <div class="tags reveal">{badge_nivel(c['nivel'])}<span class="tag">{ic} {e(tn)}</span>{badge_status(c)}{chip_pt(c)}</div>
          <div class="cert-id reveal"><figure class="selo-hero"><img src="{c['selo']}" alt="Selo oficial {e(c['nome'])}" width="150" height="150"><figcaption>Selo oficial</figcaption></figure><div class="code-xl" aria-hidden="true">{c['codigo']}</div></div>
          <h1 class="reveal"><span class="sr-only">{c['codigo']}: </span>{e(c['nomePt'])}</h1>
          <p class="cname reveal">{e(c['nome'])}</p>
          <p class="lead reveal">{e(c['resumo'])}</p>
          <div class="ig reveal" data-social></div>
          {alerta}
          {f'<p class="sq-chamada reveal"><a class="btn btn-ghost" href="/simulado-{c["id"]}/">📝 Fazer o simulado grátis de {len(SIMULADOS_GRATIS[c["codigo"]])} questões</a></p>' if c["codigo"] in SIMULADOS_GRATIS else ''}
        </div>
        <aside class="sim-box glass reveal{" com-simulado" if c["codigo"] in COM_SIMULADO else ""}" id="simBox" aria-live="polite"></aside>
      </div>
    </section>

    <div class="cert-layout">
      <nav class="toc" aria-label="Neste guia"><span class="eyebrow">Neste guia</span>{tocs}</nav>
      <article class="cert-body">
        <section id="oque" class="block reveal">
          <h2>O que é a {c['codigo']}</h2>
          <p>A <b>{e(c['nome'])}</b> é uma certificação de nível <b>{c['nivel']}</b> da trilha <b>{e(tn)}</b>. {e(c['resumo'])}</p>
        </section>
        <section id="resumo" class="block reveal">
          <h2>Resumo do exame</h2>
          <div class="table-wrap"><table class="tbl kv">{tabela}</table></div>
        </section>
        <section id="publico" class="block reveal">
          <h2>Para quem é</h2>
          <p>{e(c['publico'])}</p>
        </section>
        <section id="conteudo" class="block">
          <h2 class="reveal">O que cai na prova</h2>
          <p class="muted reveal">Áreas de conhecimento e pesos oficiais do guia de estudo da Microsoft{(' (versão de ' + c['guiaAtualizado'] + ')') if c['guiaAtualizado'] else ''}. Quanto maior o peso, mais questões.</p>
          <div class="doms">{doms}</div>
        </section>
        <section id="preparar" class="block reveal">
          <h2>Como se preparar</h2>
          <p>{preparo(c)}</p>
          <ol class="steps">
            <li><b>Leia o guia de estudo</b><span>Ele lista cada habilidade cobrada. Use a seção acima como mapa.</span></li>
            <li><b>Faça a trilha do Microsoft Learn</b><span>Os módulos gratuitos cobrem todo o conteúdo oficial.</span></li>
            <li><b>Treine com simulados</b><span>Questões no formato real mostram onde você ainda erra.</span></li>
            <li><b>Agende quando passar com folga</b><span>Mire em 800+ nos simulados antes de marcar a prova.</span></li>
          </ol>
        </section>
{extra_html}
        <section id="rota" class="block reveal">
          <h2>Onde ela se encaixa</h2>
          <div class="path graph" data-graph data-edges="{';'.join([f'{a}>{c["codigo"]}' for a in c['antes']] + [f'{c["codigo"]}>{b}' for b in c['depois']])}">
            <div class="pcol gcol"><small>Antes</small>{antes}</div>
            <div class="pcol gcol now"><small>Você está aqui</small><span class="pchip on" data-node="{c['codigo']}"><b>{c['codigo']}</b> {e(c['nomePt'])}</span></div>
            <div class="pcol gcol"><small>Próximo passo</small>{depois}</div>
          </div>
        </section>
        <section id="faq" class="block reveal">
          <h2>Perguntas frequentes sobre a {c['codigo']}</h2>
          <div class="faq">{faq_html}</div>
        </section>
        <section id="links" class="block reveal">
          <h2>Links oficiais</h2>
          <div class="links">
            <a class="olink" href="{c['learn']}" target="_blank" rel="noopener"><b>Página da certificação</b><span>Microsoft Learn ↗</span></a>
            <a class="olink" href="{c['guia']}" target="_blank" rel="noopener"><b>Guia de estudo {c['codigo']}</b><span>Habilidades medidas ↗</span></a>
            <a class="olink" href="{c['exame']}" target="_blank" rel="noopener"><b>Agendar o exame</b><span>Preço e datas ↗</span></a>
          </div>
          <p class="muted small">Guia independente de <a href="/sobre/" rel="author">Raphael Barreto</a>, atualizado em {ATUALIZADO}. Datas, idiomas, preços e regras podem mudar: confirme no Microsoft Learn antes de se inscrever.</p>
        </section>
{artigos_da_cert(c)}
        <section id="comentarios" class="block" data-comentarios hidden></section>
      </article>
    </div>

    <section class="section" id="relacionadas">
      <header class="section-head reveal"><span class="eyebrow">{e(tn)} e próximos passos</span><h2>Certificações relacionadas</h2></header>
      <div class="cgrid">{relacionadas}</div>
      <p style="margin-top:20px"><a class="btn btn-ghost" href="/certificacoes/">Ver todas as {len(CERTS)} certificações</a></p>
    </section>
{lead_form(f'Receba o cupom do simulado <span class="grad">{c["codigo"]}</span>.', f'Entre na lista para receber cupons e o aviso de lançamento do simulado {c["codigo"]} na Udemy.', codigo=c['codigo'])}
  </main>"""
    html += rodape(["cert.js", "grafo.js", "social.js"])
    return html

# ---------------------------------------------------------------- simulado grátis
# formato: (nome, instrução, explicação para a página)
FORMATOS_NOMES = {
    "unica": ("Resposta única", "Escolha uma alternativa.", "Só uma alternativa está certa."),
    "multipla": ("Múltipla escolha", "Escolha {} alternativas.", "Há mais de uma certa, e o enunciado diz quantas marcar."),
    "simnao": ("Sim ou não", "Marque Sim ou Não em cada frase.", "Você julga cada frase separadamente."),
    "lista": ("Lista suspensa", "Abra a lista e complete a frase.", "Você completa a frase com uma opção da lista."),
    "listas": ("Várias listas", "Escolha uma opção em cada lista.", "Há uma lista para cada pedido."),
    "arrastar": ("Arrastar e soltar", "Arraste cada peça para o lugar certo. Ou toque na peça e depois no lugar. Pode sobrar uma peça.", "Você leva cada peça até o lugar certo."),
}
def _select(ops, rotulo):
    return f'<select class="sq-sel" aria-label="{e(rotulo)}"><option value="">Escolha…</option>' + "".join(f'<option value="{j}">{e(o)}</option>' for j, o in enumerate(ops)) + "</select>"

# Área oficial da prova (posição em c["dominios"]) de cada assunto; o que não está aqui é a última da AI-901
AREA_DE = {"Conceitos de nuvem": 0, "Arquitetura e serviços": 1, "Gerenciamento e governança": 2, "Conceitos de segurança, conformidade e identidade": 0,
           "Microsoft Entra": 1, "Soluções de segurança": 2, "Soluções de conformidade": 3, "Conceitos de IA": 0}

def questao_gratis(i, n, q, dominios):
    """HTML de uma questão. data-certa guarda os índices certos, separados por vírgula."""
    if isinstance(q, tuple):
        assunto, pergunta, ops, certa, expl, porques = q
        q = dict(tipo="unica", assunto=assunto, pergunta=pergunta, ops=[(o, j == certa, m) for j, (o, m) in enumerate(zip(ops, porques))], expl=expl)
    t, li = q["tipo"], lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    nome, como = FORMATOS_NOMES[t][:2]
    nomes = [d["nome"] for d in dominios]
    ar = nomes.index(q["assunto"]) if q["assunto"] in nomes else AREA_DE.get(q["assunto"], 1)
    if t in ("unica", "multipla"):
        certas = [j for j, o in enumerate(q["ops"]) if o[1]]
        como = como.format({2: "duas", 3: "três"}.get(len(certas)))
        corpo = '<ul class="sq-ops">' + li(f'<button type="button" class="sq-op" data-i="{j}"{"" if t == "unica" else ' aria-pressed="false"'}><i>{"ABCDE"[j]}</i><span>{e(o[0])}</span></button>' for j, o in enumerate(q["ops"])) + "</ul>"
        resp = " e ".join(filter(None, [", ".join("ABCDE"[j] for j in certas[:-1]), "ABCDE"[certas[-1]]]))
        expl = f"<p><b>Resposta: {resp}.</b> {e(q['expl'])}</p><ul>" + li(f'<b>{"ABCDE"[j]}.</b> {e(o[2])}' for j, o in enumerate(q["ops"]) if o[2]) + "</ul>"
    elif t == "simnao":
        certas = [0 if v else 1 for _, v, _ in q["itens"]]
        corpo = '<div class="sq-partes">' + "".join(f'<fieldset class="sq-parte"><legend>{e(f)}</legend><div class="sq-sn">' + "".join(f'<label><input type="radio" name="q{i}p{j}" value="{v}"><span>{r}</span></label>' for v, r in enumerate(("Sim", "Não"))) + "</div></fieldset>" for j, (f, _, _) in enumerate(q["itens"])) + "</div>"
        expl = "<ul>" + li(f'<b>{"Sim" if v else "Não"}:</b> {e(f)} {e(m)}' for f, v, m in q["itens"]) + "</ul>"
    elif t == "lista":
        certas, (a, d) = [q["certa"]], q["frase"].rstrip(".").split("___")
        corpo = f'<div class="sq-partes"><p class="sq-parte sq-frase">{e(a)}{_select(q["ops"], q["frase"].replace("___", "…"))}{e(d)}</p></div>'
        expl = f"<p><b>Resposta: {e(q['ops'][q['certa']])}.</b> {e(q['expl'])}</p><ul>" + li(f"<b>{e(o)}:</b> {e(m)}" for o, m in zip(q["ops"], q["porques"]) if m) + "</ul>"
    elif t == "listas":
        certas = [x[2] for x in q["itens"]]
        corpo = '<div class="sq-partes">' + "".join(f'<div class="sq-parte"><span>{e(r)}</span>{_select(ops, r)}</div>' for r, ops, _, _ in q["itens"]) + "</div>"
        expl = "<ul>" + li(f"{e(r)}: <b>{e(ops[c])}.</b> {e(m)}" for r, ops, c, m in q["itens"]) + "</ul>"
    else:
        certas = [q["pecas"].index(p) for _, p, _ in q["alvos"]]
        corpo = '<div class="sq-pecas" role="group" aria-label="Peças">' + "".join(f'<button type="button" class="sq-peca" data-i="{j}" aria-pressed="false">{e(p)}</button>' for j, p in enumerate(q["pecas"])) + '</div><div class="sq-partes">' + "".join(f'<div class="sq-parte sq-alvo"><span>{e(d)}</span><button type="button" class="sq-vaga" data-nome="{e(d)}">Solte aqui</button></div>' for d, _, _ in q["alvos"]) + "</div>"
        expl = "<ul>" + li(f"{e(d)}: <b>{e(p)}</b>{", pois " + e(m) if m else ""}" for d, p, m in q["alvos"]) + "</ul>"
    if t in ("simnao", "listas", "arrastar") and q.get("expl"): expl = f"<p>{e(q['expl'])}</p>" + expl
    expl = expl.replace("<ul></ul>", "") + "".join(f'<p><a href="{e(u)}" target="_blank" rel="noopener">Saiba mais na Microsoft ↗</a></p>' for u in q.get("fonte", [])[:1])
    return f"""
      <article class="sq" id="q{i}" data-tipo="{t}" data-area="{ar}" data-nome="{e(dominios[ar]["nome"])}" data-peso="{e(dominios[ar]["peso"])}" data-certa="{",".join(map(str, certas))}" data-assunto="{e(q["assunto"])}">
        <small>Questão {i} de {n} · {e(q["assunto"])}</small>
        <h2>{e(q["pergunta"])}</h2>
        <p class="sq-como"><b>{nome}</b> {como}</p>
        {corpo}
        <p class="sq-aviso" role="status"></p>
        <details><summary>Ver resposta e explicação</summary>{expl}</details>
      </article>"""

def pagina_simulado(cod):
    c, qs = POR[cod], SIMULADOS_GRATIS[cod]
    n, cid = len(qs), c["id"]
    url = f"{DOMINIO}/simulado-{cid}/"
    titulo = f"Simulado {cod} grátis em português: {n} questões"
    desc = f"Faça o simulado {cod} grátis e online: {n} questões em português, em 6 formatos: única, múltipla, sim ou não, listas e arrastar. Resposta explicada e sem cadastro."
    ld = {"@type": ["WebPage", "LearningResource"], "@id": url + "#simulado", "url": url, "name": titulo, "description": desc, "inLanguage": "pt-BR",
          "learningResourceType": "Simulado", "isAccessibleForFree": True, "author": {"@id": f"{DOMINIO}/#raphael"}, "isPartOf": {"@id": f"{DOMINIO}/#site"},
          "dateModified": date.today().isoformat()}
    bc = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
        {"@type": "ListItem", "position": 2, "name": f"Guia da {cod}", "item": f"{DOMINIO}/certificacoes/{cid}/"},
        {"@type": "ListItem", "position": 3, "name": f"Simulado {cod} grátis", "item": url}]}
    blocos = "".join(questao_gratis(i, n, q, c["dominios"]) for i, q in enumerate(qs, 1))
    html = head(titulo, desc, f"/simulado-{cid}/", '<link rel="stylesheet" href="/assets/simulado.css">\n  ' + ld_script(PESSOA, SITE_LD, ld, bc), imagem=f"/assets/og/{cid}.jpg")
    html += f"""
  <main id="topo" data-simulado="{cid}">
    <section class="hero hero-guide">
      <nav class="crumbs" aria-label="Você está em"><a href="/">Início</a><span>/</span><a href="/certificacoes/{cid}/">{cod}</a><span>/</span><b>Simulado grátis</b></nav>
      <h1>Simulado {cod} <span class="grad">grátis</span></h1>
      <p class="lead">{n} questões em português sobre {e(c["nomePt"])}. São 6 formatos de questão, como arrastar e soltar, e a explicação aparece na hora. Sem cadastro.</p>
      <div class="cta-row"><a class="btn btn-primary" href="#q1">Começar →</a><a class="btn btn-ghost" href="/certificacoes/{cid}/">Ler o guia da {cod}</a></div>
    </section>
    <div class="sq-wrap">
      <div class="sq-placar"><p><span>Respondidas: <b><span id="sqFeitas">0</span> de {n}</b></span><span>Acertos: <b id="sqCertas">0</b></span></p><div class="sq-trilho" aria-hidden="true"><i id="sqBarra"></i></div></div>
      {blocos}
      <section class="sq-res" id="sqResultado" tabindex="-1" hidden></section>
      <section class="block">
        <h2>Os 6 formatos deste simulado</h2>
        <ul>{"".join(f"<li><b>{x[0]}:</b> {x[2]}</li>" for x in FORMATOS_NOMES.values())}</ul>
        <p>As provas da Microsoft podem trazer vários formatos, e a mistura muda de prova para prova. Nas questões com várias partes, aqui só conta acerto quando todas estão certas.</p>
      </section>
      <section class="block">
        <h2>Sobre este simulado</h2>
        <p>{f'As {n} questões são do banco de questões de Raphael Barreto e seguem os assuntos do <a href="/certificacoes/{cid}/">guia da {cod}</a>. Este site é independente e não é da Microsoft.' if cod == "PL-900" else f'As {n} questões são inéditas e foram escritas para este site. Elas seguem os assuntos do guia oficial da <a href="/certificacoes/{cid}/">{cod}</a>, mas não são questões da prova da Microsoft.'}</p>
        {f'<p>Quer treinar mais? O simulado completo na Udemy tem mais questões, também com explicação. <a href="/#{cid}">Veja o cupom atual</a>.</p>' if cod in COM_SIMULADO else ''}
      </section>
    </div>
{lead_form(f'Receba os cupons da <span class="grad">{cod}</span>.', 'Entre na lista para receber cupons e avisos de novos simulados.', codigo=cod)}
  </main>"""
    return html + rodape(["simulado.js"])

# ---------------------------------------------------------------- artigos
def linka_codigos(html):
    """Transforma códigos (AZ-900) em links para o guia, fora de tags e de links já prontos."""
    partes, dentro = re.split(r"(<[^>]+>)", html), 0
    for i, t in enumerate(partes):
        if t.startswith("<"):
            dentro += t.startswith("<a ") - (t == "</a>")
        elif not dentro:
            partes[i] = re.sub(r"\b([A-Z]{2}-\d{3})\b", lambda m: f'<a href="/certificacoes/{m[1].lower()}/">{m[1]}</a>' if m[1] in POR else m[1], t)
    return "".join(partes)

def tabela_idioma(pt):
    linhas = "".join(f'<tr><th>{c["codigo"]}</th><td>{e(c["nomePt"])}</td><td>{c["nivel"]}</td></tr>' for c in CERTS if (c["ptbr"] is True) == pt)
    return f'<div class="table-wrap"><table class="tbl"><thead><tr><th>Prova</th><th>Nome</th><th>Nível</th></tr></thead><tbody>{linhas}</tbody></table></div>'

def preenche(txt):
    n = sum(c["ptbr"] is True for c in CERTS)
    for k, v in (("N_PT", n), ("N_TOTAL", len(CERTS)), ("N_EN", len(CERTS) - n), ("TABELA_PT", tabela_idioma(True)), ("TABELA_EN", tabela_idioma(False))):
        txt = txt.replace("{{" + k + "}}", str(v))
    return txt

def cartao_artigo(a):
    return f'<a class="olink" href="/artigos/{a["slug"]}/"><b>{e(a["h1"])}</b><span>Ler o artigo →</span></a>'

def artigos_da_cert(c):
    xs = [a for a in ARTIGOS if c["codigo"] in a["certs"]][:3]
    if not xs: return ""
    return f'''        <section id="artigos" class="block reveal"><h2>Artigos sobre este assunto</h2><div class="links">{"".join(map(cartao_artigo, xs))}</div></section>'''

def pagina_artigo(a):
    url = f"{DOMINIO}/artigos/{a['slug']}/"
    capa = f"/assets/og/{a['certs'][0].lower()}.jpg"
    ld = {"@type": "Article", "@id": url + "#artigo", "headline": a["h1"], "description": a["desc"], "url": url, "mainEntityOfPage": url,
          "image": DOMINIO + capa, "inLanguage": "pt-BR", "datePublished": a["data"], "dateModified": a.get("revisado", a["data"]),
          "author": {"@id": f"{DOMINIO}/#raphael"}, "publisher": {"@id": f"{DOMINIO}/#raphael"}, "isPartOf": {"@id": f"{DOMINIO}/#site"}}
    bc = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
        {"@type": "ListItem", "position": 2, "name": "Artigos", "item": f"{DOMINIO}/artigos/"},
        {"@type": "ListItem", "position": 3, "name": a["h1"], "item": url}]}
    corpo = "".join(f'<section class="block"><h2>{e(t)}</h2>{linka_codigos(preenche(h))}</section>' for t, h in a["secoes"])
    perg = "".join(f"<h3>{e(q)}</h3><p>{linka_codigos(e(r))}</p>" for q, r in a["perguntas"])
    fontes = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(n)} (Microsoft Learn) ↗</a></li>' for n, u in a["fontes"])
    guias = "".join(card_cert(POR[x]) for x in a["certs"] if x in ATIVAS)
    outros = "".join(cartao_artigo(x) for x in ARTIGOS if x is not a)
    html = head(a["titulo"], a["desc"], f"/artigos/{a['slug']}/", '<link rel="stylesheet" href="/assets/artigos.css">\n  ' + ld_script(PESSOA, SITE_LD, ld, bc), imagem=capa)
    return html + f"""
  <main id="topo" class="artigo">
    <section class="hero hero-guide">
      <nav class="crumbs" aria-label="Você está em"><a href="/">Início</a><span>/</span><a href="/artigos/">Artigos</a></nav>
      <h1>{e(a['h1'])}</h1>
      <p class="muted">Por <a href="/sobre/" rel="author">Raphael Barreto</a> · Atualizado em <time datetime="{a.get('revisado', a['data'])}">{data_br(a.get('revisado', a['data']))}</time></p>
    </section>
    <div class="art-corpo">
      <section class="block art-resposta"><h2>Resposta rápida</h2><p>{linka_codigos(preenche(e(a['resposta'])))}</p></section>
      {corpo}
      <section class="block"><h2>Perguntas frequentes</h2>{perg}</section>
      {f'<section class="block"><h2>Fontes oficiais</h2><ul>{fontes}</ul><p class="muted small">As regras podem mudar. Confira no Microsoft Learn antes de agendar.</p></section>' if fontes else ''}
      <section class="block"><h2>Leia também</h2><div class="links">{outros}</div></section>
    </div>
    <section class="section"><header class="section-head"><h2>Guias citados neste artigo</h2></header><div class="cgrid">{guias}</div></section>
{lead_form('Receba os próximos <span class="grad">cupons</span>.', 'Entre na lista para receber cupons dos simulados e avisos de novidades.')}
  </main>""" + rodape(["social.js"])

def pagina_artigos():
    url = f"{DOMINIO}/artigos/"
    tit, desc = "Artigos sobre certificações Microsoft em português", "Artigos simples sobre certificações Microsoft: qual prova fazer, nota mínima, renovação, provas em português e provas encerradas."
    ld = {"@type": "CollectionPage", "@id": url + "#pagina", "url": url, "name": tit, "description": desc, "inLanguage": "pt-BR", "isPartOf": {"@id": f"{DOMINIO}/#site"},
          "hasPart": [{"@type": "Article", "headline": a["h1"], "url": f"{url}{a['slug']}/"} for a in ARTIGOS]}
    bc = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"}, {"@type": "ListItem", "position": 2, "name": "Artigos", "item": url}]}
    lista = "".join(f'<article class="block"><h2><a href="/artigos/{a["slug"]}/">{e(a["h1"])}</a></h2><p>{e(a["desc"])}</p><p><a class="guide-link" href="/artigos/{a["slug"]}/" aria-label="Ler: {e(a["h1"])}">Ler o artigo →</a></p></article>' for a in ARTIGOS)
    return head(tit, desc, "/artigos/", '<link rel="stylesheet" href="/assets/artigos.css">\n  ' + ld_script(PESSOA, SITE_LD, ld, bc)) + f"""
  <main id="topo" class="artigo">
    <section class="hero hero-guide">
      <nav class="crumbs" aria-label="Você está em"><a href="/">Início</a><span>/</span><b>Artigos</b></nav>
      <h1>Artigos sobre <span class="grad">certificações Microsoft</span></h1>
      <p class="lead">Respostas simples para escolher a prova, estudar e manter sua certificação.</p>
    </section>
    <div class="art-corpo">{lista}</div>
{lead_form('Receba os próximos <span class="grad">cupons</span>.', 'Entre na lista para receber cupons dos simulados e avisos de novidades.')}
  </main>""" + rodape([])

# ---------------------------------------------------------------- sobre
def pagina_sobre():
    url = f"{DOMINIO}/sobre/"
    tit = "Quem é Raphael Barreto: simulados Microsoft"
    desc = "Conheça Raphael Barreto: 21 anos de TI, instrutor no SENAI-RJ, Microsoft Certified Educator e autor de simulados Microsoft em português."
    ld = {"@type": "ProfilePage", "@id": url + "#pagina", "url": url, "name": tit, "description": desc, "inLanguage": "pt-BR",
          "isPartOf": {"@id": f"{DOMINIO}/#site"}, "mainEntity": {"@id": f"{DOMINIO}/#raphael"}}
    bc = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"}, {"@type": "ListItem", "position": 2, "name": "Sobre", "item": url}]}
    nomes = {"instagram": "Instagram", "linkedin": "LinkedIn", "youtube": "YouTube", "udemy": "Udemy"}
    perfis = "".join(f'<a class="olink" href="{u}" target="_blank" rel="me noopener"><b>{next((n for k, n in nomes.items() if k in u), "Perfil")}</b><span>Abrir perfil ↗</span></a>' for u in PERFIS)
    livres = "".join(f'<a class="olink" href="/simulado-{c.lower()}/"><b>Simulado grátis {c}</b><span>{len(q)} questões com explicação →</span></a>' for c, q in SIMULADOS_GRATIS.items())
    return head(tit, desc, "/sobre/", '<link rel="stylesheet" href="/assets/artigos.css">\n  ' + ld_script(PESSOA, SITE_LD, ld, bc), imagem="/assets/raphael-og.jpg").replace('property="og:type" content="article"', 'property="og:type" content="profile"') + f"""
  <main id="topo" class="artigo">
    <section class="hero hero-guide">
      <nav class="crumbs" aria-label="Você está em"><a href="/">Início</a><span>/</span><b>Sobre</b></nav>
      <img class="sobre-foto" src="/assets/raphael-300.webp" alt="Foto de Raphael Barreto" width="150" height="150">
      <h1>Raphael Barreto</h1>
      <p class="lead">Ajudo você a estudar para certificações Microsoft em português.</p>
      <div class="chips"><span class="chip"><i class="dot ms"></i>Microsoft Certified Educator</span><span class="chip"><i class="dot aws"></i>AWS Academy Educator</span><span class="chip">21 anos de TI</span></div>
    </section>
    <div class="art-corpo">
      <section class="block"><h2>Minha história</h2><p>Trabalho com TI há 21 anos e sou instrutor no SENAI-RJ (FIRJAN). Sou formado em Sistemas de Informação e tenho pós-graduação em Educação a Distância pela UFF.</p><p>Tenho 20+ certificações. Uso essa experiência para ajudar quem quer passar em uma prova.</p></section>
      <section class="block"><h2>O que eu faço aqui</h2><ul><li><b>Simulados:</b> questões em português, com a explicação de cada alternativa.</li><li><b>Guias:</b> {len(CERTS)} certificações Microsoft, com o que cai e um plano de estudo.</li><li><b>Artigos:</b> respostas simples sobre provas, notas e renovação.</li></ul><p>A meta é ter simulados em português para todas as certificações Microsoft. <a href="/certificacoes/">Ver as certificações</a>.</p></section>
      <section class="block"><h2>Como eu ensino</h2><p>Você não precisa decorar o gabarito. A ideia é entender por que cada alternativa está certa ou errada.</p></section>
      <section class="block"><h2>De onde vêm as informações</h2><p>Os assuntos e os pesos das provas vêm dos guias oficiais da Microsoft. Cada guia tem os links para você conferir.</p><p>Este site é independente e não é da Microsoft. Datas, idiomas e regras podem mudar.</p><p>Achou um erro? Me avise por uma das redes abaixo.</p></section>
      <section class="block"><h2>Treine de graça</h2><div class="links">{livres}</div></section>
      <section class="block"><h2>Onde me encontrar</h2><div class="links sobre-redes">{perfis}</div></section>
    </div>
{lead_form('Receba os próximos <span class="grad">cupons</span>.', 'Entre na lista para receber cupons dos simulados e avisos de novidades.')}
  </main>""" + rodape([])

# ---------------------------------------------------------------- privacidade
PRIVACIDADE_DATA = "2026-12-03"   # troque quando mudar o texto abaixo
def pagina_privacidade():
    url = f"{DOMINIO}/privacidade/"
    tit, desc = "Política de privacidade · Raphael Barreto", "Veja quais dados este site guarda, para que servem, quem ajuda a guardá-los e como pedir para ver, corrigir ou apagar os seus."
    ld = {"@type": "WebPage", "@id": url + "#pagina", "url": url, "name": tit, "description": desc, "inLanguage": "pt-BR", "dateModified": PRIVACIDADE_DATA, "isPartOf": {"@id": f"{DOMINIO}/#site"}}
    bc = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"}, {"@type": "ListItem", "position": 2, "name": "Privacidade", "item": url}]}
    canais = " ou ".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for k, n in (("instagram", "Instagram"), ("linkedin", "LinkedIn")) for u in PERFIS if k in u)
    secoes = [
        ("Em resumo", "<ul><li>Você pode usar o site sem se cadastrar.</li><li>Seu contato só é guardado se você entrar na lista de cupons.</li><li>O Google Analytics só liga se você aceitar.</li><li>Eu não vendo seus dados.</li></ul>"),
        ("Quem cuida dos dados", f"<p>Raphael Barreto, autor deste site. Para falar sobre privacidade, mande uma mensagem pelo {canais}.</p>"),
        ("Quais dados são guardados", """<div class="table-wrap"><table class="tbl"><thead><tr><th>Quando você…</th><th>O site guarda</th><th>Para quê</th></tr></thead><tbody>
<tr><th>Entra na lista de cupons</th><td>Nome, WhatsApp ou e-mail, provas de interesse, página usada, de onde você veio, data e código do aparelho</td><td>Enviar cupons e novidades</td></tr>
<tr><th>Comenta</th><td>Nome, comentário, data e código do aparelho</td><td>Mostrar o comentário depois de aprovado e evitar abuso</td></tr>
<tr><th>Curte, salva ou compartilha</th><td>A certificação, a ação, a rede escolhida, a data e o código do aparelho</td><td>Contar as ações e evitar abuso</td></tr>
<tr><th>Aceita a medição</th><td>Páginas vistas, cliques e dados do navegador, no Google Analytics</td><td>Saber quais páginas ajudam mais</td></tr>
</tbody></table></div><p>O código do aparelho é um número sorteado pelo site. Ele não mostra seu nome, mas pode ligar ações feitas no mesmo navegador. Se você entrar na lista ou comentar, ele fica junto do nome que você informou.</p><p>O simulado grátis não pede cadastro.</p>"""),
        ("Por que o site pode usar esses dados", "<p><b>Lista de cupons e medição:</b> porque você autorizou. Você pode voltar atrás quando quiser.</p><p><b>Comentários, curtidas e proteção contra abuso:</b> para fazer funcionar o que você pediu e manter o site seguro.</p>"),
        ("O que fica no seu navegador", "<p>O site guarda no seu navegador: sua escolha sobre a medição, o código do aparelho, curtidas, certificações salvas, seu nome e seus comentários, e os stories que você já viu.</p><p>Os cookies do Google Analytics só são criados se você aceitar. Para mudar sua escolha, use <b>Preferências de cookies</b>, no fim da página.</p><p>Você também pode apagar tudo isso nas configurações do seu navegador.</p>"),
        ("Quem ajuda a manter o site", """<ul><li><b>GitHub:</b> hospeda as páginas.</li><li><b>Supabase:</b> guarda a lista, os comentários e as contagens.</li><li><b>Google Fonts:</b> envia as letras usadas no site.</li><li><b>Google Analytics:</b> mede as visitas, só com sua permissão.</li></ul><p>Esses serviços podem receber dados técnicos, como o endereço IP, e guardar dados fora do Brasil. Cada um segue a própria política de privacidade.</p><p>Os links da Udemy, da Microsoft e das redes sociais abrem outros sites, com regras próprias.</p>"""),
        ("Por quanto tempo", "<p><b>Lista de cupons:</b> até você pedir para sair e apagar seus dados.</p><p><b>Comentários, curtidas e outras ações:</b> enquanto forem úteis para o site ou até você pedir para apagar.</p>"),
        ("Seus direitos", f"<p>Pela Lei Geral de Proteção de Dados (LGPD), você pode pedir para:</p><ul><li>saber se seus dados estão aqui e ver quais são;</li><li>corrigir dados errados;</li><li>apagar seus dados;</li><li>receber seus dados para levar a outro serviço;</li><li>sair da lista e retirar sua autorização;</li><li>saber com quem os dados foram compartilhados.</li></ul><p>Mande uma mensagem pelo {canais}. Para achar seus dados, vou precisar do contato que você cadastrou. Você também pode reclamar na <a href=\"https://www.gov.br/anpd/pt-br\" target=\"_blank\" rel=\"noopener\">ANPD</a>, o órgão que cuida da proteção de dados no Brasil.</p>"),
        ("Mudanças nesta página", "<p>Se algo mudar no site, atualizo este texto e a data no topo.</p>"),
    ]
    corpo = "".join(f'<section class="block"><h2>{t}</h2>{h}</section>' for t, h in secoes)
    return head(tit, desc, "/privacidade/", '<link rel="stylesheet" href="/assets/artigos.css">\n  ' + ld_script(PESSOA, SITE_LD, ld, bc)).replace('property="og:type" content="article"', 'property="og:type" content="website"').replace('href="#alerta"', 'href="/#alerta"') + f"""
  <main id="topo" class="artigo">
    <section class="hero hero-guide">
      <nav class="crumbs" aria-label="Você está em"><a href="/">Início</a><span>/</span><b>Privacidade</b></nav>
      <h1>Política de privacidade</h1>
      <p class="lead">Quais dados este site guarda, para que servem e como apagar os seus.</p>
      <p class="muted">Atualizado em <time datetime="{PRIVACIDADE_DATA}">{data_br(PRIVACIDADE_DATA)}</time></p>
    </section>
    <div class="art-corpo">{corpo}</div>
  </main>""" + rodape([])

# ---------------------------------------------------------------- escrita
PACOTES = {"home": ["style", "guia", "efeitos", "stories", "social"], "guia": ["style", "guia", "efeitos", "social"],
           "artigos": ["style", "guia", "efeitos", "social", "artigos"], "simulado": ["style", "guia", "efeitos", "social", "simulado"]}
_FONTES = re.compile(r'<link href="(https://fonts\.googleapis\.com/css2[^"]+)" rel="stylesheet">')
_UM = r'<link rel="stylesheet" href="/assets/[\w-]+\.css(?:\?v=\w+)?">'
_CSS = re.compile(_UM + r'(?:\s*' + _UM + ')*')
_DENTRO = re.compile(r'<style id="pacote">.*?</style>', re.S)
_SCRIPTS = re.compile(r'<script(?: defer)? src="/assets/[\w-]+\.js"></script>(?:\s*<script(?: defer)? src="/assets/[\w-]+\.js"></script>)*')
_pacotes = {}

def carregador(lista):
    """Baixa os scripts, em ordem, só depois que a tela apareceu. No fim avisa com o evento rb:pronto."""
    return ('<script id="carrega">(function(l){var f=0;function vai(){if(f)return;f=1;var n=l.length;l.forEach(function(u){var s=document.createElement("script");'
            's.src=u;s.async=false;s.onload=s.onerror=function(){--n||dispatchEvent(new Event("rb:pronto"))};document.body.appendChild(s)})}'
            'requestAnimationFrame(function(){setTimeout(vai,0)});setTimeout(vai,1500)})(' + json.dumps(lista, separators=(",", ":")) + ')</script>')

def pacote(nome):
    """Junta os estilos que a página usa, sem comentários, para ir dentro do próprio HTML."""
    if nome not in _pacotes:
        t = "\n".join(open(os.path.join(SITE, "assets", n + ".css"), encoding="utf-8").read() for n in PACOTES[nome])
        t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
        _pacotes[nome] = re.sub(r"\n\s*", "\n", t).strip()
    return f'<style id="pacote">{_pacotes[nome]}</style>'

def acelera(html, nome=None):
    """Estilo dentro da página, fontes que não travam a página e scripts adiados."""
    nome = nome or next((n for n in ("artigos", "simulado") if f"/assets/{n}.css" in html), "guia")
    html = (_DENTRO if _DENTRO.search(html) else _CSS).sub(lambda m: pacote(nome), html, count=1)
    if '<style id="pacote">' not in html: return html
    html = _FONTES.sub(lambda m: f'<link href="{m[1]}" rel="stylesheet" media="print" onload="this.media=\'all\'">', html)
    return _SCRIPTS.sub(lambda m: carregador(re.findall(r'src="(/assets/[\w-]+\.js)"', m[0])), html, count=1)

def grava(rel, conteudo):
    if rel.endswith(".html"): conteudo = acelera(conteudo)
    p = os.path.join(SITE, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(conteudo)

def atalho(destino):
    return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Redirecionando…</title><link rel="canonical" href="{DOMINIO}{destino}">
<script>location.replace("{destino}" + location.search + location.hash);</script>
<meta http-equiv="refresh" content="0;url={destino}"></head><body><a href="{destino}">Continuar</a></body></html>
"""

# ---------------------------------------------------------------- página inicial
def dados_site():
    """Lê site/assets/dados.js com o Node."""
    js = ("global.window={};const fs=require('fs');eval(fs.readFileSync(process.argv[1],'utf8'));"
          "process.stdout.write(JSON.stringify({s:window.SITE,l:window.SIMULADOS,d:window.DEPOIMENTOS,n:window.NUMEROS_UDEMY}))")
    r = subprocess.run(["node", "-e", js, os.path.join(SITE, "assets", "dados.js")], capture_output=True, check=True)
    return json.loads(r.stdout.decode("utf-8"))

def mil(n): return f"{n:,}".replace(",", ".")

def pagina_inicial():
    """Escreve simulados, depoimentos e números dentro do index.html (entre os marcadores gerar:).
    O app.js redesenha tudo no navegador; cupom e preço ficam só lá, porque vencem."""
    d = dados_site()
    ms = [x for x in d["l"] if x["trilha"] == "microsoft"]
    questoes = sum(c.get("questoes", 0) for x in ms if x["status"] == "disponivel" for c in x["cursos"])
    cards = ""
    for x in ms:
        pronto = x["status"] == "disponivel"
        meta = vols = ""
        livre = f'<a class="guide-link" href="{x["simuladoGratis"]}">📝 Fazer o simulado grátis →</a>' if x.get("simuladoGratis") else ""
        if pronto:
            meta = f'<div class="meta"><span><b>{mil(sum(c.get("questoes", 0) for c in x["cursos"]))}</b> questões</span></div>'
            vols = "".join(f'<a class="vol{" main" if i == 0 else ""}" href="{e(c["url"])}" target="_blank" rel="noopener"><span>{e(c["rotulo"])}</span></a>' for i, c in enumerate(x["cursos"]))
            vols = f'<div class="vols">{vols}</div>'
        cards += (f'<article class="card{"" if pronto else " soon"}" id="{x["id"]}"><div class="card-top"><span class="code">{x["codigo"]}</span>'
                  f'{"" if pronto else "<span class=" + chr(34) + "tag soon" + chr(34) + ">Em breve na Udemy</span>"}</div>'
                  f'<div><h3>{e(x["nome"])}</h3><p class="desc">{e(x["resumo"])}</p></div>{meta}'
                  f'<a class="guide-link" href="/certificacoes/{x["id"]}/">Ver o guia da {x["codigo"]} →</a>{livre}{vols}</article>')
    reviews = "".join(f'<article class="review"><blockquote>“{e(r["texto"])}”</blockquote><footer>{e(r["nome"])} · {e(r["exame"])}</footer></article>'
                      for r in d["d"] if r.get("trilha") != "aws")
    p = os.path.join(SITE, "index.html")
    h = open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in h else "\n"
    def troca(nome, txt):
        nonlocal h
        h, n = re.subn(rf"(<!--gerar:{nome}-->).*?(<!--/gerar:{nome}-->)", lambda m: m.group(1) + txt + m.group(2), h, flags=re.S)
        assert n, f"marcador {nome} não encontrado"
    troca("cards", cards); troca("reviews", reviews)
    troca("artigos", "".join(map(cartao_artigo, ARTIGOS)))
    troca("guias", "".join(f'<a href="/certificacoes/{c["id"]}/"><b>{c["codigo"]}</b> {e(c["nomePt"])}</a> ' for c in CERTS))
    total = len(CERTS)
    for chave, n in (("alunos", d["s"]["stats"]["alunos"]), ("questoes", questoes), ("certificacoes", total)):
        h = re.sub(rf'(data-count="{chave}">)[\d.]+', rf"\g<1>{mil(n)}", h)
    h = re.sub(r"(nav-badge\">)\d+", rf"\g<1>{total}", h)
    h = re.sub(r"\b(as|das) \d+ certificações", rf"\1 {total} certificações", h)
    h = re.sub(r"ativas em [a-zç]+ de \d{4}", f"ativas em {ATUALIZADO}", h)
    h = acelera(h, "home")
    open(p, "w", encoding="utf-8", newline="").write(h)
    q = os.path.join(SITE, "assets", "dados.js")
    s = open(q, encoding="utf-8", newline="").read()
    open(q, "w", encoding="utf-8", newline="").write(re.sub(r"(certificacoes: )\d+( \})", rf"\g<1>{total}\2", s))

if __name__ == "__main__":
    dados = dict(atualizado=ATUALIZADO, trilhas={k: dict(nome=v[0], icone=v[1]) for k, v in TRILHAS.items()},
                 certificacoes=[{k: c[k] for k in ("codigo", "id", "nomePt", "nome", "trilha", "nivel", "status", "aposenta", "resumo", "minutos", "ptbr", "antes", "depois", "selo")} for c in CERTS])
    grava("assets/certificacoes.json", json.dumps(dados, ensure_ascii=False, separators=(",", ":")))
    grava("certificacoes/index.html", pagina_guia())
    for c in TODAS:
        grava(f"certificacoes/{c['id']}/index.html", pagina_cert(c))
        grava(f"{c['id']}/index.html", atalho(f"/certificacoes/{c['id']}/"))
    for cod in SIMULADOS_GRATIS:
        grava(f"simulado-{cod.lower()}/index.html", pagina_simulado(cod))
    grava("sobre/index.html", pagina_sobre())
    grava("privacidade/index.html", pagina_privacidade())
    grava("artigos/index.html", pagina_artigos())
    for a in ARTIGOS:
        grava(f"artigos/{a['slug']}/index.html", pagina_artigo(a))
    hoje = date.today().isoformat()
    urls = ["/", "/certificacoes/", "/artigos/", "/sobre/", "/privacidade/"] + [f"/artigos/{a['slug']}/" for a in ARTIGOS] + [f"/simulado-{cod.lower()}/" for cod in SIMULADOS_GRATIS] + [f"/certificacoes/{c['id']}/" for c in TODAS]
    grava("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"  <url><loc>{DOMINIO}{u}</loc><lastmod>{hoje}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    grava("robots.txt", "# raphaelbarreto.com.br\nUser-agent: *\nAllow: /\n\n# Parâmetros que só mudam a visão da mesma página\n"
          f"Disallow: /*?diag=\n\nSitemap: {DOMINIO}/sitemap.xml\n")
    erro = head("Página não encontrada · Raphael Barreto", "Esta página não existe. Veja os simulados e o guia das certificações Microsoft em português.", "/")
    erro = erro.replace('content="index, follow, max-image-preview:large, max-snippet:-1"', 'content="noindex"')
    erro = re.sub('<link rel="canonical"[^>]*>', '', erro)
    erro += """
  <main id="topo"><section class="hero hero-guide">
    <h1>Página não encontrada</h1>
    <p class="lead">O endereço mudou ou não existe mais. Escolha por onde continuar:</p>
    <div class="cta-row"><a class="btn btn-primary" href="/">Ver os simulados</a><a class="btn btn-ghost" href="/certificacoes/">Ver as certificações</a></div>
  </section></main>"""
    grava("404.html", erro.replace('href="#alerta"', 'href="/#alerta"') + rodape([]))
    pagina_inicial()
    print(f"OK: {len(CERTS)} páginas de certificação + guia + sitemap geradas em site/")
