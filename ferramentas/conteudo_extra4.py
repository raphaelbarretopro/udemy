# -*- coding: utf-8 -*-
"""
Continuação do conteudo_extra.py (lote 3; mesmos campos e mesmas regras).
Baseado nas habilidades medidas publicadas pela Microsoft para cada exame.
"""

EXTRA4 = {

"AZ-120": dict(
    semanas=[
        ("Planejar a migração do SAP", "Tamanho das máquinas, cenários aceitos, cotas, licenças, custos, estratégias de migração, zonas de destino (landing zones) e integração com o RISE with SAP.",
         "Escolha um sistema SAP imaginário e liste os requisitos de computação, disco, rede e licença."),
        ("Infraestrutura", "Máquinas certificadas para SAP, rede acelerada, grupos de posicionamento por proximidade, ExpressRoute, DNS, discos, Azure NetApp Files e automação da implantação.",
         "Desenhe uma arquitetura com servidor de aplicação e banco HANA e explique a escolha de cada disco."),
        ("Alta disponibilidade e recuperação", "Zonas, balanceamento, cluster para HANA e SCS, Pacemaker, STONITH, backup, snapshots e Azure Site Recovery.",
         "Para uma falha de máquina, de zona e de região, escreva o que continua funcionando no seu desenho."),
        ("Manutenção e simulados", "Azure Advisor, desempenho de rede, custos, reservas, armazenamento, arquivamento, atualizações e monitoramento.",
         "Encontre três formas de reduzir custo no seu desenho sem perder disponibilidade. Depois, faça simulados."),
    ],
    confusoes=[
        ("Alta disponibilidade x recuperação de desastres", "A alta disponibilidade trata de falhas próximas, como uma máquina ou zona. A recuperação de desastres trata da perda de uma região."),
        ("Zona de disponibilidade x grupo de proximidade", "A zona separa recursos para resistir a falhas. O grupo de proximidade aproxima recursos para reduzir a demora da rede."),
        ("Pacemaker x STONITH", "O Pacemaker coordena o cluster. O STONITH isola a máquina com problema para evitar danos aos dados."),
        ("Lift and shift x migração para HANA", "O lift and shift muda o lugar e quase nada do sistema. A migração para HANA também troca o banco de dados."),
        ("Backup x snapshot", "O backup é uma cópia para recuperação, com regras de retenção. O snapshot guarda o estado do disco em um momento."),
    ],
    vale="Vale a pena para quem já trabalha com SAP e vai levar ou manter esses sistemas no Azure. É uma prova bem específica: sem experiência com SAP, o retorno é pequeno. Se falta base de Azure, faça a AZ-104 antes.",
    compara=("AZ-305", "AZ-120 ou AZ-305: qual escolher?", [
        "A AZ-120 trata só de SAP no Azure: migração, infraestrutura, disponibilidade e manutenção.",
        "A AZ-305 trata de arquitetura geral: identidade, dados, continuidade e infraestrutura para vários tipos de sistema.",
        "Trabalha com SAP todo dia? Vá de AZ-120. Quer atuar como arquiteto de soluções variadas? Vá de AZ-305.",
    ]),
    dica="Antes de responder, marque o banco, o sistema operacional e o tempo máximo de parada. Eles limitam as opções.",
),

"MS-700": dict(
    semanas=[
        ("Rede, segurança e governança", "Banda, portas, Network Planner, funções de administrador, retenção, rótulos, DLP, Acesso Condicional, barreiras de informação, políticas, expiração e nomes de grupos.",
         "Crie uma política de nomes e uma de expiração em um ambiente de teste e veja o efeito em uma equipe nova."),
        ("Pessoas de fora e dispositivos", "Acesso externo, convidados, canais compartilhados, B2B direct connect, compartilhamento do SharePoint, Teams Rooms, perfis e atualização de aparelhos.",
         "Monte uma tabela com convidado, acesso externo e canal compartilhado e o que cada pessoa consegue fazer."),
        ("Equipes, canais, chats e aplicativos", "Criação por modelos, PowerShell e Graph, tipos de canal, políticas de mensagens, permissões e instalação de aplicativos.",
         "Crie uma equipe por modelo, com um canal padrão e um privado, e compare os membros."),
        ("Reuniões, monitoramento e simulados", "Políticas de reunião, eventos, chamadas, relatórios, qualidade de chamadas e solução de problemas.",
         "Bloqueie um recurso de reunião por política, teste e reverta. Depois, faça simulados."),
    ],
    confusoes=[
        ("Acesso externo x convidado", "O acesso externo permite conversar com outra organização. O convidado entra na sua equipe com uma conta de convidado."),
        ("Canal privado x compartilhado", "O privado é para algumas pessoas da equipe. O compartilhado pode incluir pessoas de fora da equipe sem torná-las membros dela."),
        ("Política de configuração x de permissão de aplicativos", "A de configuração define o que aparece ou é instalado. A de permissão define o que pode ser usado."),
        ("Arquivar x excluir equipe", "A equipe arquivada fica guardada e pode ser reativada. A excluída só volta dentro do prazo de recuperação."),
        ("Política de retenção x rótulo de confidencialidade", "A retenção define por quanto tempo guardar. O rótulo define a classificação e a proteção."),
    ],
    vale="Vale a pena para quem administra o Microsoft Teams no dia a dia. É uma boa prova para equipes de suporte e de colaboração. Se você ainda não conhece a administração do Microsoft 365, comece pela AB-900.",
    compara=("MS-721", "MS-700 ou MS-721: qual fazer primeiro?", [
        "A MS-700 trata da administração do Teams: governança, equipes, canais, aplicativos, reuniões e segurança.",
        "A MS-721 trata de comunicação: telefonia, salas, aparelhos, webinars e qualidade de voz.",
        "Para a maioria, a MS-700 vem antes. Quem já trabalha com telefonia e salas pode ir direto à MS-721.",
    ]),
    dica="Pergunte onde a regra se aplica: na organização, na equipe, no usuário ou na reunião. Isso mostra qual política usar.",
),

"MS-721": dict(
    semanas=[
        ("Planejar telefonia, salas e rede", "Licenças, Calling Plan, Operator Connect, Direct Routing, Shared Calling, chamadas de emergência, equipamentos de sala, QoS e Network Planner.",
         "Escolha a conexão telefônica para três empresas diferentes e explique o motivo."),
        ("Reuniões, webinars e eventos", "Políticas e modelos de reunião, Teams Premium, gravação, transcrição, audioconferência, webinars e town halls.",
         "Compare reunião, webinar e town hall em uma tabela com público, interação e registro."),
        ("Teams Phone", "Números, portabilidade, planos de discagem, roteamento, atendedor automático, filas de chamada, SBC e gravação de conformidade. É a área de maior peso.",
         "Desenhe um atendimento com menu, horário comercial, fila e mensagem fora do horário."),
        ("Salas, aparelhos e simulados", "Teams Rooms no Windows e no Android, contas de recurso, Intune, telefones, atualização, monitoramento e problemas.",
         "Planeje uma sala pequena e uma grande, com licença e equipamento. Depois, faça simulados."),
    ],
    confusoes=[
        ("Calling Plan x Operator Connect x Direct Routing", "No Calling Plan, a Microsoft fornece a telefonia. No Operator Connect, uma operadora parceira. No Direct Routing, você liga a sua operadora por um SBC."),
        ("Atendedor automático x fila de chamada", "O atendedor oferece o menu e direciona. A fila segura e distribui as chamadas para pessoas."),
        ("Webinar x town hall", "O webinar costuma ter inscrição e mais interação. O town hall é feito para falar com públicos grandes."),
        ("Teams Rooms Basic x Pro", "O Basic atende ao essencial. O Pro inclui recursos avançados de sala e gerenciamento."),
        ("CVI x Direct Guest Join", "CVI liga equipamentos de vídeo de terceiros ao Teams. Direct Guest Join permite a uma sala entrar em reunião de outro serviço."),
    ],
    vale="Vale a pena para quem cuida de telefonia, salas de reunião e voz no Microsoft Teams. Conhecer redes e telefonia ajuda bastante. Se o seu trabalho é a administração geral do Teams, a MS-700 é mais indicada.",
    compara=("MS-700", "MS-721 ou MS-700: qual combina com você?", [
        "A MS-721 é para comunicação: Teams Phone, reuniões, salas e aparelhos.",
        "A MS-700 é para administração: equipes, canais, aplicativos, políticas e colaboração externa.",
        "Quem quer as duas normalmente ganha base com a MS-700 e depois aprofunda com a MS-721.",
    ]),
    dica="Em telefonia, descubra quem fornece a linha e onde está a operadora. Isso aponta o tipo de conexão.",
),

"AB-650": dict(
    semanas=[
        ("Locatário e serviços", "Marca, domínios, licenças, Microsoft 365 Backup, rede, integridade dos serviços, caixas de e-mail, Teams, SharePoint e OneDrive.",
         "Em um ambiente de teste, crie um usuário, dê uma licença por grupo e veja a integridade dos serviços."),
        ("Identidade e acesso", "Usuários, convidados, grupos, funções, PIM, unidades administrativas, autenticação, redefinição de senha e Acesso Condicional.",
         "Crie uma regra de Acesso Condicional em modo somente relatório e analise o resultado."),
        ("Segurança e dados", "Defender for Office 365, ameaças, simulações de ataque, DLP, rótulos, retenção, alertas e DSPM para IA.",
         "Escolha um dado sensível e escreva como classificá-lo, protegê-lo e guardá-lo."),
        ("Copilot, agentes e simulados", "Preparação para o Copilot, excesso de compartilhamento, busca na web, conectores, Agent 365, identidade, registro e controle de agentes.",
         "Faça uma lista de verificação antes de liberar o Copilot para uma equipe. Depois, faça simulados."),
    ],
    confusoes=[
        ("Função x grupo", "A função dá poderes de administração. O grupo reúne pessoas para dar acesso, licença ou comunicação."),
        ("PIM x Acesso Condicional", "O PIM libera funções por tempo limitado. O Acesso Condicional decide se um acesso é permitido e em que condição."),
        ("DLP x rótulo de confidencialidade", "A DLP evita o uso ou envio indevido. O rótulo classifica e pode proteger o conteúdo."),
        ("Licença do Copilot x permissão aos dados", "A licença libera o recurso. O Copilot continua usando só o que a pessoa já pode acessar."),
        ("Agente x conector", "O agente ajuda a cumprir tarefas. O conector traz dados de outro sistema."),
    ],
    vale="Vale a pena para administradores do Microsoft 365 que também vão cuidar do Copilot e de agentes. Ela junta identidade, segurança, dados e IA. Se você está começando na administração, faça a AB-900 antes.",
    compara=("AB-900", "AB-900 ou AB-650: qual fazer primeiro?", [
        "A AB-900 é de nível Fundamentals e apresenta a administração do Microsoft 365 e do Copilot.",
        "A AB-650 é de nível Associate. Ela cobra configurar, proteger e resolver problemas.",
        "Sem experiência, siga AB-900 e depois AB-650. Com prática como administrador, você pode ir direto à AB-650.",
    ]),
    dica="Nas questões de Copilot, pense primeiro nas permissões dos arquivos. Muitos riscos vêm de dados compartilhados demais.",
),

"AB-410": dict(
    semanas=[
        ("Base e dados", "Requisitos, ambientes, soluções, ALM, tabelas, colunas, relacionamentos, exibições, formulários e segurança no Dataverse.",
         "Modele um controle de pedidos com três tabelas e defina quem vê cada registro."),
        ("Aplicativos", "Apps baseados em modelo, páginas generativas, apps de tela, componentes, variáveis, coleções, acessibilidade, erros e o Monitor.",
         "Crie um app de tela simples, provoque um erro e encontre a causa com o Monitor."),
        ("Fluxos de automação", "Gatilhos, conectores, aprovações, condições, repetições, testes e tratamento de falhas.",
         "Faça um fluxo de aprovação e teste aprovação, recusa e falha."),
        ("Prompts, regras e simulados", "Prompts e modelos no AI Hub, regras de negócio, fluxos de processo e colunas calculadas, de rollup e de fórmula.",
         "Use um prompt em um fluxo para resumir um texto e confira o resultado. Depois, faça simulados."),
    ],
    confusoes=[
        ("App de tela x baseado em modelo", "No app de tela, você desenha a interface. No baseado em modelo, a interface nasce dos dados, formulários e exibições."),
        ("Regra de negócio x fluxo de nuvem", "A regra age nos dados e formulários do Dataverse. O fluxo automatiza passos e conversa com vários sistemas."),
        ("Fluxo de nuvem x fluxo de processo empresarial", "O de nuvem executa tarefas. O de processo mostra às pessoas as etapas do trabalho."),
        ("Coluna calculada x rollup", "A calculada usa valores de um registro e relacionados. A rollup soma ou agrupa valores de muitos registros."),
        ("Variável x coleção", "A variável guarda um valor ou registro. A coleção guarda uma tabela de itens no app."),
    ],
    vale="Vale a pena para quem cria aplicativos e automações no Power Platform com pouco código. É útil para analistas, consultores e pessoas de negócio com perfil técnico. Se o Power Platform é novo para você, faça a PL-900 antes.",
    compara=("AB-400", "AB-410 ou AB-400: qual escolher?", [
        "A AB-410 é para quem constrói com pouco código: dados, aplicativos, fluxos, prompts e regras.",
        "A AB-400 é para quem programa: plug-ins, componentes, APIs, integrações e apps em código.",
        "Se você não programa, escolha a AB-410. Se escreve código e quer estender a plataforma, veja a AB-400.",
    ]),
    dica="Escolha a solução mais simples que atende ao requisito. Se a plataforma já faz, não é preciso criar algo novo.",
),

"AB-400": dict(
    semanas=[
        ("Arquitetura e ALM", "Autenticação, segurança, tipos de tabela, onde colocar a lógica, soluções, camadas, variáveis de ambiente, pipelines e CI/CD.",
         "Para três requisitos, decida entre regra de negócio, fluxo, script e plug-in. Explique cada escolha."),
        ("Experiência do usuário", "Scripts de cliente, API do cliente, comandos, componentes PCF, apps em código, conexões, segurança e desempenho.",
         "Crie um componente PCF simples e use-o em um app de teste."),
        ("Extensão da plataforma", "Plug-ins, imagens, APIs personalizadas, Web API, serviço da organização, limites, conectores, servidores MCP e agentes. É a área de maior peso.",
         "Escreva um plug-in que valide um registro e teste em duas etapas do processamento."),
        ("Integrações e simulados", "Eventos, Azure, Service Bus, Functions, webhooks, sincronização e monitoramento.",
         "Envie um evento do Dataverse para uma Function. Depois, faça simulados."),
    ],
    confusoes=[
        ("Plug-in x script de cliente", "O plug-in roda no servidor. O script roda na tela da pessoa."),
        ("PCF x recurso da web", "O PCF é um componente reutilizável feito para a plataforma. O recurso da web é um arquivo usado pelos formulários e páginas."),
        ("Tabela virtual x elástica", "A virtual mostra dados que ficam fora do Dataverse. A elástica guarda grandes volumes no Dataverse."),
        ("API personalizada x conector personalizado", "A API cria uma operação no Dataverse. O conector permite que apps e fluxos usem um serviço."),
        ("Imagem anterior x posterior", "A anterior mostra os dados antes da mudança. A posterior mostra os dados depois."),
    ],
    vale="Vale a pena para programadores que estendem o Power Platform e o Dataverse. É bom conhecer C#, JavaScript e APIs. Quem cria soluções com pouco código aproveita mais a AB-410.",
    compara=("AB-410", "AB-400 ou AB-410: qual a diferença?", [
        "A AB-400 cobra programação: plug-ins, scripts, componentes, APIs e integrações.",
        "A AB-410 cobra construção com pouco código: apps, dados, fluxos e prompts.",
        "Fazer a AB-410 antes ajuda a entender o que já vem pronto. Assim, você só programa quando é preciso.",
    ]),
    dica="Veja onde a regra precisa valer. Se deve valer sempre, mesmo fora da tela, pense no servidor.",
),

"AB-620": dict(
    semanas=[
        ("Planejar o agente", "Integração, identidade, canais, público, IA responsável, segurança, governança e componentes reutilizáveis.",
         "Escreva em uma página o objetivo, o público, os dados e os limites de um agente."),
        ("Configurar no Copilot Studio", "Instruções, habilidades, memória, modelos, fluxos de trabalho, participação humana, parâmetros e tratamento de erros. É a área de maior peso.",
         "Crie um agente com um fluxo que peça aprovação humana antes de agir."),
        ("Integrar e ampliar", "Conectores, servidores MCP, fluxos como ferramentas, Foundry IQ, Fabric IQ e colaboração entre agentes.",
         "Ligue o agente a uma fonte de dados e teste perguntas com e sem resposta na fonte."),
        ("Testar, publicar e simulados", "Conjuntos de teste, métodos de avaliação, comparação de modelos, soluções, variáveis de ambiente e pipelines.",
         "Crie dez perguntas de teste, corrija uma falha e rode tudo de novo. Depois, faça simulados."),
    ],
    confusoes=[
        ("Instrução x habilidade", "A instrução orienta o comportamento geral. A habilidade reúne orientações para um tipo de tarefa."),
        ("Ferramenta x fonte de conhecimento", "A ferramenta permite agir ou consultar um sistema. A fonte ajuda a responder."),
        ("Conector x servidor MCP", "O conector liga a plataforma a um serviço. O MCP oferece ferramentas em um padrão que agentes entendem."),
        ("Memória x conhecimento", "A memória guarda contexto de uma pessoa ou conversa. O conhecimento vem de dados da empresa."),
        ("Agente único x vários agentes", "Um agente resolve tarefas próximas. Vários dividem trabalhos diferentes e se coordenam."),
    ],
    vale="Vale a pena para quem cria ou vai criar agentes no Copilot Studio. Serve a makers, consultores e desenvolvedores. Se você quer só usar o Copilot no trabalho, a AB-730 é mais indicada.",
    compara=("AI-103", "AB-620 ou AI-103: qual escolher?", [
        "A AB-620 é centrada no Copilot Studio: agentes, fluxos, ferramentas e dados da empresa.",
        "A AI-103 é centrada no Microsoft Foundry e pede mais desenvolvimento em código.",
        "Prefere pouco código e Power Platform? AB-620. Programa soluções de IA no Azure? AI-103.",
    ]),
    dica="Agentes com ações importantes precisam de limite, permissão mínima, testes e, se preciso, aprovação humana.",
),

"MB-800": dict(
    semanas=[
        ("Configuração inicial", "Empresa, pacotes de configuração, migração, usuários, permissões, relatórios, filas de trabalho, séries numéricas, dimensões e aprovações.",
         "Em uma avaliação do Business Central, crie uma empresa e uma dimensão padrão."),
        ("Finanças", "Plano de contas, grupos de lançamento, diários, bancos, contas a pagar e a receber, moedas, diferimentos e ativos fixos.",
         "Lance uma fatura e siga as entradas até o razão."),
        ("Vendas, compras e estoque", "Itens, locais, métodos de custo, clientes, fornecedores, preços e descontos.",
         "Cadastre um item e um preço especial de venda. Confira o valor em um pedido."),
        ("Operações e simulados", "Compras, vendas, recebimentos, devoluções, diários, conciliação, análise de dados e personalização.",
         "Faça um ciclo de compra e um de venda do começo ao fim. Depois, faça simulados."),
    ],
    confusoes=[
        ("Grupo geral x específico de lançamento", "O geral combina origem e produto para achar contas. O específico liga clientes, fornecedores, bancos ou estoque às suas contas."),
        ("Dimensão x conta contábil", "A conta mostra a natureza do valor. A dimensão ajuda a analisar, como por projeto ou departamento."),
        ("Personalizar x customizar página", "Personalizar muda a visão de um usuário. Customizar muda a página para um perfil."),
        ("Receber x faturar", "Receber registra a chegada. Faturar registra a cobrança."),
        ("Entrada de item x de valor", "A de item mostra a quantidade. A de valor mostra o custo."),
    ],
    vale="Vale a pena para consultores e analistas que implantam ou apoiam o Business Central. Conhecer processos de finanças, compras e vendas ajuda muito. Para grandes empresas que usam o Dynamics 365 Finance, a MB-310 combina mais.",
    compara=("MB-820", "MB-800 ou MB-820: qual escolher?", [
        "A MB-800 é funcional: configurar e usar o Business Central conforme o negócio.",
        "A MB-820 é técnica: programar extensões com a linguagem AL.",
        "Consultores de negócio devem fazer a MB-800. Programadores podem ir à MB-820, mas entender o processo ajuda.",
    ]),
    dica="Nas questões contábeis, siga o caminho: cadastro, grupo de lançamento, conta e entrada final.",
),

"MB-820": dict(
    semanas=[
        ("Arquitetura e ambiente", "Aplicativo base e de sistema, tipos de app, online e local, Visual Studio Code, arquivos de configuração, depuração e publicação.",
         "Prepare o ambiente, crie uma extensão simples e publique em um sandbox."),
        ("Objetos em AL", "Tabelas, páginas, enums, relatórios, codeunits, eventos, interfaces, permissões e consultas. É a área de maior peso.",
         "Amplie a tabela de clientes com um campo e mostre-o na página."),
        ("Lógica e experiência", "Perfis, configuração assistida, padrões de documentos, procedimentos, tipos de dados, arquivos, erros e modificadores de acesso.",
         "Crie uma validação em código e uma mensagem de erro clara."),
        ("Testes, integrações e simulados", "Codeunits de teste, telemetria, REST, JSON, APIs, OData, Isolated Storage, Copilot e agentes.",
         "Escreva um teste automático e uma API de leitura. Depois, faça simulados."),
    ],
    confusoes=[
        ("Extensão de tabela x de página", "A de tabela amplia os dados. A de página amplia o que aparece na tela."),
        ("Evento x gatilho", "O gatilho pertence a um objeto e roda em um momento dele. O evento permite que outro código reaja."),
        ("Permissão x direito (entitlement)", "A permissão define o acesso aos objetos. O direito vem da licença e limita o que pode ser concedido."),
        ("API x consumo de REST", "Na API, você oferece dados. No consumo, você chama um serviço de fora."),
        ("Relatório x consulta", "O relatório organiza dados para apresentar ou processar. A consulta junta e resume dados com eficiência."),
    ],
    vale="Vale a pena para programadores que criam ou mantêm extensões do Business Central em AL. É bom já saber programar e conhecer processos de negócio. Para configurar sem programar, prefira a MB-800.",
    compara=("MB-800", "MB-820 ou MB-800: qual a diferença?", [
        "A MB-820 cobra programação: objetos AL, testes, APIs e publicação de extensões.",
        "A MB-800 cobra o uso e a configuração: finanças, compras, vendas e operações.",
        "Se você programa, MB-820. Se conversa com o cliente e configura o sistema, MB-800.",
    ]),
    dica="Estenda o padrão, sem tentar alterar o aplicativo base. Essa ideia resolve muitas questões.",
),

}
