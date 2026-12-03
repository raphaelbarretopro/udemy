# Simulado grátis da AB-900. Questões inéditas, escritas a partir do guia oficial e da documentação da Microsoft.
from simulados_formatos import multipla, simnao, lista, listas, arrastar
M365 = "Identificar recursos e objetos dos serviços do Microsoft 365"
DADOS = "Entender proteção e governança de dados no Microsoft 365 e no Copilot"
ADM = "Executar tarefas básicas de administração do Copilot e de agentes"
L = "https://learn.microsoft.com/pt-br/"

def unica(assunto, pergunta, ops, certa, expl, porques):
    return dict(tipo="unica", assunto=assunto, pergunta=pergunta, ops=[(o, i == certa, m) for i, (o, m) in enumerate(zip(ops, porques))], expl=expl)
def f(q, url):
    q["fonte"] = [L + url]
    return q

AB900 = [
    f(arrastar(M365, "A equipe de TI de uma escola vai fazer três tarefas. Ligue cada tarefa ao centro de administração.", [
        ("Criar uma caixa de correio compartilhada para a secretaria", "Exchange", "ele cuida das caixas de correio."),
        ("Criar um site para os professores", "SharePoint", "ele cuida dos sites."),
        ("Ajustar políticas de equipes e canais", "Teams", "ele cuida das equipes, dos canais e das políticas deles.")],
        ["Teams", "Exchange", "Power Platform", "SharePoint"]), "microsoft-365/admin/admin-overview/admin-center-overview"),
    f(unica(M365, "Uma padaria tem 30 funcionários e quer dar a mesma licença a todos, sem repetir a tarefa 30 vezes. O que fazer?",
        ["Criar uma política de Acesso Condicional", "Criar um site no SharePoint", "Dar a licença a um grupo em que todos são membros diretos", "Criar um rótulo de retenção"], 2,
        "Quando a licença é dada a um grupo, os membros diretos a recebem.",
        ["O Acesso Condicional decide como a pessoa entra.", "Um site não distribui licenças.", "Certa: a licença chega aos membros do grupo.", "O rótulo de retenção define por quanto tempo guardar um item."]), "entra/fundamentals/concept-group-based-licensing"),
    f(simnao(M365, "Avalie as frases sobre entrada e acesso no Microsoft Entra.", [
        ("Com o logon único (SSO), a pessoa entra uma vez e usa vários aplicativos.", True, "O mesmo login vale para os aplicativos ligados."),
        ("As regras de Acesso Condicional são aplicadas antes de a pessoa passar pela primeira etapa do login.", False, "Elas são aplicadas depois da primeira etapa."),
        ("A autorização decide o que a pessoa pode fazer.", True, "A autenticação confirma quem é a pessoa.")]), "entra/identity/conditional-access/overview"),
    f(unica(M365, "Uma gerente não consegue entrar no sistema da empresa. Onde a TI vê se uma regra de Acesso Condicional bloqueou essa entrada?",
        ["Nos detalhes do registro de entrada, no Microsoft Entra", "No centro de administração do Teams", "Na biblioteca de documentos do SharePoint", "Na Galeria de Prompts do Copilot"], 0,
        "Os detalhes da entrada mostram as regras de Acesso Condicional e o resultado de cada uma.",
        ["Certa: ali há uma aba de Acesso Condicional.", "Ele cuida de equipes e canais.", "A biblioteca guarda arquivos.", "Ela guarda e compartilha prompts."]), "entra/identity/monitoring-health/concept-sign-in-log-activity-details"),
    f(multipla(M365, "O Microsoft Defender XDR junta sinais de várias fontes para investigar ataques. Quais duas fazem parte dessa proteção?", [
        ("E-mails", True, "O e-mail é uma das fontes."),
        ("Preço das licenças", False, "Preço não é um sinal de ataque."),
        ("Dispositivos", True, "Computadores e celulares são pontos de extremidade protegidos."),
        ("Cores do site", False, "A aparência do site não é um sinal de ataque.")],
        "O Defender XDR coordena a proteção de dispositivos, identidades, e-mail e aplicativos."), "defender-xdr/microsoft-365-defender"),
    f(lista(M365, "A diretoria quer saber o quanto as contas da empresa seguem as recomendações de segurança da Microsoft. Complete a frase.",
        "A porcentagem que mostra isso é ___.",
        ["o Identity Secure Score", "o número de licenças", "a cota da caixa de correio", "o relatório de uso do Teams"], 0,
        "O Identity Secure Score mostra, em porcentagem, o quanto a empresa segue as recomendações.",
        ["Certa: mede a segurança das identidades.", "Licenças dizem o que a pessoa pode usar.", "A cota mede o espaço do e-mail.", "Esse relatório mede uso, e não segurança."]), "entra/identity/monitoring-health/concept-identity-secure-score"),
    f(unica(M365, "Um fornecedor deve ler os arquivos de um site do SharePoint, mas não pode mudar nada. Em qual grupo padrão do site colocá-lo?",
        ["Proprietários", "Membros", "Administradores", "Visitantes"], 3,
        "O grupo Visitantes tem permissão de leitura.",
        ["Os proprietários têm controle total.", "Os membros podem editar.", "Daria acesso demais.", "Certa: ele vê o conteúdo sem editar."]), "sharepoint/default-sharepoint-groups"),
    f(simnao(DADOS, "Avalie as frases sobre o Microsoft 365 Copilot e os dados da empresa.", [
        ("O Copilot só mostra dados da empresa que a pessoa já tem permissão de ver.", True, "Ele segue as permissões da pessoa."),
        ("As perguntas e as respostas são usadas para treinar os modelos de base.", False, "A Microsoft informa que elas não são usadas para isso."),
        ("O Copilot usa o Microsoft Graph para chegar ao conteúdo da empresa.", True, "O Graph dá acesso ao conteúdo e ao contexto.")]), "copilot/microsoft-365/microsoft-365-copilot-privacy"),
    f(listas(DADOS, "Escolha a solução do Microsoft Purview para cada pedido.", [
        ("Impedir o envio de números de cartão para fora da empresa", ["Prevenção contra perda de dados (DLP)", "Gerenciamento do ciclo de vida de dados", "Gerenciamento de risco interno"], 0, "A DLP pode bloquear o compartilhamento de dados sensíveis."),
        ("Guardar contratos por cinco anos e depois apagá-los", ["Prevenção contra perda de dados (DLP)", "Gerenciamento do ciclo de vida de dados", "Gerenciamento de risco interno"], 1, "A retenção guarda o conteúdo pelo tempo definido e depois pode apagar."),
        ("Perceber um funcionário que leva dados antes de se demitir", ["Prevenção contra perda de dados (DLP)", "Gerenciamento do ciclo de vida de dados", "Gerenciamento de risco interno"], 2, "Ele detecta atividades de risco de pessoas da empresa.")]), "purview/insider-risk-management"),
    f(unica(DADOS, "Um documento está criptografado por um rótulo de confidencialidade. Além de VIEW (ver), que direito a pessoa precisa ter para o Copilot usar o conteúdo na resposta?",
        ["EXTRACT (extrair)", "PRINT (imprimir)", "OWNER (proprietário)", "FORWARD (encaminhar)"], 0,
        "O Copilot só devolve esse conteúdo se a pessoa tiver VIEW e EXTRACT.",
        ["Certa: permite extrair o conteúdo.", "Imprimir não é o direito exigido.", "A pessoa não precisa ser dona do arquivo.", "Encaminhar não é o direito exigido."]), "purview/ai-m365-copilot"),
    f(unica(DADOS, "A empresa quer ver como as pessoas usam IA e se há dados sensíveis nas conversas com o Copilot. Que solução do Microsoft Purview usar?",
        ["Barreiras de informação", "DSPM para IA", "Gerenciador de Conformidade", "Gerenciamento do ciclo de vida de dados"], 1,
        "A DSPM para IA mostra a atividade de IA e ajuda a achar riscos com dados sensíveis.",
        ["Elas limitam a comunicação entre grupos.", "Certa: é feita para acompanhar o uso de IA.", "Ele acompanha ações de conformidade.", "Ele cuida do tempo em que o conteúdo é guardado."]), "purview/dspm-for-ai"),
    f(multipla(DADOS, "Arquivos de um site do SharePoint podem estar abertos para gente demais. Quais dois recursos ajudam a achar ou a conter o problema?", [
        ("Relatórios de governança de acesso a dados", True, "Eles ajudam a achar sites abertos demais."),
        ("Galeria de Prompts", False, "Ela guarda prompts do Copilot."),
        ("Política de acesso restrito ao site", True, "Ela limita o site a pessoas de um grupo."),
        ("Caixa de correio compartilhada", False, "Ela serve para o e-mail.")],
        "O relatório mostra onde está o problema, e o acesso restrito limita quem entra."), "sharepoint/data-access-governance-reports"),
    f(lista(DADOS, "Um site do SharePoint recebeu uma política de acesso restrito a um grupo. Uma pessoa de fora do grupo ainda tem um link antigo. Complete a frase.",
        "Ao abrir o link, essa pessoa ___.",
        ["pode editar tudo", "pode só ler", "não consegue acessar o conteúdo", "vira membro do grupo"], 2,
        "Quem está fora do grupo não acessa o site, mesmo com permissão ou link anterior.",
        ["O acesso está limitado ao grupo.", "Nem a leitura é permitida.", "Certa: o link antigo não basta.", "Abrir um link não coloca ninguém no grupo."]), "sharepoint/restricted-access-control"),
    f(arrastar(DADOS, "Ligue cada necessidade à ferramenta do Microsoft Purview.", [
        ("Ver quais itens guardados têm dados sensíveis", "Data Explorer", "ele mostra os itens com dados sensíveis ou rótulos."),
        ("Ver o que as pessoas fizeram com arquivos rotulados", "Activity Explorer", "ele mostra as atividades."),
        ("Procurar conteúdo em caixas de correio e sites para um processo", "eDiscovery", "ele pesquisa o conteúdo para o caso.")],
        ["eDiscovery", "Data Explorer", "Compliance Manager", "Activity Explorer"]), "purview/data-classification-data-explorer"),
    f(unica(DADOS, "O RH quer encontrar mensagens com ameaças ou assédio para analisar. Que solução do Microsoft Purview usar?",
        ["Proteção de Informações", "Conformidade de Comunicações", "Gerenciador de Conformidade", "Gerenciamento do ciclo de vida de dados"], 1,
        "A Conformidade de Comunicações ajuda a achar e a tratar mensagens inadequadas.",
        ["Ela classifica e protege conteúdo com rótulos.", "Certa: procura mensagens inadequadas.", "Ele acompanha ações de conformidade.", "Ele cuida do tempo em que o conteúdo é guardado."]), "purview/communication-compliance"),
    f(listas(ADM, "Escolha o que usar em cada pedido ao Copilot.", [
        ("Fazer uma pesquisa em várias etapas, com dados da web e do trabalho", ["Researcher", "Um agente personalizado", "Uma caixa compartilhada"], 0, "O Researcher é feito para pesquisas complexas."),
        ("Ter um ajudante com instruções próprias, focado no manual de férias", ["Researcher", "Um agente personalizado", "Uma caixa compartilhada"], 1, "O agente personalizado tem instruções e fontes próprias.")]), "copilot/microsoft-365/researcher-agent"),
    f(simnao(ADM, "Avalie as frases sobre o pagamento conforme o uso (pay-as-you-go) do Copilot.", [
        ("O custo depende do uso.", True, "A empresa paga pelo que for consumido."),
        ("O administrador usa uma política de cobrança para ligar esse pagamento ao serviço.", True, "A política de cobrança é ligada a um serviço do Copilot."),
        ("Todo usuário paga o mesmo valor fixo por mês, mesmo sem usar.", False, "Valor fixo por pessoa é o modelo de licença mensal.")]), "copilot/microsoft-365/pay-as-you-go/overview"),
    f(unica(ADM, "A empresa quer saber quantas pessoas com Copilot liberado realmente o usam. Onde olhar?",
        ["No grupo Visitantes do SharePoint", "Na política de retenção", "No registro de um domínio", "No relatório de uso do Copilot, no centro de administração do Microsoft 365"], 3,
        "O relatório de uso mostra os usuários habilitados e os usuários ativos.",
        ["Esse grupo dá permissão de leitura em um site.", "Ela define por quanto tempo guardar conteúdo.", "O domínio é o endereço da empresa.", "Certa: compara usuários habilitados e ativos."]), "microsoft-365/admin/activity-reports/microsoft-365-copilot-usage"),
    f(multipla(ADM, "Uma analista criou um prompt muito bom. Quais duas ações a Galeria de Prompts do Copilot permite?", [
        ("Salvar o prompt", True, "Ele fica guardado para usar de novo."),
        ("Comprar um domínio", False, "Isso não faz parte da galeria."),
        ("Compartilhar o prompt com a equipe", True, "O prompt pode ser usado por outras pessoas."),
        ("Dar licenças do Copilot", False, "Licenças são dadas pelo administrador.")],
        "A galeria permite salvar prompts e compartilhar com equipes."), "copilot/microsoft-365/copilot-prompt-gallery"),
    f(unica(ADM, "Um funcionário criou um agente e quer oferecê-lo a toda a empresa. O que acontece antes?",
        ["O agente aparece para todos na hora", "Um administrador analisa o pedido e pode aprovar ou recusar", "O agente vira um site do SharePoint", "O funcionário vira administrador global"], 1,
        "Agentes publicados para a empresa passam pela aprovação de um administrador.",
        ["Ele precisa ser aprovado antes.", "Certa: o administrador decide se publica.", "Agente e site são coisas diferentes.", "Criar um agente não muda a função da pessoa."]), "microsoft-365/admin/manage/manage-copilot-agents-integrated-apps"),
]
