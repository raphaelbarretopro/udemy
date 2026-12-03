# -*- coding: utf-8 -*-
"""
Continuação do conteudo_extra.py (lote 2; mesmos campos e mesmas regras).
Baseado nas habilidades medidas publicadas pela Microsoft para cada exame.
"""

EXTRA3 = {

"AZ-802": dict(
    semanas=[
        ("Active Directory (AD DS)", "Controladores de domínio locais e no Azure, RODC, funções FSMO, sites, replicação, relações de confiança, usuários, grupos, contas de serviço e Política de Grupo. É a área de maior peso.",
         "Em máquinas virtuais de teste, crie um domínio com dois controladores e aplique uma Política de Grupo."),
        ("Máquinas virtuais e ambiente híbrido", "Hyper-V, checkpoints, Hyper-V Replica, VMs do Windows Server no Azure, Windows Admin Center, PowerShell com JEA, Azure Arc, Azure Update Manager e runbooks.",
         "Crie uma máquina no Hyper-V, faça um checkpoint, mude algo e volte ao estado anterior."),
        ("Rede e armazenamento", "DNS, encaminhadores condicionais, DNSSEC, DHCP e alta disponibilidade. Azure Files, Azure File Sync, DFS, FSRM, SMB e discos do Windows Server.",
         "Crie um escopo de DHCP com uma reserva e uma zona DNS. Depois, publique uma pasta e teste as permissões."),
        ("Segurança, monitoramento e simulados", "Proteção do Windows Server, monitoramento, solução de problemas e recuperação.",
         "Provoque uma falha simples, como DNS errado, e ache a causa pelos registros. Depois, faça simulados."),
    ],
    confusoes=[
        ("RODC x controlador gravável", "O RODC guarda uma cópia só de leitura do diretório e serve bem a filiais. O gravável aceita alterações."),
        ("Azure Files x Azure File Sync", "O Azure Files é a pasta compartilhada na nuvem. O File Sync mantém servidores locais sincronizados com ela."),
        ("Checkpoint x Hyper-V Replica", "O checkpoint guarda um momento da máquina no mesmo ambiente. A réplica copia a máquina para outro host, para recuperação."),
        ("Azure Arc x Azure Bastion", "O Arc traz servidores de fora do Azure para o gerenciamento do Azure. O Bastion dá acesso remoto seguro a máquinas virtuais."),
        ("DNS com encaminhador x condicional", "O encaminhador recebe qualquer nome que o servidor não resolve. O condicional só recebe nomes de um domínio definido."),
    ],
    vale="Vale a pena para quem administra servidores Windows, dentro da empresa ou junto com o Azure. A AZ-802 substitui a AZ-800 e a AZ-801. Se o seu trabalho já é quase todo na nuvem, a AZ-104 tende a ser mais útil.",
    compara=("AZ-104", "AZ-802 ou AZ-104: qual escolher?", [
        "A AZ-802 trata do Windows Server: Active Directory, Hyper-V, DNS, DHCP, arquivos e ligação com o Azure.",
        "A AZ-104 trata da administração do Azure: identidade, armazenamento, máquinas, redes e monitoramento.",
        "Quem mantém servidores na empresa começa bem pela AZ-802. Quem trabalha só com a nuvem deve preferir a AZ-104.",
    ]),
    dica="Veja primeiro onde o servidor está: na empresa, no Azure ou nos dois. Isso elimina várias alternativas.",
),

"AZ-401": dict(
    semanas=[
        ("Processos, métricas e colaboração", "Fluxo de planejar a operar, Azure Boards, rastreabilidade, métricas, documentação com IA, agentes, skills e servidores MCP do Azure DevOps e do GitHub.",
         "Escreva as regras de um agente de desenvolvimento: o que pode fazer, o que não pode e quando deve parar."),
        ("Código-fonte", "Trunk-based, GitHub Flow, Git Worktree, políticas de branch, regras para o GitHub Copilot, Git hooks, permissões e migração do Azure DevOps para o GitHub.",
         "Crie um hook que verifique o código e uma regra que exija revisão antes do merge."),
        ("Pipelines e implantação", "Azure Pipelines, GitHub Actions, YAML, testes, portões de qualidade, pacotes, versões, agentes de execução, ambientes e infraestrutura como código. É a área de maior peso.",
         "Peça ao GitHub Copilot um pipeline simples, revise cada linha e corrija o que estiver errado."),
        ("Segurança, observação e simulados", "Identidades, segredos, conformidade, verificação de código e dependências, monitoramento e consultas KQL.",
         "Adicione uma verificação de segredos ao pipeline e escreva uma consulta KQL que mostre falhas."),
    ],
    confusoes=[
        ("Servidor MCP x webhook", "O servidor MCP oferece ferramentas e dados a um agente de IA. O webhook avisa outro sistema quando algo acontece."),
        ("Azure Pipelines x GitHub Actions", "Os dois automatizam compilação e publicação. O primeiro faz parte do Azure DevOps; o segundo, do GitHub."),
        ("Git Worktree x branch", "O branch é uma linha de trabalho. O worktree abre outra pasta do mesmo repositório, para usar dois branches ao mesmo tempo."),
        ("Portão de qualidade x aprovação", "O portão verifica regras de forma automática. A aprovação depende de uma pessoa."),
        ("Trunk-based x branch de versão", "No trunk-based, todos juntam o código com frequência na linha principal. O branch de versão separa o que será publicado."),
    ],
    vale="Vale a pena para quem já trabalha com DevOps e usa IA no desenvolvimento. A prova está em beta, então confira a situação na página oficial antes de agendar. Para quem já estava quase pronto para a AZ-400, ainda pode compensar fazê-la antes de 01/02/2027.",
    compara=("AZ-400", "AZ-401 ou AZ-400: o que muda?", [
        "As duas cobrem processos, código, pipelines, segurança e monitoramento.",
        "A AZ-401 acrescenta o trabalho com IA: GitHub Copilot, agentes, skills e servidores MCP aparecem em várias áreas.",
        "A AZ-400 se aposenta em 01/02/2027. Quem está começando agora deve olhar primeiro a AZ-401.",
    ]),
    dica="Quando a questão falar de IA, pense também em controle: permissão mínima, revisão humana e testes.",
),

"AI-200": dict(
    semanas=[
        ("Contêineres", "Azure Container Registry, contêineres no App Service, Azure Container Apps, revisões, escala com KEDA e implantação no AKS.",
         "Crie uma imagem, envie ao Container Registry e publique no Container Apps. Apague tudo no fim."),
        ("Dados para IA", "Azure Cosmos DB for NoSQL, índices, consistência, embeddings e change feed. PostgreSQL com pgvector e RAG. Azure Managed Redis com cache e busca vetorial.",
         "Guarde dez textos com embeddings e busque o mais parecido com uma pergunta."),
        ("Mensagens, eventos e Functions", "Service Bus, filas, tópicos e mensagens com erro. Event Grid, filtros e novas tentativas. Azure Functions, gatilhos e vínculos.",
         "Faça uma Function ler uma fila e veja o que acontece quando a mensagem falha várias vezes."),
        ("Segurança, monitoramento e simulados", "Key Vault, App Configuration, OpenTelemetry e consultas KQL.",
         "Troque uma senha no código por um segredo do Key Vault e siga uma chamada do começo ao fim com rastreamento."),
    ],
    confusoes=[
        ("Service Bus x Event Grid", "O Service Bus guarda mensagens para processamento confiável. O Event Grid avisa que um evento aconteceu."),
        ("Fila x tópico", "Na fila, cada mensagem é processada por um consumidor. No tópico, várias assinaturas podem receber uma cópia."),
        ("Container Apps x AKS", "O Container Apps reduz o trabalho de operação. O AKS dá mais controle sobre o Kubernetes."),
        ("Key Vault x App Configuration", "O Key Vault guarda segredos, chaves e certificados. O App Configuration guarda configurações do aplicativo."),
        ("Cache x banco vetorial", "O cache entrega rápido um dado já usado. A busca vetorial acha conteúdo de significado parecido."),
    ],
    vale="Vale a pena para desenvolvedores que criam aplicativos na nuvem e querem usar IA neles. É preciso ter prática com programação, contêineres e bancos de dados. Se a nuvem ainda é novidade, comece pela AZ-900.",
    compara=("AI-103", "AI-200 ou AI-103: qual escolher?", [
        "A AI-200 foca na base técnica do aplicativo: contêineres, dados, mensagens, Functions, segurança e monitoramento.",
        "A AI-103 foca nas soluções de IA: Foundry, modelos, agentes, visão, texto e extração de informações.",
        "Quem programa a aplicação inteira pode começar pela AI-200. Quem cria agentes e apps no Foundry pode começar pela AI-103.",
    ]),
    dica="Nas questões de mensagens, veja se o cenário pede uma tarefa garantida ou só o aviso de um evento.",
),

"AI-300": dict(
    semanas=[
        ("Base de MLOps", "Workspace do Azure Machine Learning, armazenamentos, computação, ambientes, componentes, registros, identidade, Bicep e GitHub Actions.",
         "Crie um workspace de teste com Bicep e guarde o código no Git."),
        ("Ciclo de vida do modelo", "MLflow, AutoML, ajuste de hiperparâmetros, pipelines de treino, registro, endpoints, publicação gradual, desvio de dados e novo treino. É a área de maior peso.",
         "Treine dois modelos simples, compare no MLflow e registre o melhor."),
        ("Base de GenAIOps", "Recursos e projetos do Foundry, rede privada, identidade, implantação de modelos, throughput provisionado e versões de prompts no Git.",
         "Guarde duas versões do mesmo prompt no Git e compare as respostas com as mesmas perguntas."),
        ("Qualidade, otimização e simulados", "Dados de teste, fundamentação, relevância, coerência, segurança, custo, latência, rastreamento, otimização de RAG e ajuste fino.",
         "Monte um conjunto de dez perguntas e avalie a fundamentação das respostas. Depois, faça simulados."),
    ],
    confusoes=[
        ("Endpoint em tempo real x em lote", "O de tempo real responde na hora a cada pedido. O de lote processa muitos dados de uma vez."),
        ("MLOps x GenAIOps", "MLOps cuida de modelos treinados com dados. GenAIOps cuida também de prompts, RAG, agentes e qualidade das respostas."),
        ("Fundamentação x relevância", "Fundamentação mede se a resposta se apoia na fonte. Relevância mede se ela responde à pergunta."),
        ("Desvio de dados x queda de desempenho", "No desvio, os dados de entrada mudam. A queda aparece nos resultados do modelo."),
        ("Registro x workspace", "O workspace é o local de trabalho. O registro (registry) permite dividir modelos e componentes entre workspaces."),
    ],
    vale="Vale a pena para cientistas de dados e engenheiros que colocam modelos e IA generativa em produção. Não é uma prova de introdução: é bom conhecer Python, Git e automação. Para conceitos de IA, comece pela AI-901.",
    compara=("AI-103", "AI-300 ou AI-103: qual a diferença?", [
        "A AI-300 cuida da operação: automatizar, publicar, avaliar, monitorar e melhorar modelos e sistemas generativos.",
        "A AI-103 cuida da construção: criar apps e agentes e usar visão, texto, fala e extração.",
        "Se você constrói a solução, veja a AI-103. Se mantém modelos funcionando em produção, veja a AI-300.",
    ]),
    dica="Ache a etapa do ciclo: treinar, registrar, publicar, medir ou corrigir. A resposta costuma estar na etapa seguinte.",
),

"AI-500": dict(
    semanas=[
        ("Arquitetura", "Divisão do objetivo em agentes e ferramentas, limites, autonomia, protocolos, memória, identidade por agente, Zero Trust e participação humana.",
         "Desenhe um sistema com três agentes e escreva o papel, as ferramentas e os limites de cada um."),
        ("Prompts, memória e conhecimento", "Técnicas de prompt, contexto, memória de curto e longo prazo, RAG para vários agentes e ajuste fino.",
         "Decida o que cada agente precisa lembrar e quando essa informação deve ser apagada."),
        ("Ferramentas e orquestração", "Servidores e clientes MCP, chamada de funções, tratamento de erros, padrões em sequência, em paralelo e com orquestrador, cache e escala. É a área de maior peso.",
         "Compare o mesmo problema em dois padrões: em sequência e com um agente orquestrador."),
        ("Avaliação e monitoramento", "Testes, rastreamento entre agentes, desvio de comportamento, qualidade, custo e correção de falhas.",
         "Crie cinco testes, incluindo um em que uma ferramenta falha, e defina o comportamento esperado."),
        ("Segurança, implantação e simulados", "Identidade, proteção contra ataques, governança, conformidade, CI/CD e publicação.",
         "Liste três formas de um agente receber instruções maliciosas e a defesa para cada uma."),
    ],
    confusoes=[
        ("Orquestrador x par a par", "No orquestrador, um agente coordena os outros. No par a par, os agentes conversam sem um chefe central."),
        ("Memória curta x longa", "A curta guarda o contexto da conversa atual. A longa guarda o que deve continuar disponível depois."),
        ("Cache de prompt x semântico", "O de prompt reaproveita partes iguais do pedido. O semântico reaproveita respostas de pedidos com sentido parecido."),
        ("Humano no circuito x autonomia total", "No primeiro, uma pessoa aprova ou corrige ações. Na autonomia total, o sistema segue sem essa etapa."),
        ("Em sequência x em paralelo", "Em sequência, um agente depende do anterior. Em paralelo, tarefas independentes rodam juntas."),
    ],
    vale="Vale a pena para profissionais experientes que projetam sistemas com vários agentes. É uma prova Expert e exige a certificação da AI-103. Se você ainda está criando o primeiro agente, faça a AI-103 antes.",
    compara=("AI-103", "AI-103 ou AI-500: qual vem antes?", [
        "A AI-103 vem antes: a certificação dela é pré-requisito da AI-500.",
        "A AI-103 cobre a construção de apps e agentes no Foundry, além de visão, texto e extração.",
        "A AI-500 aprofunda sistemas com vários agentes: arquitetura, memória, orquestração, avaliação e segurança em produção.",
    ]),
    dica="Quanto maior o impacto da ação do agente, maior deve ser o controle: permissão menor, registro e aprovação humana.",
),

"DP-300": dict(
    semanas=[
        ("Plataforma e migração", "Azure SQL Database, Managed Instance e SQL Server em VM; escala, partições, compressão, Azure Arc, Fabric e migração online ou offline.",
         "Monte uma tabela com as três opções de Azure SQL e o motivo para escolher cada uma."),
        ("Segurança", "Microsoft Entra, permissões, TDE, Always Encrypted, firewall, Private Link, auditoria, mascaramento, ledger e segurança em nível de linha.",
         "Crie um usuário do Entra com acesso só de leitura e teste um comando de alteração."),
        ("Monitoramento e desempenho", "Linha de base, Query Store, Extended Events, DMVs, bloqueios, índices, estatísticas, Resource Governor e ajuste automático.",
         "Rode uma consulta lenta, veja o plano, crie um índice e compare no Query Store."),
        ("Automação", "SQL Server Agent, alertas, ARM, Bicep, PowerShell, Azure CLI, trabalhos elásticos e automação.",
         "Crie um trabalho agendado com alerta de falha e force um erro para testar."),
        ("Alta disponibilidade e simulados", "RPO e RTO, backup, restauração, replicação geográfica, grupos de failover e grupos de disponibilidade.",
         "Escolha uma solução para RPO e RTO diferentes e explique o motivo. Depois, faça simulados."),
    ],
    confusoes=[
        ("SQL Database x Managed Instance x VM", "SQL Database atende a bancos gerenciados. Managed Instance tem maior compatibilidade com o SQL Server. A VM dá controle do sistema operacional."),
        ("RPO x RTO", "RPO é quanto dado se aceita perder. RTO é quanto tempo se aceita ficar parado."),
        ("TDE x Always Encrypted", "O TDE protege arquivos do banco no disco. O Always Encrypted protege colunas até de quem administra o banco."),
        ("Migração online x offline", "A online mantém o sistema em uso durante quase todo o processo. A offline exige parada maior."),
        ("Replicação geográfica x grupo de failover", "A replicação copia um banco. O grupo de failover coordena bancos e oferece um endereço que acompanha a troca."),
    ],
    vale="Vale a pena para administradores de SQL Server que cuidam de bancos no Azure ou em ambientes híbridos. É uma prova ampla e prática. Quem ainda não conhece bancos de dados pode começar pela DP-900.",
    compara=("DP-800", "DP-300 ou DP-800: qual escolher?", [
        "A DP-300 é para quem administra: segurança, desempenho, automação, backup e alta disponibilidade.",
        "A DP-800 é para quem desenvolve: T-SQL avançado, CI/CD, APIs e recursos de IA no banco.",
        "Escolha pelo seu dia a dia. As duas se encontram em segurança e desempenho de consultas.",
    ]),
    dica="Antes de escolher a solução de recuperação, anote o RPO, o RTO e se a falha é do servidor, da zona ou da região.",
),

"DP-420": dict(
    semanas=[
        ("Modelos e partições", "Consistência, RUs, throughput, contêineres, chaves de partição, chaves hierárquicas, incorporar ou referenciar dados e estimativa de custo.",
         "Escolha a chave de partição de uma loja virtual e teste a escolha com três consultas reais."),
        ("Operações e change feed", "SDK, leitura pontual, consultas, paginação, TTL, concorrência, operações em lote e change feed.",
         "Compare o consumo de RUs de uma leitura pontual e de uma consulta."),
        ("Segurança, operação e desempenho", "Autenticação, rede, mascaramento, backup, várias regiões, failover, métricas, índices, alertas e frotas.",
         "Mude a política de índices de um contêiner de teste e compare o custo de gravação e leitura."),
        ("IA, análise e simulados", "Busca textual, vetorial e híbrida, DiskANN, RAG, memória de agentes e espelhamento no Microsoft Fabric.",
         "Guarde textos com vetores, faça uma busca híbrida e termine com simulados."),
    ],
    confusoes=[
        ("Leitura pontual x consulta", "A leitura pontual usa o id e a chave de partição e tende a gastar menos. A consulta procura por condições."),
        ("Incorporar x referenciar", "Incorporar guarda dados juntos, bom quando são lidos juntos. Referenciar separa dados que crescem ou mudam muito."),
        ("Processador x modo pull do change feed", "O processador divide e acompanha o trabalho para você. No pull, o seu código controla a leitura."),
        ("Throughput manual x autoescala", "O manual reserva um valor fixo. O autoescala varia até o máximo definido."),
        ("Chave sintética x hierárquica", "A sintética junta valores em uma chave. A hierárquica usa níveis de chave, como cliente e usuário."),
    ],
    vale="Vale a pena para desenvolvedores que criam aplicativos com o Azure Cosmos DB. É uma prova profunda em um só produto, com modelagem e desempenho no centro. Se o seu banco é relacional, veja a DP-300 ou a DP-800.",
    compara=("DP-800", "DP-420 ou DP-800: qual escolher?", [
        "A DP-420 trata do Azure Cosmos DB, um banco NoSQL: partições, RUs, change feed, distribuição e busca vetorial.",
        "A DP-800 trata de SQL: tabelas, T-SQL, projetos de banco, CI/CD e IA sobre dados relacionais.",
        "Escolha pelo banco do seu projeto. Os temas de embeddings, busca híbrida e RAG aparecem nas duas.",
    ]),
    dica="Comece pela pergunta: como os dados serão lidos? A chave de partição e o modelo saem dessa resposta.",
),

"DP-750": dict(
    semanas=[
        ("Ambiente e Unity Catalog", "Tipos de computação, Photon, autoescala, bibliotecas, catálogos, esquemas, volumes, tabelas, exibições e Genie.",
         "Crie um catálogo, um esquema e uma tabela em um ambiente de teste. Encerre a computação no fim."),
        ("Segurança e governança", "Permissões, filtros de linha, máscaras de coluna, ABAC, Key Vault, identidades, linhagem, auditoria e Delta Sharing.",
         "Esconda uma coluna sensível para um grupo e confirme o resultado com outro usuário."),
        ("Preparar e processar dados", "Lakeflow Connect, notebooks, Auto Loader, CDC, streaming, formatos, SCD, limpeza, junções, qualidade e desvio de esquema.",
         "Carregue arquivos com Auto Loader e trate linhas duplicadas e vazias."),
        ("Pipelines, operação e simulados", "Lakeflow Jobs, Spark Declarative Pipelines, Git, testes, Asset Bundles, Spark UI, OPTIMIZE e VACUUM.",
         "Crie um trabalho com duas etapas, faça a segunda falhar e use o reparo. Depois, faça simulados."),
    ],
    confusoes=[
        ("Tabela gerenciada x externa", "Na gerenciada, o Databricks cuida dos arquivos. Na externa, os arquivos ficam em um local definido por você."),
        ("Filtro de linha x máscara de coluna", "O filtro decide quais linhas a pessoa vê. A máscara altera o valor mostrado em uma coluna."),
        ("OPTIMIZE x VACUUM", "OPTIMIZE organiza arquivos para ler melhor. VACUUM remove arquivos antigos que não são mais usados."),
        ("Computação de trabalho x de uso geral", "A de trabalho existe para executar um job. A de uso geral atende a estudos e notebooks interativos."),
        ("Notebook x pipeline declarativo", "No notebook, você define os passos em código. No declarativo, você define o resultado e as regras de qualidade."),
    ],
    vale="Vale a pena para engenheiros de dados que usam o Azure Databricks. É bom conhecer SQL, Python e Spark antes. Se a sua empresa usa o Microsoft Fabric, a DP-700 combina mais.",
    compara=("DP-700", "DP-750 ou DP-700: qual escolher?", [
        "A DP-750 trata de engenharia de dados no Azure Databricks, com Unity Catalog e Lakeflow.",
        "A DP-700 trata de engenharia de dados no Microsoft Fabric, com OneLake, lakehouse, warehouse e eventstreams.",
        "As ideias são parecidas: ingestão, transformação, governança e otimização. Escolha pela plataforma que você usa.",
    ]),
    dica="Observe se o cenário pede governança, menor custo ou menos trabalho de operação. Essa pista separa alternativas parecidas.",
),

"SC-500": dict(
    semanas=[
        ("Identidade, segredos e governança", "PIM, Acesso Condicional, MFA, aplicativos, identidades gerenciadas, Key Vault, Azure Policy, bloqueios, funções e proteção de backup.",
         "Dê a uma identidade gerenciada acesso a um segredo do Key Vault com a menor permissão possível."),
        ("Armazenamento, bancos e rede", "Firewall do armazenamento, Defender for Storage, auditoria do Azure SQL, NSG, Virtual WAN, VPN, Private Link e Azure Firewall.",
         "Feche o acesso público de um armazenamento de teste e conecte-o por ponto de extremidade privado."),
        ("Computação e IA", "Criptografia de discos, Bastion, JIT, Azure Arc, contêineres, App Service, WAF, APIs, agentes, Copilot, Foundry e DSPM.",
         "Liste os riscos de um agente de IA e escolha um controle para dados, identidade e ações."),
        ("Postura, Sentinel e simulados", "Defender for Cloud, CSPM, várias nuvens, vulnerabilidades, EASM, conectores, regras de automação e Security Copilot.",
         "Veja as recomendações do Defender for Cloud em um ambiente de teste e explique três. Depois, faça simulados."),
    ],
    confusoes=[
        ("Defender CSPM x planos de proteção", "O CSPM procura riscos e erros de configuração. Os planos de proteção detectam ameaças em serviços, como servidores e bancos."),
        ("Bastion x JIT", "O Bastion oferece o caminho de conexão à máquina. O JIT abre o acesso só por um tempo."),
        ("Azure Policy x RBAC", "O Policy controla como os recursos devem ser. O RBAC controla quem pode agir."),
        ("Private Link x ponto de extremidade de serviço", "O Private Link dá um IP privado ao serviço. O outro autoriza uma sub-rede, mas o serviço mantém o IP público."),
        ("Regra de automação x playbook", "A regra define quando agir no Sentinel. O playbook executa os passos da resposta."),
    ],
    vale="Vale a pena para quem protege recursos no Azure e soluções de IA. É bom ter prática com administração do Azure, rede e identidade. Ela também conta como pré-requisito para a SC-100.",
    compara=("SC-200", "SC-500 ou SC-200: qual escolher?", [
        "A SC-500 foca em proteger: configurar identidade, rede, dados, computação, IA e postura de segurança.",
        "A SC-200 foca em detectar e responder: alertas, investigação e caça a ameaças.",
        "Quem monta e protege o ambiente combina com a SC-500. Quem trabalha no monitoramento e em incidentes combina com a SC-200.",
    ]),
    dica="Separe o que o cenário pede: evitar, detectar ou responder. Depois, escolha a opção com a menor permissão.",
),

}
