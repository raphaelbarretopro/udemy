# -*- coding: utf-8 -*-
"""
Continuação do conteudo_extra.py (mesmos campos e mesmas regras).
Baseado nas habilidades medidas publicadas pela Microsoft para cada exame.
"""

EXTRA2 = {

"DP-800": dict(
    semanas=[
        ("Objetos de banco e T-SQL avançado", "Tabelas, índices e columnstore; tabelas temporais, ledger, em memória e de grafo; colunas JSON, restrições e particionamento. Views, funções, procedures e gatilhos. CTEs, funções de janela, JSON, expressões regulares e comparação aproximada de textos.",
         "Crie um banco gratuito de teste, monte uma tabela temporal e escreva três consultas com CTE e função de janela sobre ela."),
        ("Segurança e desempenho", "Always Encrypted, mascaramento dinâmico, segurança em nível de linha (RLS), permissões, auditoria e acesso sem senha. Níveis de isolamento, planos de execução, DMVs, Query Store, bloqueios e deadlocks.",
         "Aplique RLS em uma tabela de vendas e confira o resultado com dois usuários. Depois, compare no Query Store uma consulta antes e depois de criar um índice."),
        ("CI/CD e integração com o Azure", "SQL Database Projects, testes, controle de versão, pull requests, segredos e desvio de esquema (schema drift). Data API builder com REST e GraphQL, CDC, Change Tracking e change event streaming.",
         "Coloque um projeto de banco no Git, mude uma coluna e gere o script de implantação. Em seguida, exponha uma tabela com o Data API builder."),
        ("IA dentro do banco", "Modelos externos, divisão do texto em partes (chunks), embeddings, tipo VECTOR, busca exata (ENN) e aproximada (ANN), busca textual, semântica e híbrida, RRF e RAG com sp_invoke_external_rest_endpoint. GitHub Copilot e servidores MCP.",
         "Desenhe o caminho de uma pergunta no RAG: gerar o embedding, buscar os trechos, montar o prompt, chamar o modelo e ler a resposta."),
    ],
    confusoes=[
        ("ENN x ANN", "ENN compara a pergunta com todos os vetores: é exata, mas pode ser lenta com muitos dados. ANN usa um índice vetorial: é mais rápida e aceita uma pequena perda de precisão."),
        ("Mascaramento dinâmico x Always Encrypted", "O mascaramento só esconde parte do valor na exibição; o dado continua legível no banco. O Always Encrypted mantém o dado cifrado e as chaves do lado do cliente."),
        ("CDC x Change Tracking", "O CDC guarda os valores que mudaram. O Change Tracking informa quais linhas mudaram, sem guardar o histórico dos valores."),
        ("Busca textual x busca vetorial x híbrida", "A textual procura palavras. A vetorial procura significados parecidos. A híbrida junta as duas, e o RRF combina as posições de cada lista."),
        ("CTE x tabela temporal", "A CTE existe só durante um comando. A tabela temporal com versão do sistema guarda o histórico das linhas ao longo do tempo."),
    ],
    vale="Vale a pena para quem já escreve T-SQL no trabalho e quer levar IA ao banco de dados: embeddings, busca inteligente e RAG. Para quem cuida de backup, alta disponibilidade e operação do banco, a DP-300 combina mais. Quem nunca usou SQL deve começar pela DP-900.",
    compara=("DP-300", "DP-800 ou DP-300: qual escolher?", [
        "A DP-800 é para quem desenvolve: modela tabelas, escreve T-SQL, publica mudanças com CI/CD e cria recursos de IA sobre os dados.",
        "A DP-300 é para quem administra: configura o Azure SQL, cuida da segurança, monitora, automatiza tarefas e planeja recuperação de desastres.",
        "Há temas em comum, como segurança e desempenho de consultas. Se o seu dia é programar, comece pela DP-800. Se é manter o banco no ar, comece pela DP-300.",
    ]),
    dica="Nas questões de IA, descubra primeiro o que o cenário pede: palavra exata, significado parecido ou os dois. Isso já aponta o tipo de busca.",
),

"AZ-140": dict(
    semanas=[
        ("Rede e armazenamento", "Capacidade de rede, RDP Shortpath, RDP Multipath, QoS e Private Link. Azure Files e Azure NetApp Files para os perfis dos usuários.",
         "Desenhe o caminho da conexão de um usuário até o host de sessão e marque onde entram o Private Link, o NSG e o Azure Firewall."),
        ("Pools de hosts e imagens", "Pools em grupo e pessoais, licenciamento, tamanho das máquinas, criação pelo portal e por Bicep. Imagens com o Azure VM Image Builder e o Azure Compute Gallery.",
         "Crie um pool de teste com um host pequeno, publique a área de trabalho e apague tudo no fim para não gerar custo."),
        ("Identidade e segurança", "AD DS, Microsoft Entra ID e Microsoft Entra Domain Services; RBAC, Acesso Condicional, MFA, logon único. Defender for Cloud, Defender for Endpoint, Bastion, acesso JIT e Trusted Launch.",
         "Monte uma tabela com os três cenários de identidade e, para cada um, escreva o que o host de sessão precisa ter."),
        ("Perfis, aplicativos e experiência", "FSLogix (contêiner de perfil, ODFC, Cloud Cache e mascaramento de apps), clientes, redirecionamento, propriedades RDP, RemoteApp, App attach, Microsoft 365, OneDrive e Teams.",
         "Publique um aplicativo como RemoteApp e veja a diferença em relação à área de trabalho completa."),
        ("Operação e simulados", "Monitoramento, dimensionamento automático, atualizações de imagens, backup e recuperação. Revise a infraestrutura, que é a parte de maior peso.",
         "Faça simulados completos e revise no portal cada configuração que você errou."),
    ],
    confusoes=[
        ("Pool em grupo x pool pessoal", "No pool em grupo, vários usuários dividem os hosts. No pessoal, cada usuário tem a sua própria máquina."),
        ("Contêiner de perfil x contêiner ODFC", "O contêiner de perfil do FSLogix guarda o perfil completo do usuário. O ODFC guarda só os dados do Microsoft 365, como o cache do Outlook."),
        ("App attach x RemoteApp", "App attach entrega o aplicativo ao host sem instalá-lo na imagem. RemoteApp é a forma de mostrar ao usuário só o aplicativo, sem a área de trabalho."),
        ("RDP Shortpath x Private Link", "O Shortpath cria um caminho UDP mais direto para a sessão. O Private Link leva o acesso ao serviço por um endereço privado."),
        ("Start VM on Connect x dimensionamento automático", "Start VM on Connect liga a máquina quando o usuário se conecta. O dimensionamento automático liga e desliga hosts conforme horário e uso."),
    ],
    vale="Vale a pena para quem entrega ou vai entregar áreas de trabalho virtuais com o Azure Virtual Desktop. É uma prova profunda em um só produto: se você ainda não administra máquinas virtuais, redes e identidade no Azure, faça a AZ-104 antes.",
    compara=("MD-102", "AZ-140 ou MD-102: qual combina com você?", [
        "A AZ-140 trata de áreas de trabalho que rodam no Azure: pools de hosts, imagens, perfis FSLogix e publicação de aplicativos.",
        "A MD-102 trata dos dispositivos dos usuários: computadores, celulares e Cloud PCs gerenciados com o Microsoft Intune.",
        "Quem cuida da experiência completa do usuário aproveita as duas. Se a empresa usa notebooks comuns, comece pela MD-102; se usa desktops virtuais no Azure, vá para a AZ-140.",
    ]),
    dica="Identifique logo três dados do cenário: pool em grupo ou pessoal, onde está a identidade e onde ficam os perfis. Eles eliminam boa parte das alternativas.",
),

"MB-230": dict(
    semanas=[
        ("Casos e base de conhecimento", "Criação e atualização automática de registros, resolução de casos, funções de segurança, linha do tempo. Artigos de conhecimento, traduções, fontes externas e sugestões de IA.",
         "Em um ambiente de avaliação, crie um caso, vincule um artigo de conhecimento e encerre o caso."),
        ("SLAs, colaboração e Copilot", "Itens e KPIs de SLA, avisos, ações com Power Automate e cronômetro no formulário. Integração com o Teams. Fazer uma pergunta, resumos, rascunho de resposta e agente de gerenciamento de casos.",
         "Configure um SLA de primeira resposta com um aviso antes do prazo e coloque o cronômetro no formulário do caso."),
        ("Roteamento e produtividade", "Fluxos de trabalho (workstreams), filas, perfis de capacidade, classificação, regras e roteamento por habilidade. Roteiros, macros, modelos de sessão, perfis de experiência e caixa de entrada.",
         "Crie uma fila e uma regra que envie para ela os casos de um assunto. Depois, adicione um roteiro com macro para o atendente."),
        ("Extensão e simulados", "Formulários, exibições, colunas, tabelas, relacionamentos, pesquisa do Dataverse, modelos de e-mail e pesquisas do Customer Voice.",
         "Dispare uma pesquisa do Customer Voice após fechar um caso. Em seguida, faça simulados e revise o gerenciamento de casos, que vale mais da metade da prova."),
    ],
    confusoes=[
        ("SLA x KPI de SLA", "O SLA é o conjunto de regras de atendimento. O KPI é o que se mede, como o tempo até a primeira resposta."),
        ("Roteiro x macro", "O roteiro (script) guia o atendente passo a passo. A macro executa ações repetidas com um clique."),
        ("Fila x fluxo de trabalho (workstream)", "O fluxo de trabalho define como um tipo de demanda entra e é tratado. A fila guarda e distribui os itens aos atendentes."),
        ("Perfil de capacidade x habilidade", "A capacidade limita quanto trabalho a pessoa recebe. A habilidade indica que tipo de trabalho ela sabe fazer."),
        ("Modelo de sessão x perfil de experiência", "O modelo de sessão define o que abre em um atendimento. O perfil de experiência reúne recursos, modelos e ferramentas para um grupo de atendentes."),
    ],
    vale="Vale a pena para consultores e administradores que configuram o Dynamics 365 Customer Service. Ela exige conhecer o produto por dentro, então reserve tempo para praticar em um ambiente de avaliação. Se você ainda não conhece Dataverse e apps baseados em modelo, a PL-900 ajuda como base.",
    compara=("AB-210", "MB-230 ou AB-210: qual a diferença?", [
        "A MB-230 trata do atendimento ao cliente: casos, base de conhecimento, SLAs, filas e roteamento no Dynamics 365 Customer Service.",
        "A AB-210 trata de vendas com IA: configurar o Dynamics 365 Sales, qualificar leads, pesquisar oportunidades e usar agentes de vendas.",
        "Escolha pela área em que você atua: suporte e atendimento apontam para a MB-230; vendas, para a AB-210.",
    ]),
    dica="Antes de escolher um recurso, veja quem será atendido por ele: o cliente, o atendente ou o supervisor. Os nomes são parecidos, mas o uso muda.",
),

"AI-103": dict(
    semanas=[
        ("Planejar e gerenciar no Foundry", "Escolha de modelos grandes, pequenos e multimodais; implantação, cotas, limites e custo. Identidade gerenciada, rede privada, acesso sem chave, CI/CD, filtros de segurança e avaliação.",
         "Crie um projeto no Microsoft Foundry, implante um modelo e conecte um programa curto usando identidade, sem chave no código."),
        ("IA generativa e RAG", "Prompts, parâmetros, fluxos, RAG, avaliação de relevância e de informações inventadas, rastreamento, tokens e latência.",
         "Monte um RAG pequeno com poucos documentos e anote três perguntas em que ele acerta e três em que ele falha. Tente explicar o motivo."),
        ("Agentes", "Função, objetivo, memória, ferramentas, chamada de funções, vários agentes, aprovações e controle de acesso às ferramentas.",
         "Crie um agente que consulta documentos e chama uma função sua. Exija aprovação humana antes da ação."),
        ("Visão, texto, fala e extração", "Geração e edição de imagens e vídeos, perguntas sobre imagens, textos alternativos, análise de texto, tradução, fala e Azure Content Understanding.",
         "Extraia campos de um PDF e de uma imagem com o Content Understanding e compare os resultados."),
        ("Revisão e simulados", "Volte às duas áreas de maior peso: soluções generativas e agentes, e planejamento e gerenciamento.",
         "Faça simulados completos e, para cada erro, escreva qual requisito do cenário você deixou passar."),
    ],
    confusoes=[
        ("RAG x ajuste fino", "RAG entrega informação nova ao modelo no momento da pergunta. O ajuste fino ensina um comportamento ou formato por meio de exemplos."),
        ("Agente x fluxo fixo", "No fluxo, os passos já estão definidos. O agente escolhe passos e ferramentas para alcançar o objetivo."),
        ("Filtro de conteúdo x avaliação", "O filtro age durante o uso e pode bloquear conteúdo. A avaliação mede a qualidade e a segurança das respostas."),
        ("Injeção direta x indireta de prompt", "Na direta, o usuário escreve a instrução maliciosa. Na indireta, ela vem escondida em um documento, página ou imagem que a IA lê."),
        ("Modelo grande x modelo pequeno", "O grande costuma lidar melhor com tarefas complexas. O pequeno pode ser mais rápido e barato em tarefas simples."),
    ],
    vale="Vale a pena para desenvolvedores que criam aplicativos e agentes com o Microsoft Foundry. É bom já saber programar e entender o básico de identidade no Azure. Se IA ainda é novidade, comece pela AI-901.",
    compara=("AI-901", "AI-901 ou AI-103: qual fazer primeiro?", [
        "A AI-901 é de nível Fundamentals. Ela apresenta os conceitos de IA e o uso básico do Foundry.",
        "A AI-103 é de nível Associate. Ela cobra decisões de projeto, segurança, agentes, avaliação e integração com código.",
        "Quem está começando ganha tempo fazendo a AI-901 antes. Quem já desenvolve soluções de IA pode ir direto à AI-103.",
    ]),
    dica="Quando duas soluções funcionarem, escolha a que atende ao requisito extra do cenário: menor custo, acesso sem chave, rede privada ou aprovação humana.",
),

"AZ-700": dict(
    semanas=[
        ("Redes virtuais e DNS", "Endereços IP, sub-redes, delegação, peering, Azure Virtual Network Manager, rotas definidas pelo usuário, NAT Gateway, DNS público e privado e DNS Private Resolver.",
         "Crie duas redes virtuais, faça o peering e resolva um nome entre elas com uma zona DNS privada."),
        ("VPN, ExpressRoute e Virtual WAN", "VPN site a site e ponto a site, SKUs, autenticação, ExpressRoute, emparelhamentos, Global Reach, FastPath, redundância e hubs do Virtual WAN.",
         "Desenhe a ligação de uma matriz e duas filiais ao Azure com um caminho principal e um de reserva."),
        ("Entrega de aplicativos", "Load Balancer, Traffic Manager, Application Gateway e Front Door: uso, SKUs, regras e verificação de integridade.",
         "Monte uma tabela com camada de rede, alcance (regional ou global) e exemplo de uso de cada serviço."),
        ("Acesso privado e segurança", "Private Link, pontos de extremidade privados e de serviço, NSG, Azure Firewall, WAF e proteção contra DDoS.",
         "Crie um ponto de extremidade privado para uma conta de armazenamento e confirme que o nome aponta para o IP privado."),
        ("Monitoramento e simulados", "Network Watcher, logs, diagnóstico de rotas e de conexão. Revise a infraestrutura de rede, que tem o maior peso.",
         "Faça simulados e desenhe a rede de cada questão errada antes de ler a explicação."),
    ],
    confusoes=[
        ("Ponto de extremidade privado x de serviço", "O privado dá ao serviço um IP dentro da sua rede. O de serviço mantém o IP público do serviço, mas identifica e autoriza a sua sub-rede."),
        ("Application Gateway x Load Balancer", "O Application Gateway entende o tráfego web, como URL e nome do site. O Load Balancer distribui conexões TCP e UDP."),
        ("Front Door x Traffic Manager", "O Front Door recebe e encaminha o tráfego web pelo mundo. O Traffic Manager usa DNS para indicar o destino; o tráfego não passa por ele."),
        ("NSG x Azure Firewall", "O NSG filtra o tráfego de sub-redes e placas de rede. O Azure Firewall é um serviço central, com regras de rede, de aplicativo e inteligência de ameaças."),
        ("VPN x ExpressRoute", "A VPN cria um túnel criptografado pela internet. O ExpressRoute usa uma conexão privada e não criptografa o tráfego por padrão."),
    ],
    vale="Vale a pena para quem projeta ou opera redes no Azure e para profissionais de redes que estão indo para a nuvem. Ter base de IP, rotas, DNS e VPN faz muita diferença. Sem experiência com Azure, faça a AZ-104 antes.",
    compara=("AZ-104", "AZ-104 ou AZ-700: qual fazer primeiro?", [
        "A AZ-104 cobre a administração geral do Azure: identidade, armazenamento, máquinas, redes e monitoramento.",
        "A AZ-700 cobra só redes, com muito mais detalhe: conexão híbrida, balanceamento, acesso privado e segurança de rede.",
        "Para a maioria, o caminho mais leve é AZ-104 e depois AZ-700. Quem já trabalha só com redes no Azure pode ir direto.",
    ]),
    dica="Desenhe a topologia antes de responder. Marque origem, destino, rota e DNS: o erro quase sempre está em um desses pontos.",
),

"AZ-400": dict(
    semanas=[
        ("Processos e colaboração", "GitHub Flow, Azure Boards, rastreabilidade, métricas como tempo de ciclo e tempo de recuperação, painéis, wikis, notas de versão e integração com o Teams.",
         "Ligue um item de trabalho a um commit e a um pull request e siga esse caminho do começo ao fim."),
        ("Controle de código-fonte", "Estratégias de ramificação, políticas de branch, pull requests, Git LFS, permissões, tags e recuperação ou remoção de dados no Git.",
         "Proteja o branch principal, abra um pull request e teste o que acontece sem aprovação."),
        ("Pipelines", "YAML, GitHub Actions, Azure Pipelines, agentes, gatilhos, modelos, testes, cobertura, pacotes, versionamento e aprovações. É a área de maior peso.",
         "Crie um pipeline com as etapas de compilar, testar e publicar, com aprovação antes da última."),
        ("Implantação e infraestrutura como código", "Blue-green, canary, anéis, feature flags, slots, hotfix, Bicep, Azure Machine Configuration e Azure Deployment Environments.",
         "Publique um app com slot de implantação, troque os slots e depois volte à versão anterior."),
        ("Segurança, observação e simulados", "Entidades de serviço e identidades gerenciadas, segredos, verificação de código e dependências, Azure Monitor e Application Insights.",
         "Coloque uma verificação de segurança no pipeline e faça simulados completos."),
    ],
    confusoes=[
        ("Blue-green x canary x anéis", "Blue-green troca entre dois ambientes completos. Canary libera primeiro para uma parte pequena. Anéis liberam para grupos, um depois do outro."),
        ("Agente hospedado x próprio", "O hospedado é mantido pela Microsoft ou pelo GitHub. O próprio é mantido por você e alcança redes internas e programas especiais."),
        ("Feature flag x slot", "A feature flag liga ou desliga um recurso sem nova publicação. O slot guarda outra versão do aplicativo pronta para a troca."),
        ("SemVer x CalVer", "SemVer mostra o tipo de mudança no número da versão. CalVer usa a data."),
        ("Política de branch x portão de versão", "A política controla o que entra no código. O portão controla se uma versão pode avançar para o próximo ambiente."),
    ],
    vale="Vale a pena só se você consegue fazer a prova antes de 01/02/2027, data de aposentadoria da AZ-400, e já trabalha com DevOps. Se está começando agora, acompanhe a AZ-401, que está em beta, antes de investir meses nesta prova.",
    compara=("AZ-401", "AZ-400 ou AZ-401: qual escolher?", [
        "A AZ-400 se aposenta em 01/02/2027. Ela ainda serve para quem está quase pronto e consegue agendar antes dessa data.",
        "A AZ-401 está em beta e é a nova geração do DevOps Expert. Ela inclui Azure DevOps, GitHub Actions e agentes de IA no ciclo de entrega.",
        "Regra simples: estudo adiantado e data marcada, AZ-400. Começando do zero, olhe primeiro a AZ-401.",
    ]),
    dica="Metade da prova é sobre pipelines. Leia o YAML da questão com calma: gatilho, condição, dependência e ordem dos estágios.",
),

"DP-700": dict(
    semanas=[
        ("Workspaces, segurança e ciclo de vida", "Configurações de Spark, domínio e OneLake; Git, projetos de banco e pipelines de implantação; permissões de workspace, item, linha, coluna e arquivo; mascaramento e rótulos.",
         "Conecte um workspace do Fabric ao Git e leve uma mudança de desenvolvimento para teste."),
        ("Ingestão e transformação em lote", "Cargas completas e incrementais, atalhos, espelhamento, pipelines, dataflows, notebooks, T-SQL e PySpark; dados duplicados, ausentes e atrasados.",
         "Carregue um CSV em um lakehouse, trate duplicados com PySpark e faça uma segunda carga só com os dados novos."),
        ("Dados em tempo real", "Eventstreams, Eventhouse, KQL, Spark Structured Streaming e funções de janela de tempo.",
         "Envie dados de exemplo a um eventstream e escreva uma consulta KQL que conte eventos por minuto."),
        ("Monitoramento, otimização e simulados", "Erros de pipeline, dataflow, notebook, eventhouse e T-SQL; otimização de tabelas do lakehouse, warehouse, Spark e consultas.",
         "Provoque um erro simples em cada tipo de item e ache a mensagem na tela de monitoramento. Depois, faça simulados."),
    ],
    confusoes=[
        ("Lakehouse x Warehouse x Eventhouse", "O lakehouse guarda arquivos e tabelas, com Spark e leitura por SQL. O warehouse é feito para T-SQL completo. O eventhouse é feito para eventos e KQL."),
        ("Atalho x espelhamento", "O atalho aponta para dados que ficam onde estão. O espelhamento copia e mantém atualizada uma réplica no OneLake."),
        ("Pipeline x notebook", "O pipeline organiza e dispara etapas. O notebook executa código para transformar dados."),
        ("Carga completa x incremental", "A completa traz tudo de novo. A incremental traz só o que mudou desde a última carga."),
        ("Permissão de workspace x de item", "A de workspace vale para o conjunto. A de item libera apenas um objeto, como um lakehouse."),
    ],
    vale="Vale a pena para engenheiros de dados que usam ou vão usar o Microsoft Fabric. Ajuda muito saber SQL, o básico de Python e as ideias de modelagem de dados. Se o seu trabalho é mais voltado a modelos semânticos e relatórios, veja a DP-600.",
    compara=("DP-600", "DP-600 ou DP-700: qual escolher?", [
        "A DP-700 é para engenharia de dados: trazer, transformar, organizar e monitorar dados, em lote e em tempo real.",
        "A DP-600 é para engenharia de análise: preparar dados para uso, criar modelos semânticos e atender quem faz relatórios.",
        "As duas usam o Fabric e dividem temas de segurança e ciclo de vida. Comece pela que se parece com o seu trabalho.",
    ]),
    dica="Preste atenção nas palavras do cenário: T-SQL, Spark, tempo real, pouco código ou sem copiar dados. Elas apontam a ferramenta.",
),

"SC-401": dict(
    semanas=[
        ("Classificação e rótulos", "Tipos de informação confidencial, correspondência exata (EDM), impressão digital de documentos, classificadores treináveis, OCR, rótulos de confidencialidade, publicação e rotulagem automática.",
         "Crie um rótulo Confidencial com marcação de conteúdo e publique para um grupo de teste."),
        ("Proteção de arquivos e e-mails", "Cliente e verificador (scanner) do Purview Information Protection, criptografia de mensagens, contêineres do Teams e do SharePoint e integração com o Defender for Cloud Apps.",
         "Aplique um rótulo a um site ou equipe de teste e veja quais regras passam a valer."),
        ("DLP e retenção", "Políticas e prioridade de regras de DLP, DLP de ponto de extremidade, Proteção Adaptável, rótulos e políticas de retenção, escopos adaptáveis e recuperação de conteúdo.",
         "Crie uma política de DLP em modo de simulação e teste com dados fictícios."),
        ("Riscos, alertas e IA", "Gerenciamento de risco interno, auditoria, Activity explorer, alertas, eDiscovery e DSPM para IA.",
         "Siga um alerta de DLP do aviso até o registro da atividade. Depois, faça simulados completos."),
    ],
    confusoes=[
        ("Rótulo de confidencialidade x de retenção", "O de confidencialidade classifica e protege. O de retenção define por quanto tempo guardar e o que fazer depois."),
        ("EDM x impressão digital", "EDM compara com valores exatos de uma base, como números de clientes. A impressão digital reconhece documentos que seguem um modelo."),
        ("Content explorer x Activity explorer", "O primeiro mostra onde está o conteúdo classificado. O segundo mostra o que foi feito com ele."),
        ("DLP x risco interno", "A DLP age quando um dado sensível é usado ou compartilhado. O risco interno junta sinais do comportamento ao longo do tempo."),
        ("Política de retenção x rótulo de retenção", "A política vale para locais inteiros, como caixas de e-mail. O rótulo vale para itens específicos."),
    ],
    vale="Vale a pena para quem cuida de proteção de dados, privacidade e conformidade no Microsoft 365. É bom já conhecer o Microsoft Purview e as funções administrativas. Para aprender só os conceitos, comece pela SC-900.",
    compara=("SC-900", "SC-900 ou SC-401: qual fazer primeiro?", [
        "A SC-900 apresenta segurança, identidade e conformidade em nível Fundamentals. Ela cobra para que serve cada solução.",
        "A SC-401 é de nível Associate e entra na prática: criar rótulos, políticas de DLP, retenção e investigar alertas.",
        "Sem experiência com o Purview, faça a SC-900 antes. Quem já administra políticas de dados pode ir direto à SC-401.",
    ]),
    dica="Pergunte o que o cenário quer: classificar, impedir, guardar ou investigar. Cada verbo leva a uma parte diferente do Purview.",
),

"MD-102": dict(
    semanas=[
        ("Ingresso e registro de dispositivos", "Ingresso e registro no Microsoft Entra, grupos dinâmicos, inscrição no Intune de Windows, Android, iOS e macOS, Acesso Condicional, conformidade, Windows Hello e Windows LAPS.",
         "Monte uma tabela com dispositivo da empresa e pessoal e escolha o tipo de ingresso e inscrição de cada um."),
        ("Implantação e configuração", "Windows Autopilot e preparação de dispositivos, página de status, Windows 365, perfis de configuração, filtros, recursos do Intune Suite e ações remotas.",
         "Em um ambiente de teste, crie um perfil de configuração e atribua-o a um grupo com filtro."),
        ("Proteção e atualizações", "Antivírus, BitLocker, firewall, redução da superfície de ataque, linhas de base, Defender for Endpoint, anéis de atualização, Autopatch e Hotpatch.",
         "Crie uma política de BitLocker e encontre onde ficam as chaves de recuperação."),
        ("Aplicativos", "Implantação de aplicativos, Microsoft 365 Apps, políticas de proteção e de configuração de aplicativos e Acesso Condicional.",
         "Crie uma política de proteção que impeça copiar dados de um app de trabalho para um pessoal."),
        ("Automação, relatórios e simulados", "Monitoramento, relatórios, automação e consulta de dispositivos com KQL.",
         "Faça simulados completos e revise a área de gerenciar e manter dispositivos, a de maior peso."),
    ],
    confusoes=[
        ("Ingresso x registro no Microsoft Entra", "O ingresso (join) é comum em dispositivos da empresa, com login da conta de trabalho. O registro costuma ser usado em dispositivos pessoais."),
        ("Política de conformidade x perfil de configuração", "A conformidade verifica se o dispositivo atende às regras. O perfil aplica configurações."),
        ("MDM x MAM", "MDM gerencia o dispositivo inteiro. MAM protege os dados dentro dos aplicativos, mesmo em um celular pessoal."),
        ("Apagar x retirar", "Apagar (wipe) volta o dispositivo ao padrão de fábrica. Retirar (retire) remove os dados da empresa e mantém os pessoais."),
        ("Atualização de recursos x de qualidade", "A de recursos muda a versão do Windows. A de qualidade traz correções, inclusive de segurança."),
    ],
    vale="Vale a pena para quem dá suporte, administra computadores e celulares ou quer trabalhar com o Microsoft Intune. É uma das provas mais próximas do dia a dia de suporte. Quem nunca viu o Microsoft 365 pode começar pela AB-900.",
    compara=("SC-300", "MD-102 ou SC-300: qual escolher?", [
        "A MD-102 trata dos dispositivos: inscrição, configuração, proteção, aplicativos e atualizações com o Intune.",
        "A SC-300 trata das identidades: usuários, autenticação, Acesso Condicional, aplicativos e governança no Microsoft Entra.",
        "Elas se encontram no Acesso Condicional. Se você cuida de computadores e celulares, faça a MD-102; se cuida de contas e acessos, faça a SC-300.",
    ]),
    dica="Descubra de quem é o dispositivo: da empresa ou da pessoa. Essa informação costuma definir a inscrição e o nível de controle.",
),

"SC-100": dict(
    semanas=[
        ("Boas práticas e prioridades", "Zero Trust, MCRA, Microsoft Cloud Security Benchmark, Cloud Adoption Framework, Well-Architected Framework, ransomware, backup e adoção segura de IA.",
         "Escolha uma empresa imaginária, liste seus cinco ativos mais importantes e a maior ameaça a cada um."),
        ("Operações de segurança", "XDR, SIEM, SOAR, registros centralizados, resposta a incidentes, busca de ameaças e cobertura com MITRE ATT&CK.",
         "Desenhe o caminho de um alerta do Defender até a resposta automática no Sentinel."),
        ("Identidade e conformidade", "Acesso Condicional, identidades externas e de agentes, PIM, revisões, estações de acesso privilegiado, Purview, Azure Policy e segredos.",
         "Escreva uma estratégia curta para proteger os administradores: conta, dispositivo, aprovação e tempo de acesso."),
        ("Infraestrutura", "Postura com o Defender for Cloud, Azure Arc, servidores, dispositivos, contêineres, redes e ambientes com várias nuvens.",
         "Compare duas formas de proteger servidores que ficam fora do Azure e justifique a melhor."),
        ("Aplicativos, dados e simulados", "Segurança no desenvolvimento, proteção de APIs e aplicativos web, classificação e criptografia de dados e cargas de IA.",
         "Faça simulados de estudo de caso e explique, em uma frase, por que cada alternativa errada não atende."),
    ],
    confusoes=[
        ("MCRA x MCSB", "A MCRA mostra as arquiteturas e como as soluções se encaixam. O MCSB traz controles e recomendações para avaliar a segurança."),
        ("CAF x WAF", "O CAF orienta a adoção da nuvem na empresa toda. O WAF, aqui, é o Well-Architected Framework e orienta a qualidade de cada carga de trabalho."),
        ("SIEM x XDR x SOAR", "SIEM reúne e analisa registros. XDR junta sinais de dispositivos, identidades, e-mail e apps. SOAR automatiza a resposta."),
        ("PIM x revisões de acesso", "O PIM libera acesso privilegiado por tempo limitado. As revisões verificam se os acessos ainda são necessários."),
        ("Classificação de segurança x conformidade", "A primeira mede a postura de segurança. A segunda mostra o quanto se atende a uma norma."),
    ],
    vale="Vale a pena para quem já trabalha com segurança e quer atuar como arquiteto. Não é uma prova para começar: ela pede decisões sobre identidade, operações, infraestrutura, aplicativos e dados. Para receber a certificação, é preciso ter uma destas: SC-200, SC-300 ou SC-500.",
    compara=("SC-200", "SC-200 ou SC-100: qual vem antes?", [
        "A SC-200 é operacional: investigar alertas, caçar ameaças e responder com o Defender XDR e o Sentinel.",
        "A SC-100 é de arquitetura: escolher e combinar soluções para proteger a empresa inteira.",
        "A SC-200 também conta como pré-requisito da SC-100, assim como a SC-300 e a SC-500. Por isso, o mais natural é fazer uma delas antes.",
    ]),
    dica="Responda como arquiteto: escolha a solução que atende a todos os requisitos com o menor privilégio e o menor esforço de operação.",
),

}
