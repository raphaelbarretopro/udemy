# -*- coding: utf-8 -*-
"""
Continuação do conteudo_extra.py (lote 4; mesmos campos e mesmas regras).
Baseado nas habilidades medidas publicadas pela Microsoft para cada exame.
"""

EXTRA5 = {

"MB-310": dict(
    semanas=[
        ("Plano de contas e diários", "Contas principais, dimensões financeiras, estruturas, moedas, diários, vouchers, aprovações, controles e operações entre empresas.",
         "Monte uma estrutura de contas simples e decida quais dimensões são obrigatórias."),
        ("Caixa, impostos e fechamento", "Bancos, conciliação, previsão de caixa, impostos, retenção, consolidação, relatórios, fechamento e gestão de custos.",
         "Escreva a lista de passos do fechamento de um mês, na ordem correta."),
        ("Contas a receber e a pagar", "Clientes, crédito, cobrança, assinaturas, fornecedores, faturas, pagamentos e despesas.",
         "Siga uma fatura de cliente até o pagamento e uma de fornecedor até a baixa."),
        ("Orçamento, ativos e simulados", "Planejamento e controle de orçamento, grupos e livros de ativos, aquisição, depreciação e baixa.",
         "Crie um ativo, calcule a depreciação e confira o lançamento. Depois, faça simulados."),
    ],
    confusoes=[
        ("Conta principal x dimensão", "A conta mostra o que é o valor. A dimensão mostra de onde ou de quem ele é, como departamento."),
        ("Consolidação x eliminação", "Consolidar junta os números das empresas. Eliminar retira operações feitas entre elas."),
        ("Planejamento x controle de orçamento", "O planejamento define quanto se espera gastar. O controle verifica se o gasto cabe no limite."),
        ("Perfil x definição de lançamento", "O perfil liga clientes, fornecedores ou ativos a contas. A definição gera linhas de lançamento conforme regras."),
        ("Moeda contábil x de relatório", "A contábil é a principal da empresa. A de relatório permite ver os valores em outra moeda."),
    ],
    vale="Vale a pena para consultores e analistas que trabalham com o Dynamics 365 Finance. É importante conhecer contabilidade e processos financeiros. Para empresas que usam o Business Central, a MB-800 é a opção certa.",
    compara=("MB-800", "MB-310 ou MB-800: qual escolher?", [
        "A MB-310 trata do Dynamics 365 Finance, com finanças em profundidade e operações entre várias empresas.",
        "A MB-800 trata do Business Central e cobre também compras, vendas e estoque.",
        "Escolha pelo produto que a empresa usa. A base contábil ajuda nas duas.",
    ]),
    dica="Separe o cenário em cadastro, operação, lançamento e fechamento. O erro costuma estar em uma dessas etapas.",
),

"MB-330": dict(
    semanas=[
        ("Produtos", "Produtos e variantes, modelos, listas de materiais, categorias, atributos, dimensões de estoque, reservas, unidades, preços e custos.",
         "Cadastre um produto com variantes e defina o que será controlado por lote ou série."),
        ("Estoque e ativos", "Diários, transferências, fechamento, bloqueio, qualidade, quarentena, manutenção e ordens de serviço.",
         "Siga um item recebido, testado e liberado para uso."),
        ("Compras e vendas", "Fornecedores, requisições, pedidos, contratos, custo de importação, clientes, vendas, devoluções e datas de entrega.",
         "Faça um ciclo de compra e um de venda e anote quando o estoque muda."),
        ("Armazém, planejamento e simulados", "Locais, trabalhos, ondas, cargas, entrada, saída, transporte, cobertura e planejamento mestre.",
         "Desenhe o caminho de um item do recebimento à expedição. Depois, faça simulados."),
    ],
    confusoes=[
        ("Grupo de dimensão de armazenamento x rastreamento", "O de armazenamento define onde o item está. O de rastreamento define lote e série."),
        ("Ordem de qualidade x quarentena", "A ordem de qualidade testa o item. A quarentena separa o item até a liberação."),
        ("ATP x CTP", "ATP verifica o que está disponível para prometer. CTP considera também a capacidade de produzir ou obter."),
        ("Diretiva de local x modelo de trabalho", "A diretiva indica o local de pegar ou guardar. O modelo define os passos do trabalho."),
        ("Contrato de compra x pedido", "O contrato combina condições por um período. O pedido solicita uma compra."),
    ],
    vale="Vale a pena se você já está perto de terminar os estudos: a MB-330 se aposenta em 01/02/2027. Quem está começando deve olhar a AB-330, que está em beta, antes de decidir.",
    compara=("AB-330", "MB-330 ou AB-330: qual escolher?", [
        "A MB-330 cobre as áreas tradicionais do Supply Chain Management e se aposenta em 01/02/2027.",
        "A AB-330 está em beta e organiza o conteúdo por processos, como da compra ao pagamento e do pedido ao recebimento.",
        "Estudo avançado e prova marcada: MB-330. Começando agora: veja a AB-330.",
    ]),
    dica="Desenhe o caminho do item: entrada, local, reserva, saída e custo. Isso ajuda a achar a configuração certa.",
),

"AB-330": dict(
    semanas=[
        ("Produtos e planejamento", "Ciclo de vida, variantes, listas de materiais, fórmulas, custos, previsão, calendários, cobertura e planejamento mestre.",
         "Cadastre um produto e explique como o plano decide quando comprar ou transferir."),
        ("Estoque e armazém", "Locais, diretivas, ondas, cargas, etiquetas, entrada, saída, contagem, transferências e qualidade.",
         "Siga um item do recebimento à expedição e marque cada trabalho gerado."),
        ("Pedidos, clientes e produção", "Prazos, preços, cotações, vendas, reservas, devoluções, operações entre empresas, recursos, rotas e programação.",
         "Crie um pedido de venda e compare as datas com e sem estoque disponível."),
        ("Compras, pagamento e simulados", "Fornecedores, requisições, cotações, contratos, pedidos, recebimento, custo de importação e políticas. É a área de maior peso.",
         "Faça o ciclo da requisição ao recebimento. Depois, faça simulados."),
    ],
    confusoes=[
        ("Lista de materiais x fórmula", "A lista mostra componentes de um produto montado. A fórmula é comum em produtos de processo e pode ter coprodutos."),
        ("Reserva x bloqueio", "A reserva guarda o item para uma demanda. O bloqueio impede o uso."),
        ("Capacidade finita x infinita", "A finita respeita o limite dos recursos. A infinita planeja sem esse limite."),
        ("Requisição x pedido de compra", "A requisição é um pedido interno. O pedido de compra vai para o fornecedor."),
        ("Onda x carga", "A onda libera trabalhos de separação. A carga reúne o que será transportado."),
    ],
    vale="Vale a pena para consultores do Dynamics 365 Supply Chain Management que querem a nova geração da certificação. Ela está em beta, então confira a página oficial antes de agendar. Quem já está pronto para a MB-330 pode fazê-la antes de 01/02/2027.",
    compara=("MB-330", "AB-330 ou MB-330: o que muda?", [
        "As duas tratam de produtos, estoque, armazém, compras, vendas e planejamento.",
        "A AB-330 organiza a prova por processos do negócio. A parte de compras até o pagamento tem o maior peso.",
        "A MB-330 se aposenta em 01/02/2027. Para quem começa agora, a AB-330 tende a ser o caminho.",
    ]),
    dica="Pense no processo inteiro, não só na tela. Pergunte o que veio antes e o que deve acontecer depois.",
),

"MB-500": dict(
    semanas=[
        ("Arquitetura e ferramentas", "Nuvem e local, ferramentas de IA, ambientes, pacotes, Visual Studio, modelos, metadados, Azure DevOps e GitHub.",
         "Abra um projeto, crie um modelo de extensão e faça um commit."),
        ("Elementos e dados", "Formulários, menus, rótulos, controles, tabelas, exibições, consultas, mapas e entidades de dados.",
         "Amplie uma tabela e um formulário com um campo novo."),
        ("X++ e testes", "Dados, transações, classes, herança, Chain of Command, eventos, SysOperation, lotes, fluxos e SysTest. É a área de maior peso.",
         "Use Chain of Command para ampliar um método e escreva um teste."),
        ("Relatórios e integrações", "SSRS, Excel, REST, SOAP, OData, serviços personalizados, projetos de dados, Power Platform e Azure.",
         "Exporte uma entidade, altere um valor de teste e importe de novo."),
        ("Segurança, desempenho e simulados", "Funções, deveres, privilégios, segurança de dados, consultas, cache, rastreamento e otimização.",
         "Encontre uma consulta lenta e explique duas formas de melhorar. Depois, faça simulados."),
    ],
    confusoes=[
        ("Chain of Command x evento", "Chain of Command envolve um método e deve chamar o próximo da cadeia. O evento reage quando algo ocorre."),
        ("Função x dever x privilégio", "O privilégio libera uma ação. O dever reúne privilégios. A função reúne deveres e privilégios para um cargo."),
        ("Entidade de dados x tabela", "A tabela guarda os dados. A entidade os apresenta de forma útil para importação, exportação e integração."),
        ("Integração síncrona x assíncrona", "Na síncrona, quem chama espera a resposta. Na assíncrona, o trabalho segue e termina depois."),
        ("Exibição x consulta", "A exibição apresenta dados de uma ou mais tabelas. A consulta define como buscar e filtrar."),
    ],
    vale="Vale a pena para programadores dos apps de finanças e operações do Dynamics 365. É preciso praticar X++ e conhecer o ambiente de desenvolvimento. Se você configura processos sem programar, veja a MB-310.",
    compara=("MB-820", "MB-500 ou MB-820: qual escolher?", [
        "A MB-500 é para programar finanças e operações com X++.",
        "A MB-820 é para programar o Business Central com AL.",
        "As duas são para desenvolvedores, mas de produtos diferentes. Escolha pelo sistema usado no seu trabalho.",
    ]),
    dica="Procure a forma de estender sem alterar o código padrão. Essa costuma ser a direção certa.",
),

"AB-210": dict(
    semanas=[
        ("Base do Dynamics 365 Sales", "Caixas de e-mail, processos, linha do tempo, importação, segurança, Microsoft 365, produtos, famílias e listas de preço.",
         "Crie um produto, uma lista de preço e uma oportunidade com esse produto."),
        ("Vendas com IA", "Estratégia, Copilot, agentes, Dataverse, planos, créditos, Sales accelerator, pontuação preditiva, inteligência de conversa, previsões e metas.",
         "Escolha três tarefas de um vendedor e explique qual recurso de IA ajuda em cada uma."),
        ("Leads e oportunidades", "Qualificação, Sales Qualification Agent, Sales Development Agent, Sales Opportunity Agent e Sales Research Agent.",
         "Compare o modo só pesquisa e o modo pesquisa e contato. Escreva quando usar cada um."),
        ("Extensão e simulados", "App móvel, chamadas no Teams, SMS, Power Automate, Power Apps e Power BI.",
         "Crie um fluxo que avise o vendedor sobre uma oportunidade parada. Depois, faça simulados."),
    ],
    confusoes=[
        ("Lead x oportunidade", "O lead é um possível cliente a qualificar. A oportunidade é uma venda possível já em andamento."),
        ("Sales Qualification Agent x Sales Research Agent", "O primeiro ajuda a qualificar leads. O segundo ajuda a pesquisar e analisar informações de vendas."),
        ("Pontuação preditiva x previsão", "A pontuação estima a chance de um lead ou oportunidade. A previsão estima o resultado de vendas."),
        ("Só pesquisa x pesquisa e contato", "No primeiro modo, o agente reúne informações. No segundo, também participa do contato."),
        ("Meta x métrica da meta", "A meta define o alvo. A métrica define o que será contado ou somado."),
    ],
    vale="Vale a pena para consultores e administradores que configuram o Dynamics 365 Sales e vão usar agentes de IA. É bom conhecer processos de venda. Para atendimento e casos de clientes, veja a MB-230.",
    compara=("MB-230", "AB-210 ou MB-230: qual escolher?", [
        "A AB-210 trata de vendas: leads, oportunidades, produtos, previsões e agentes de vendas.",
        "A MB-230 trata de atendimento: casos, artigos, SLAs, filas e roteamento.",
        "Escolha pelo time que você apoia: vendas ou atendimento ao cliente.",
    ]),
    dica="Nos cenários com agentes, veja se o vendedor quer qualificar, pesquisar ou avançar uma oportunidade.",
),

"AB-250": dict(
    semanas=[
        ("Implantação e administração", "Modo integrado, conectores, soluções, ALM, usuários, funções, perfis de capacidade e diagnóstico.",
         "Faça uma lista de verificação para preparar um ambiente e criar o primeiro atendente."),
        ("Canais", "Chat, mensagens, voz, números, gravação, transcrição, tradução, identificação, campanhas e planejamento de equipe. É a área de maior peso.",
         "Desenhe um atendimento por chat e outro por voz, do primeiro contato ao encerramento."),
        ("IA e distribuição do trabalho", "Resumos, perguntas, conhecimento, agentes de voz, IVR, Copilot Studio, filas, classificação, capacidade e roteamento.",
         "Crie no papel uma regra que leve o cliente ao atendente com a habilidade certa."),
        ("Experiência, análise e simulados", "Sessões, roteiros, macros, notificações, produtividade, painéis e relatórios.",
         "Escolha três medidas de atendimento e explique como agir se cada uma piorar. Depois, faça simulados."),
    ],
    confusoes=[
        ("IVR x agente de voz", "O IVR pode usar menus e teclas. O agente de voz entende fala e conversa para resolver ou encaminhar."),
        ("Consulta x transferência", "Na consulta, o atendente pede ajuda e continua na conversa. Na transferência, outra pessoa assume."),
        ("Capacidade x habilidade", "A capacidade define quanto trabalho cabe. A habilidade define quem sabe tratar o assunto."),
        ("Chat proativo x campanha ativa", "O chat proativo convida quem está no site. A campanha inicia contatos com pessoas selecionadas."),
        ("DTMF x linguagem natural", "DTMF usa as teclas do telefone. Linguagem natural entende o que a pessoa fala."),
    ],
    vale="Vale a pena para quem implanta ou administra o Dynamics 365 Contact Center. Experiência com canais, voz e atendimento ajuda bastante. Para aprender primeiro sobre casos, SLAs e base de conhecimento, veja a MB-230.",
    compara=("MB-230", "AB-250 ou MB-230: qual a diferença?", [
        "A AB-250 trata da central de contato: canais, voz, agentes, distribuição e análise.",
        "A MB-230 trata do serviço ao cliente: casos, conhecimento, SLAs e processos de atendimento.",
        "Se o foco é voz, chat e central de contato, AB-250. Se é resolver casos, MB-230.",
    ]),
    dica="Siga a conversa: canal, identificação, classificação, fila, atendente e encerramento. Veja em qual etapa está o problema.",
),

"AB-730": dict(
    semanas=[
        ("Base e uso responsável", "Como o Copilot usa contexto, Work IQ, web e dados da empresa; privacidade, erros, injeção de prompt, excesso de confiança e revisão humana.",
         "Faça uma pergunta ao Copilot, abra as fontes e confira se a resposta está correta."),
        ("Prompts e conversas", "Objetivo, contexto, fonte, formato, escolha de modelo, refinamento, prompts salvos e agendados, memória e Notebooks.",
         "Escreva um prompt simples, melhore duas vezes e compare os resultados."),
        ("Conteúdo e reuniões", "Word, Excel, PowerPoint, imagens, gráficos, conectores, preparação e resumo de reuniões, Facilitator e Pages.",
         "Use um documento de teste para criar um resumo e uma apresentação. Revise os dois."),
        ("Agentes, Cowork e simulados", "Agentes prontos e personalizados, tarefas com várias etapas, habilidades, limites, acompanhamento e revisão.",
         "Planeje uma tarefa para o Cowork e escreva o que deve ser conferido no fim. Depois, faça simulados."),
    ],
    confusoes=[
        ("Copilot Chat x agente", "O chat ajuda em várias perguntas. O agente é preparado para um objetivo ou área."),
        ("Agente pronto x personalizado", "O pronto já vem para um uso comum. O personalizado é criado para uma necessidade da empresa."),
        ("Page x Notebook", "A Page transforma uma resposta em conteúdo para editar em equipe. O Notebook reúne fontes e trabalho sobre um tema."),
        ("Prompt x instrução", "O prompt pede uma tarefa. A instrução orienta como o Copilot deve agir em várias conversas."),
        ("Agente x Cowork", "O agente atende a um objetivo definido. O Cowork ajuda a realizar trabalhos com várias etapas."),
    ],
    vale="Vale a pena para quem usa o Microsoft 365 no trabalho e quer aproveitar melhor o Copilot. Não pede programação. Se você lidera equipes e decide sobre a adoção de IA, veja também a AB-731.",
    compara=("AB-731", "AB-730 ou AB-731: qual escolher?", [
        "A AB-730 é para usar IA no dia a dia: prompts, documentos, reuniões e agentes.",
        "A AB-731 é para liderar a mudança: valor para o negócio, escolha de soluções, riscos e adoção.",
        "Quem usa as ferramentas começa pela AB-730. Quem decide e conduz projetos de IA pode escolher a AB-731.",
    ]),
    dica="Uma resposta bem escrita pode estar errada. Procure a alternativa que protege dados e confere as fontes.",
),

"AB-731": dict(
    semanas=[
        ("Valor da IA generativa", "Tipos de IA, modelos prontos e ajustados, tokens, custo, retorno, erros, confiança, vieses, prompts, RAG e qualidade dos dados.",
         "Escolha um processo da empresa e estime o ganho, o custo e o risco de usar IA."),
        ("Soluções da Microsoft", "Copilot, Chat, Copilot Studio, Graph, Researcher, Analyst, Foundry, Azure AI Search e a decisão de criar, comprar ou ampliar.",
         "Associe cinco necessidades a uma solução e explique por que ela atende."),
        ("Adoção responsável", "IA responsável, governança, conselho de IA, equipe de adoção, barreiras, campeões, segurança e formas de cobrança.",
         "Monte um plano simples com responsáveis, treinamento, medidas e regras de uso."),
        ("Revisão e simulados", "Revise as duas áreas de maior peso: valor da IA e soluções da Microsoft.",
         "Faça simulados e, em cada erro, marque se faltou entender o negócio, a ferramenta ou o risco."),
    ],
    confusoes=[
        ("Criar x comprar x ampliar", "Criar faz uma solução própria. Comprar usa algo pronto. Ampliar adapta uma solução que já existe."),
        ("RAG x ajuste fino", "RAG entrega dados na hora da pergunta. O ajuste fino muda o modelo com exemplos."),
        ("Researcher x Analyst", "O Researcher ajuda em pesquisas com várias fontes. O Analyst ajuda a analisar dados."),
        ("Copilot Studio x Foundry", "O Copilot Studio cria agentes com pouco código. O Foundry dá mais controle para desenvolver soluções de IA."),
        ("Conselho de IA x equipe de adoção", "O conselho orienta estratégia e regras. A equipe de adoção ajuda as pessoas a usar."),
    ],
    vale="Vale a pena para líderes, gestores e consultores que decidem onde e como usar IA. Ela cobra visão de negócio, riscos e adoção, sem programação. Para aprender o uso diário do Copilot, faça a AB-730.",
    compara=("AB-730", "AB-731 ou AB-730: qual fazer primeiro?", [
        "A AB-731 trata de estratégia: valor, escolha de soluções, governança e adoção.",
        "A AB-730 trata de uso: prompts, documentos, reuniões e agentes no trabalho.",
        "Se você quase não usou o Copilot, a AB-730 ajuda como base. Líderes com experiência podem ir direto à AB-731.",
    ]),
    dica="Escolha a opção ligada a um problema real do negócio, com ganho que possa ser medido e risco controlado.",
),

"AB-100": dict(
    semanas=[
        ("Planejar a solução", "Requisitos, qualidade dos dados, estratégia, agentes, modelos, prompts, Centro de Excelência, custos, retorno e a decisão de criar, comprar ou ampliar. É a área de maior peso.",
         "Escolha um processo e escreva o problema, os dados, o ganho, o custo e o risco."),
        ("Desenhar agentes e extensões", "Copilot Studio, Microsoft 365, Foundry, tarefas, autonomia, tópicos, fluxos, MCP, Computer Use e modelos próprios.",
         "Desenhe dois agentes e diga quando um deles deve chamar o outro ou uma pessoa."),
        ("Integrar com o Dynamics 365 e o Power Platform", "Vendas, atendimento, finanças, cadeia de suprimentos, AI Hub, apps, conectores e fontes de conhecimento.",
         "Monte um desenho que una dois aplicativos da empresa a um agente."),
        ("Implantar, proteger e simulados", "Monitoramento, testes, ajuste, ALM, segurança, governança e IA responsável.",
         "Defina cinco testes, três medidas de sucesso e um plano para voltar atrás. Depois, faça simulados."),
    ],
    confusoes=[
        ("Agente de tarefa x autônomo", "O de tarefa executa algo definido. O autônomo decide passos e pode agir a partir de eventos."),
        ("Ampliar o Copilot x criar agente", "Ampliar aproveita o Copilot que a pessoa já usa. Criar um agente atende a um objetivo próprio."),
        ("MCP x conector", "O MCP oferece ferramentas em um padrão para agentes. O conector liga a plataforma a um serviço."),
        ("Computer Use x API", "Computer Use opera telas de apps e sites. A API conversa direto com o sistema e, quando existe, costuma ser mais estável."),
        ("Custo total x retorno", "O custo total soma o que se gasta ao longo do tempo. O retorno compara o ganho com esse custo."),
    ],
    vale="Vale a pena para arquitetos experientes que planejam soluções de negócio com IA e agentes. É uma prova Expert e exige uma certificação Associate da lista oficial. Para ganhar prática construindo agentes, a AB-620 é um bom passo antes.",
    compara=("AB-620", "AB-620 ou AB-100: qual vem antes?", [
        "A AB-620 é para construir e testar agentes no Copilot Studio.",
        "A AB-100 é para planejar e desenhar a solução inteira, com vários produtos, custos, segurança e implantação.",
        "A AB-620 está entre as certificações que contam como pré-requisito. Para quem está construindo experiência, ela vem antes.",
    ]),
    dica="Comece pelo problema do negócio. Depois, compare usar algo pronto, ampliar ou criar, sempre com custo e controle.",
),

}
