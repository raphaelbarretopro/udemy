# -*- coding: utf-8 -*-
"""
Artigos do site (/artigos/<slug>/). Usado pelo gerar.py.
Campos: slug, titulo (Google), h1, desc, resposta (resumo no topo), secoes [(título, html)],
perguntas [(pergunta, resposta)], certs (guias relacionados), fontes [(nome, url)], data (AAAA-MM-DD).
Nos textos, códigos de exames (AZ-900) viram links sozinhos.
Marcadores: {{TABELA_PT}} e {{TABELA_EN}} são trocados pelas listas do gerador.
"""

ML = "https://learn.microsoft.com/en-us/credentials/"

ARTIGOS = [

dict(slug="az-900-ou-sc-900", data="2026-12-03",
    titulo="AZ-900 ou SC-900: qual fazer primeiro?",
    h1="AZ-900 ou SC-900: qual prova fazer primeiro?",
    desc="Veja a diferença entre a AZ-900 e a SC-900, o que cai em cada prova e qual fazer primeiro, conforme a área em que você quer trabalhar.",
    resposta="Quer trabalhar com nuvem, infraestrutura, programação ou dados? Comece pela AZ-900. Quer trabalhar com segurança, identidade ou proteção de dados? Comece pela SC-900. Nenhuma exige a outra.",
    secoes=[
        ("A diferença em uma tabela", """<div class="table-wrap"><table class="tbl"><thead><tr><th>Ponto</th><th>AZ-900</th><th>SC-900</th></tr></thead><tbody>
<tr><th>Assunto</th><td>Nuvem e serviços do Azure</td><td>Segurança, identidade e conformidade</td></tr>
<tr><th>Nível</th><td>Fundamentals</td><td>Fundamentals</td></tr>
<tr><th>Tempo de prova</th><td>45 minutos</td><td>45 minutos</td></tr>
<tr><th>Português do Brasil</th><td>Sim</td><td>Sim</td></tr>
<tr><th>Pré-requisito</th><td>Nenhum</td><td>Nenhum</td></tr>
<tr><th>Precisa renovar</th><td>Não</td><td>Não</td></tr></tbody></table></div>"""),
        ("O que cai na AZ-900", "<p>A AZ-900 mostra como a nuvem funciona. Ela tem três partes: conceitos de nuvem, arquitetura e serviços do Azure, e gerenciamento e governança.</p><p>Você aprende o que são regiões, máquinas virtuais, redes, armazenamento, custos e permissões.</p>"),
        ("O que cai na SC-900", "<p>A SC-900 mostra como a Microsoft protege pessoas, dispositivos e dados. Ela fala de Zero Trust, Microsoft Entra, Defender, Sentinel e Purview.</p><p>Ela não pede que você configure cada produto. Você precisa saber para que ele serve e quando usá-lo.</p>"),
        ("Quando escolher a AZ-900", "<ul><li>Você nunca usou a nuvem.</li><li>Você quer seguir para a AZ-104 ou a AZ-305.</li><li>Você trabalha com vendas, compras ou projetos que usam o Azure.</li></ul>"),
        ("Quando escolher a SC-900", "<ul><li>Você quer trabalhar com segurança ou identidade.</li><li>Você quer seguir para a SC-200, a SC-300 ou a SC-401.</li><li>Você já usa o Microsoft 365 e quer entender como protegê-lo.</li></ul>"),
        ("Dá para fazer as duas?", "<p>Sim. Alguns temas aparecem nas duas, como identidade, MFA e Zero Trust. Estudar uma ajuda na outra.</p><p>Antes de marcar a data, treine com o <a href=\"/simulado-az-900/\">simulado grátis da AZ-900</a> ou com o <a href=\"/simulado-sc-900/\">simulado grátis da SC-900</a>.</p>"),
    ],
    perguntas=[
        ("Preciso da AZ-900 para fazer a SC-900?", "Não. As duas provas são independentes."),
        ("Qual é a mais fácil?", "Depende da sua experiência. Quem conhece infraestrutura costuma se sentir mais à vontade na AZ-900. Quem conhece o Microsoft 365 e segurança, na SC-900."),
    ],
    certs=["AZ-900", "SC-900", "AZ-104", "SC-300"],
    fontes=[("Tempo e experiência de prova", ML + "support/exam-duration-exam-experience")]),

dict(slug="qual-certificacao-microsoft-fazer-primeiro", data="2026-12-03",
    titulo="Qual certificação Microsoft fazer primeiro em 2026?",
    h1="Qual certificação Microsoft fazer primeiro?",
    desc="Escolha sua primeira certificação Microsoft pela área: nuvem, IA, dados, segurança, Power Platform ou Microsoft 365. Com o próximo passo de cada uma.",
    resposta="Escolha pela área: AZ-900 para nuvem, AI-901 para IA, DP-900 para dados, SC-900 para segurança, PL-900 para Power Platform e AB-900 para Microsoft 365 e Copilot. Se ainda não sabe, a AZ-900 dá uma boa base.",
    secoes=[
        ("Escolha pela área", """<div class="table-wrap"><table class="tbl"><thead><tr><th>Você quer trabalhar com</th><th>Comece por</th><th>Próximo passo</th></tr></thead><tbody>
<tr><th>Nuvem e servidores</th><td>AZ-900</td><td>AZ-104</td></tr>
<tr><th>Inteligência artificial</th><td>AI-901</td><td>AI-103</td></tr>
<tr><th>Dados</th><td>DP-900</td><td>DP-300, DP-600 ou DP-700</td></tr>
<tr><th>Relatórios com Power BI</th><td>PL-900 ou DP-900</td><td>PL-300</td></tr>
<tr><th>Segurança</th><td>SC-900</td><td>SC-200, SC-300 ou SC-401</td></tr>
<tr><th>Aplicativos e automação</th><td>PL-900</td><td>AB-410</td></tr>
<tr><th>Microsoft 365 e Copilot</th><td>AB-900</td><td>MD-102, MS-700 ou AB-650</td></tr>
<tr><th>Usar IA no escritório</th><td>AB-730</td><td>AB-731</td></tr></tbody></table></div>"""),
        ("Preciso começar por uma Fundamentals?", "<p>Não. As provas Fundamentals, como a AZ-900, são opcionais. Elas ajudam quem está começando.</p><p>Se você já trabalha com o assunto, pode ir direto a uma prova Associate, como a AZ-104.</p>"),
        ("Três perguntas para decidir", "<ol><li><b>O que você já faz?</b> Escolha uma prova perto do seu trabalho. Você aprende mais rápido.</li><li><b>Que vaga você quer?</b> Olhe cinco vagas e anote quais certificações aparecem.</li><li><b>Quanto tempo você tem?</b> Uma Fundamentals é mais curta e serve para criar ritmo.</li></ol>"),
        ("Erros comuns", "<ul><li>Escolher só porque a prova está na moda.</li><li>Estudar com material de prova encerrada, como a AI-900.</li><li>Marcar a data sem fazer simulados.</li><li>Começar por uma Expert sem ler os pré-requisitos.</li></ul>"),
        ("Ainda tem dúvida?", "<p>Responda ao <a href=\"/certificacoes/#quiz\">teste Qual fazer?</a>. Ele indica uma prova conforme o seu perfil. Depois, treine com os simulados grátis da <a href=\"/simulado-az-900/\">AZ-900</a>, da <a href=\"/simulado-sc-900/\">SC-900</a> e da <a href=\"/simulado-ai-901/\">AI-901</a>.</p>"),
    ],
    perguntas=[
        ("Preciso saber programar?", "Para as provas Fundamentals, não. Para provas de desenvolvimento, como a AI-200 e a AB-400, sim."),
        ("Preciso de inglês?", "Muitas provas existem em português do Brasil. Confira o idioma no guia de cada prova."),
    ],
    certs=["AZ-900", "AI-901", "DP-900", "SC-900", "PL-900", "AB-900"],
    fontes=[]),

dict(slug="nota-minima-prova-microsoft", data="2026-12-03",
    titulo="Nota mínima da prova Microsoft: 700 é 70%?",
    h1="Nota mínima da prova Microsoft: como funciona o 700",
    desc="A nota para passar é 700 de 1000, mas isso não quer dizer 70% de acertos. Veja como a nota funciona, o tempo, o chute e quando refazer a prova.",
    resposta="Para passar, você precisa de 700 pontos em uma escala de 1 a 1000. Isso não significa acertar 70% das questões, porque a nota é ajustada pela dificuldade da prova.",
    secoes=[
        ("Por que 700 não é 70%", "<p>A Microsoft usa uma nota ajustada. O número de pontos para chegar a 700 muda com a dificuldade das questões.</p><p>Por isso, não dá para saber quantas questões você precisa acertar.</p>"),
        ("Chutar tira ponto?", "<p>Não. Resposta errada não tira pontos. Responda a todas as questões, mesmo sem certeza.</p><p>Em muitas questões com várias partes, cada parte certa vale um ponto. Assim, você pode ganhar parte da nota.</p>"),
        ("Há questões que não valem nota?", "<p>Sim. Algumas são testes da Microsoft e não contam, mas você não sabe quais são. Responda a todas com atenção.</p>"),
        ("Quantas questões e quanto tempo", """<p>A maioria das provas tem entre 40 e 60 questões. Esse número pode mudar.</p><div class="table-wrap"><table class="tbl"><thead><tr><th>Prova</th><th>Tempo para responder</th><th>Tempo total no lugar</th></tr></thead><tbody>
<tr><th>Fundamentals</th><td>45 minutos</td><td>65 minutos</td></tr>
<tr><th>Associate e Expert, sem laboratório</th><td>100 minutos</td><td>120 minutos</td></tr>
<tr><th>Associate e Expert, que podem ter laboratório</th><td>120 minutos</td><td>140 minutos</td></tr></tbody></table></div><p>O tempo total inclui instruções e termos. Confira o tempo da sua prova no guia dela.</p>"""),
        ("Quando sai o resultado", "<p>Na maioria das provas, a nota sai em minutos. Provas com laboratório podem levar cerca de 30 minutos.</p><p>O relatório mostra a nota e um gráfico por assunto. Ele não mostra quais questões você errou.</p>"),
        ("Não passei. Quando posso refazer?", "<ul><li><b>Segunda tentativa:</b> depois de 24 horas.</li><li><b>Próximas tentativas:</b> depois de 14 dias cada.</li><li><b>Limite:</b> 5 tentativas da mesma prova em 12 meses.</li></ul><p>Antes de tentar de novo, estude os assuntos com a barra menor no relatório.</p>"),
    ],
    perguntas=[
        ("Posso consultar o Microsoft Learn na prova?", "Nas provas Associate e Expert baseadas em função, sim. Nas provas Fundamentals, não. Não há tempo extra para isso."),
        ("Posso fazer uma pausa?", "Sim, na maioria das provas, mas o relógio continua correndo. Você não pode voltar às questões que já viu antes da pausa."),
    ],
    certs=["AZ-900", "SC-900", "AI-901", "AZ-104"],
    fontes=[("Notas e relatórios", ML + "certifications/exam-scoring-reports"), ("Tempo e experiência de prova", ML + "support/exam-duration-exam-experience"), ("Regras para refazer", ML + "support/retake-policy")]),

dict(slug="como-renovar-certificacao-microsoft", data="2026-12-03",
    titulo="Como renovar a certificação Microsoft de graça",
    h1="Como renovar sua certificação Microsoft de graça",
    desc="Veja quais certificações Microsoft precisam de renovação, quando renovar, como fazer pelo Microsoft Learn e o que acontece se a prova for encerrada.",
    resposta="As certificações Associate, Expert e Specialty precisam de renovação. Ela é grátis, feita pela internet no Microsoft Learn e soma mais um ano. As Fundamentals não expiram.",
    secoes=[
        ("Quais precisam de renovação", """<div class="table-wrap"><table class="tbl"><thead><tr><th>Nível</th><th>Precisa renovar?</th><th>Exemplo</th></tr></thead><tbody>
<tr><th>Fundamentals</th><td>Não</td><td>AZ-900, SC-900 e AI-901</td></tr>
<tr><th>Associate</th><td>Sim</td><td>AZ-104 e PL-300</td></tr>
<tr><th>Specialty</th><td>Sim</td><td>AZ-140</td></tr>
<tr><th>Expert</th><td>Sim</td><td>AZ-305 e SC-100</td></tr></tbody></table></div>"""),
        ("Quando renovar", "<p>Você tem um prazo de seis meses para renovar. Passe na avaliação antes da data de vencimento.</p><p>O novo ano é somado à data de vencimento. Por isso, renovar cedo não faz você perder tempo.</p>"),
        ("Passo a passo", "<ol><li>Entre no seu perfil do Microsoft Learn.</li><li>Confira se ele está ligado ao seu perfil de certificação.</li><li>Abra a certificação e procure o botão de renovar.</li><li>Estude os módulos indicados.</li><li>Faça a avaliação.</li></ol>"),
        ("Como é a avaliação", "<p>Ela é curta, grátis e não tem fiscal. Você pode consultar materiais.</p><p>Você pode tentar quantas vezes precisar antes do vencimento. A partir da segunda tentativa, espere pelo menos 24 horas entre uma e outra.</p>"),
        ("E se a certificação vencer?", "<p>Ela passa para a parte de certificações antigas do seu histórico. Não deixe para o último dia: um problema de acesso pode fazer você perder o prazo.</p>"),
        ("E se a Microsoft encerrar a certificação?", "<p>Se você já passou, ela continua no seu histórico até vencer. Depois da data de encerramento, não dá mais para renovar.</p><p>Veja a lista em <a href=\"/artigos/certificacoes-microsoft-encerradas/\">certificações Microsoft encerradas</a>.</p>"),
    ],
    perguntas=[
        ("A AZ-900 expira?", "Não. Certificações Fundamentals, como a AZ-900, não expiram."),
        ("Preciso pagar para renovar?", "Não. A renovação pelo Microsoft Learn é grátis."),
    ],
    certs=["AZ-104", "AZ-305", "PL-300", "SC-100"],
    fontes=[("Renovar a certificação", ML + "certifications/renew-your-microsoft-certification"), ("Regras para refazer", ML + "support/retake-policy"), ("Encerramento de certificações", ML + "support/credential-retirement")]),

dict(slug="certificacoes-microsoft-encerradas", data="2026-12-03",
    titulo="Certificações Microsoft encerradas em 2026 e 2027",
    h1="Certificações Microsoft encerradas em 2026 e 2027",
    desc="Veja quais provas Microsoft acabaram em 2026, quais acabam em 2027 e qual prova estudar no lugar da AI-900, AZ-500, AZ-800, MS-102 e AZ-400.",
    resposta="Em 2026, a Microsoft encerrou provas como AI-900, AZ-500, AZ-800, AZ-801, PL-400 e MS-102. A AZ-400 e a MB-330 acabam em 1º de fevereiro de 2027.",
    secoes=[
        ("Provas que ainda vão acabar", """<div class="table-wrap"><table class="tbl"><thead><tr><th>Prova</th><th>Acaba em</th><th>O que olhar agora</th></tr></thead><tbody>
<tr><th>AZ-400</th><td>01/02/2027</td><td>AZ-401 (em beta)</td></tr>
<tr><th>MB-330</th><td>01/02/2027</td><td>AB-330 (em beta)</td></tr></tbody></table></div><p>Beta é uma versão de teste. Antes de escolher, veja se a prova está aberta e em que idioma.</p>"""),
        ("Provas que já acabaram em 2026", """<div class="table-wrap"><table class="tbl"><thead><tr><th>Prova</th><th>Acabou em</th><th>Prova atual da mesma área</th></tr></thead><tbody>
<tr><th>AI-900</th><td>30/06/2026</td><td>AI-901</td></tr>
<tr><th>AZ-500</th><td>31/08/2026</td><td>SC-500</td></tr>
<tr><th>AZ-800 e AZ-801</th><td>30/09/2026</td><td>AZ-802</td></tr>
<tr><th>PL-400</th><td>30/10/2026</td><td>AB-400</td></tr>
<tr><th>MS-102</th><td>30/11/2026</td><td>AB-650</td></tr></tbody></table></div><p>A prova da mesma área pode cobrar assuntos diferentes. Veja o guia antes de aproveitar material antigo.</p>"""),
        ("Já tenho uma certificação encerrada. E agora?", "<p>Você não perde a conquista. Ela continua ativa no seu histórico até a data de vencimento.</p><p>A diferença é que não dá para renovar depois do encerramento. Se a sua ainda vai acabar, renove antes, caso o botão já esteja disponível.</p>"),
        ("Estou estudando para a AZ-400. Continuo?", "<p>Se você está quase pronto e consegue fazer a prova antes de 01/02/2027, pode continuar. Se está no começo, compare com a AZ-401.</p><p>Deixe alguns dias de folga. Se não passar, você precisa esperar antes de tentar de novo.</p>"),
        ("Como não ser pego de surpresa", "<ul><li>Olhe a página oficial da prova antes de comprar um curso.</li><li>Veja a data do guia de estudo.</li><li>Prefira simulados feitos para o código atual da prova.</li></ul>"),
    ],
    perguntas=[
        ("A AI-900 ainda existe?", "Não. Ela foi encerrada em 30/06/2026. A prova atual é a AI-901."),
        ("A certificação encerrada ainda vale no currículo?", "Sim. Ela mostra o que você conquistou. Apenas deixe clara a data."),
    ],
    certs=["AI-901", "SC-500", "AZ-802", "AB-650", "AZ-401", "AB-330"],
    fontes=[("Provas encerradas", ML + "support/retired-certification-exams"), ("Encerramento de certificações", ML + "support/credential-retirement")]),

dict(slug="certificacoes-microsoft-em-portugues", data="2026-12-03",
    titulo="Certificações Microsoft em português: lista completa",
    h1="Certificações Microsoft em português: lista completa",
    desc="Lista das provas Microsoft disponíveis em português do Brasil e das que não têm português, com nível, tempo de prova e link para o guia de cada uma.",
    resposta="{{N_PT}} das {{N_TOTAL}} certificações Microsoft deste site têm prova em português do Brasil. As outras {{N_EN}} não têm português. Veja as listas abaixo.",
    secoes=[
        ("Provas em português do Brasil", "{{TABELA_PT}}"),
        ("Provas sem português", "<p>Estas provas não têm versão em português. A lista pode mudar, por isso confira antes de agendar.</p>{{TABELA_EN}}"),
        ("Como escolher o idioma", "<ol><li>Abra a página da prova no Microsoft Learn.</li><li>Veja os idiomas disponíveis.</li><li>Clique para agendar.</li><li>Escolha o idioma durante o agendamento.</li></ol>"),
        ("Dicas para fazer em português", "<ul><li>Aprenda os nomes em inglês também. Alguns produtos não são traduzidos.</li><li>Faça simulados em português para treinar o ritmo.</li><li>Leia a pergunta inteira antes das alternativas.</li></ul><p>Comece pelos simulados grátis da <a href=\"/simulado-az-900/\">AZ-900</a>, da <a href=\"/simulado-sc-900/\">SC-900</a> ou da <a href=\"/simulado-ai-901/\">AI-901</a>.</p>"),
    ],
    perguntas=[
        ("A prova em português é mais fácil?", "Não. O conteúdo cobrado é o mesmo. Muda só o idioma."),
        ("A AZ-104 tem português?", "Sim. A AZ-104 está na lista de provas em português do Brasil."),
    ],
    certs=["AZ-900", "SC-900", "AI-901", "AZ-104", "PL-300"],
    fontes=[("Certificações no Microsoft Learn", ML + "browse/")]),

]
