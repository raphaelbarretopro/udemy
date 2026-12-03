# Questões dos simulados grátis nos outros formatos da prova. Também são inéditas.
# Cada chave é a posição (a partir de 0) da questão que entra no lugar da de resposta única em simulados_gratis.py.
# multipla(assunto, pergunta, [(alternativa, certa?, porquê)], explicação)
# simnao(assunto, pergunta, [(frase, verdadeira?, porquê)])
# lista(assunto, pergunta, "frase com ___", [opções], índice da certa, explicação, [porquê de cada opção])
# listas(assunto, pergunta, [(requisito, [opções], índice da certa, porquê)])
# arrastar(assunto, pergunta, [(descrição, peça certa, porquê)], [peças na ordem em que aparecem])
NUVEM, ARQ, GOV = "Conceitos de nuvem", "Arquitetura e serviços", "Gerenciamento e governança"
SCI, ENTRA = "Conceitos de segurança, conformidade e identidade", "Microsoft Entra"
SEG, CONF = "Soluções de segurança", "Soluções de conformidade"
IA, APPS, FALA = "Conceitos de IA", "Apps e agentes no Foundry", "Texto e fala"
VISAO, EXTRACAO = "Visão e imagens", "Extração de informações"

def multipla(assunto, pergunta, ops, expl): return dict(tipo="multipla", assunto=assunto, pergunta=pergunta, ops=ops, expl=expl)
def simnao(assunto, pergunta, itens): return dict(tipo="simnao", assunto=assunto, pergunta=pergunta, itens=itens)
def lista(assunto, pergunta, frase, ops, certa, expl, porques): return dict(tipo="lista", assunto=assunto, pergunta=pergunta, frase=frase, ops=ops, certa=certa, expl=expl, porques=porques)
def listas(assunto, pergunta, itens): return dict(tipo="listas", assunto=assunto, pergunta=pergunta, itens=itens)
def arrastar(assunto, pergunta, alvos, pecas): return dict(tipo="arrastar", assunto=assunto, pergunta=pergunta, alvos=alvos, pecas=pecas)

FORMATOS = {
    "AZ-900": {
        1: simnao(NUVEM, "Avalie as frases sobre os gastos de uma empresa com tecnologia.", [
            ("Comprar servidores próprios e pagar no início é uma despesa de capital (CapEx).", True, "É um investimento feito antes do uso, em bens da empresa."),
            ("Pagar só pelas horas em que uma máquina virtual ficou ligada é uma despesa operacional (OpEx).", True, "O pagamento acompanha o uso do serviço."),
            ("No pagamento conforme o uso, a empresa precisa comprar os equipamentos antes de começar.", False, "Os equipamentos são do provedor. A empresa paga pelo que usa.")]),
        2: arrastar(NUVEM, "Uma empresa vai usar três serviços. Ligue cada situação ao modelo de nuvem.", [
            ("Usar um e-mail pronto pelo navegador", "SaaS", "o programa já vem pronto para usar."),
            ("Publicar o próprio código sem cuidar do sistema operacional", "PaaS", "o provedor cuida da plataforma."),
            ("Controlar o sistema operacional de uma máquina virtual", "IaaS", "o cliente cuida do sistema operacional.")],
            ["IaaS", "SaaS", "Nuvem privada", "PaaS"]),
        3: multipla(NUVEM, "Uma empresa contratou um programa pronto, como SaaS. Quais duas tarefas continuam sendo dela?", [
            ("Trocar os discos do datacenter", False, "O equipamento físico é do provedor."),
            ("Proteger as contas dos usuários", True, "As contas e os acessos são sempre do cliente."),
            ("Atualizar o sistema operacional dos servidores", False, "No SaaS, isso é do provedor."),
            ("Cuidar dos próprios dados", True, "Os dados são sempre do cliente.")],
            "Em qualquer modelo de nuvem, o cliente cuida dos seus dados, das contas e dos acessos."),
        7: arrastar(ARQ, "Monte a organização do Azure, do nível mais alto para o mais baixo.", [
            ("1º (mais alto)", "Grupo de gerenciamento", "ele reúne assinaturas."),
            ("2º", "Assinatura", "ela reúne grupos de recursos."),
            ("3º", "Grupo de recursos", "ele reúne recursos."),
            ("4º (mais baixo)", "Recurso", "é o item em si, como uma máquina virtual.")],
            ["Recurso", "Assinatura", "Grupo de gerenciamento", "Grupo de recursos"]),
        9: listas(ARQ, "Escolha o serviço de rede certo para cada necessidade.", [
            ("Ligar o escritório ao Azure por uma conexão privada, fora da internet pública", ["Gateway de VPN", "Azure ExpressRoute", "Azure DNS"], 1, "O ExpressRoute usa uma conexão privada, feita por um provedor."),
            ("Ligar o escritório ao Azure com criptografia, pela internet", ["Gateway de VPN", "Azure ExpressRoute", "Azure DNS"], 0, "A VPN protege com criptografia o tráfego que passa pela internet."),
            ("Hospedar os registros do domínio da empresa, que ligam nomes a endereços IP", ["Gateway de VPN", "Azure ExpressRoute", "Azure DNS"], 2, "O Azure DNS hospeda domínios e responde com o endereço de cada nome.")]),
        10: lista(ARQ, "Você vai guardar vídeos por anos. Eles quase nunca são abertos, e você aceita esperar horas para recuperá-los. Complete a frase.",
            "A camada do Armazenamento de Blobs com o menor custo para guardar esses vídeos é a ___.",
            ["quente (Hot)", "esporádica (Cool)", "fria (Cold)", "de arquivo (Archive)"], 3,
            "A camada de arquivo tem o menor custo para guardar, mas os dados demoram horas para voltar.",
            ["É para acesso frequente.", "É para acesso menos frequente, mas imediato.", "É para acesso raro, mas ainda imediato.", "Certa: serve para dados que podem esperar."]),
        11: multipla(ARQ, "Seus dados precisam ter cópias em outra região do Azure. Quais duas opções de redundância fazem isso?", [
            ("Armazenamento com redundância local (LRS)", False, "As cópias ficam no mesmo datacenter."),
            ("Armazenamento com redundância geográfica (GRS)", True, "Copia os dados para uma segunda região."),
            ("Armazenamento com redundância de zona (ZRS)", False, "As cópias ficam em zonas da mesma região."),
            ("Armazenamento com redundância de zona geográfica (GZRS)", True, "Usa zonas na primeira região e copia para uma segunda região.")],
            "As opções geográficas, GRS e GZRS, copiam os dados para uma segunda região."),
        12: simnao(ARQ, "Avalie as frases sobre identidade e acesso.", [
            ("Pedir a senha e depois uma aprovação no celular é autenticação multifator (MFA).", True, "São duas provas de identidade diferentes."),
            ("O logon único (SSO) obriga a pessoa a ter uma senha para cada aplicativo.", False, "Com o SSO, um login dá acesso a vários aplicativos."),
            ("A autorização define o que a pessoa pode fazer depois de entrar.", True, "A autenticação confirma quem é. A autorização define as permissões.")]),
        13: simnao(GOV, "Avalie as frases sobre o controle de acesso por função (RBAC) do Azure.", [
            ("A função Leitor permite ver os recursos, mas não alterar.", True, "É uma função só de leitura."),
            ("Uma função dada na assinatura vale também para os grupos de recursos dentro dela.", True, "As permissões passam dos níveis de cima para os de baixo."),
            ("Toda pessoa com a função Colaborador pode dar acesso a outras pessoas.", False, "O Colaborador gerencia recursos, mas não dá acesso a outras pessoas.")]),
        14: listas(GOV, "Escolha o recurso certo para cada pedido da empresa.", [
            ("Negar a criação de recursos fora das regiões do Brasil", ["Azure Policy", "Marcas (tags)", "Azure Advisor"], 0, "O Azure Policy pode negar o que não segue a regra."),
            ("Separar os custos por departamento no relatório", ["Azure Policy", "Marcas (tags)", "Azure Advisor"], 1, "Marcas são pares de nome e valor, como Departamento: Vendas.")]),
        16: lista(GOV, "Antes de contratar, você quer saber quanto vão custar duas máquinas virtuais. Complete a frase.",
            "Para estimar o preço antes de criar os recursos, use ___.",
            ["o Azure Monitor", "a calculadora de preços do Azure", "o Azure Arc", "o Microsoft Purview"], 1,
            "A calculadora de preços estima o custo do que você escolher.",
            ["O Monitor acompanha recursos que já estão em uso.", "Certa: estima o custo antes da compra.", "O Arc gerencia recursos fora do Azure.", "O Purview cuida da governança de dados."]),
        17: multipla(GOV, "Quais duas ações ajudam a reduzir o gasto com máquinas virtuais?", [
            ("Desalocar a máquina de teste quando ela não estiver em uso", True, "A máquina desalocada para de cobrar pela computação. Os discos continuam sendo cobrados."),
            ("Criar um grupo de gerenciamento", False, "Ele organiza assinaturas, mas não muda o preço."),
            ("Comprar uma reserva para a máquina que fica ligada o ano todo", True, "O compromisso de um ou três anos reduz o preço."),
            ("Colocar um bloqueio de exclusão na máquina", False, "O bloqueio evita que ela seja apagada, mas não reduz o custo.")],
            "Pare de pagar pelo que não usa e reserve o que fica ligado sempre."),
    },
    "SC-900": {
        0: multipla(SCI, "Quais três princípios fazem parte do Zero Trust (Confiança Zero)?", [
            ("Verificar de forma explícita", True, "Cada acesso é conferido com todos os dados disponíveis."),
            ("Confiar em quem está dentro da rede", False, "Estar na rede interna não basta para ter confiança."),
            ("Usar o menor privilégio", True, "A pessoa recebe só o acesso de que precisa."),
            ("Dar acesso permanente aos administradores", False, "O acesso deve ser limitado, de preferência por tempo."),
            ("Supor que houve uma violação", True, "A empresa se prepara como se o invasor já estivesse dentro.")],
            "Os três princípios são: verificar de forma explícita, usar o menor privilégio e supor que houve uma violação."),
        1: simnao(SCI, "Avalie as frases sobre criptografia e hash.", [
            ("A criptografia simétrica usa a mesma chave para cifrar e decifrar.", True, "É uma única chave para as duas tarefas."),
            ("Com a chave certa, é possível transformar um hash de volta no texto original.", False, "O hash é um caminho sem volta e não usa decifragem."),
            ("Se um arquivo for alterado, comparar o hash dele antes e depois ajuda a perceber.", True, "Um conteúdo diferente gera outro hash.")]),
        3: lista(ENTRA, "Um aplicativo hospedado no Azure precisa abrir um cofre de chaves sem guardar senha no código. Complete a frase.",
            "Para isso, o aplicativo deve usar uma ___.",
            ["conta de convidado", "conta de administrador", "identidade gerenciada", "unidade administrativa"], 2,
            "Com a identidade gerenciada, o Azure cuida das credenciais do aplicativo.",
            ["É para pessoas de fora da empresa.", "Daria acesso demais e exigiria guardar credenciais.", "Certa: a equipe não guarda senha.", "Ela limita o alcance de funções administrativas."]),
        4: simnao(ENTRA, "Avalie as frases sobre o Acesso Condicional do Microsoft Entra.", [
            ("Ele pode pedir MFA só quando a pessoa entra de um local desconhecido.", True, "O local é um dos sinais avaliados."),
            ("Ele pode bloquear o acesso.", True, "Bloquear é uma das decisões possíveis."),
            ("Ele é verificado antes do primeiro fator de autenticação, como a senha.", False, "As políticas são aplicadas depois que o primeiro fator é concluído.")]),
        5: multipla(ENTRA, "Quais dois métodos permitem entrar sem digitar senha?", [
            ("Windows Hello para Empresas", True, "Usa biometria ou um PIN ligado ao aparelho."),
            ("Redefinição de senha por autoatendimento", False, "Serve para a pessoa trocar a própria senha."),
            ("Chave de segurança FIDO2", True, "A pessoa usa uma chave física ou do aparelho."),
            ("Proteção de senha", False, "Serve para impedir senhas fracas.")],
            "O Windows Hello para Empresas e as chaves FIDO2 são métodos sem senha."),
        7: listas(ENTRA, "Escolha o recurso do Microsoft Entra certo para cada necessidade.", [
            ("Dar uma função de administrador só por algumas horas, com aprovação", ["ID Protection", "Privileged Identity Management (PIM)", "Microsoft Entra Connect Sync"], 1, "O PIM ativa funções poderosas por tempo limitado."),
            ("Detectar contas com credenciais vazadas", ["ID Protection", "Privileged Identity Management (PIM)", "Microsoft Entra Connect Sync"], 0, "O ID Protection aponta riscos em contas e entradas."),
            ("Copiar contas do Active Directory local para a nuvem", ["ID Protection", "Privileged Identity Management (PIM)", "Microsoft Entra Connect Sync"], 2, "O Connect Sync mantém as contas locais e da nuvem em sincronia.")]),
        12: simnao(SEG, "Avalie as frases sobre o Microsoft Defender para Nuvem.", [
            ("Ele mostra uma pontuação de segurança e recomenda correções.", True, "Isso faz parte da gestão da postura de segurança."),
            ("Ele só protege recursos que estão no Azure.", False, "Ele também atende outras nuvens e o ambiente local."),
            ("Ele pode ajudar a proteger servidores e contêineres.", True, "Há planos de proteção para essas cargas de trabalho.")]),
        13: arrastar(SEG, "Ligue cada necessidade ao produto Microsoft Defender.", [
            ("Proteger e-mails contra links e anexos maliciosos", "Defender para Office 365", "ele protege o e-mail e a colaboração."),
            ("Proteger computadores e celulares", "Defender para Ponto de Extremidade", "o foco dele são os aparelhos."),
            ("Descobrir aplicativos de nuvem usados sem aprovação", "Defender para Aplicativos de Nuvem", "ele mostra o uso não aprovado (Shadow IT).")],
            ["Defender para Ponto de Extremidade", "Defender para Identidade", "Defender para Office 365", "Defender para Aplicativos de Nuvem"]),
        14: multipla(SEG, "Quais duas informações um grupo de segurança de rede (NSG) usa para permitir ou negar tráfego?", [
            ("O endereço IP de origem", True, "As regras podem usar origem e destino."),
            ("O texto escrito dentro do pedido web", False, "Quem analisa isso é o Firewall de Aplicativo Web (WAF)."),
            ("O número da porta", True, "As regras podem usar portas e protocolo."),
            ("O rótulo de confidencialidade do arquivo", False, "Rótulos são do Microsoft Purview.")],
            "O NSG filtra por origem, destino, porta e protocolo."),
        16: lista(CONF, "A empresa quer acompanhar, com uma pontuação, o avanço nas ações de conformidade. Complete a frase.",
            "A ferramenta indicada é o ___.",
            ["Gerenciador de Conformidade do Microsoft Purview", "Microsoft Sentinel", "Azure Advisor", "Microsoft Intune"], 0,
            "O Gerenciador de Conformidade calcula uma pontuação e sugere ações de melhoria.",
            ["Certa: acompanha as ações e a pontuação.", "O Sentinel investiga ameaças.", "O Advisor recomenda melhorias no Azure.", "O Intune gerencia dispositivos e aplicativos."]),
        17: listas(CONF, "Escolha o recurso do Microsoft Purview certo para cada pedido.", [
            ("Marcar um arquivo como Confidencial e criptografá-lo", ["Rótulo de confidencialidade", "Rótulo de retenção", "Registro de auditoria"], 0, "Esse rótulo classifica o arquivo e pode protegê-lo."),
            ("Guardar um documento por sete anos", ["Rótulo de confidencialidade", "Rótulo de retenção", "Registro de auditoria"], 1, "Esse rótulo define por quanto tempo guardar."),
            ("Ver quem abriu um arquivo na semana passada", ["Rótulo de confidencialidade", "Rótulo de retenção", "Registro de auditoria"], 2, "A auditoria registra as ações das pessoas.")]),
        19: arrastar(CONF, "Ligue cada situação à solução do Microsoft Purview.", [
            ("Localizar e exportar e-mails para um processo judicial", "Descoberta eletrônica (eDiscovery)", "ela reúne o conteúdo para o caso."),
            ("Impedir que dois departamentos conversem entre si", "Barreiras de informação", "elas limitam a comunicação entre grupos."),
            ("Detectar um funcionário copiando muitos arquivos antes de sair", "Gerenciamento de risco interno", "ele aponta ações de risco feitas por pessoas da empresa.")],
            ["Gerenciamento de risco interno", "Descoberta eletrônica (eDiscovery)", "Conformidade de comunicações", "Barreiras de informação"]),
    },
    "AI-901": {
        1: arrastar(IA, "Ligue cada atitude ao princípio de IA responsável.", [
            ("Avisar que a conversa é com uma IA e explicar seus limites", "Transparência", "a pessoa sabe com o que está lidando."),
            ("Definir quem responde pelas decisões do sistema", "Responsabilização", "há pessoas que respondem pelo sistema."),
            ("Fazer um aplicativo que também atenda pessoas cegas", "Inclusão", "a solução atende pessoas com necessidades diferentes.")],
            ["Inclusão", "Privacidade e segurança", "Transparência", "Responsabilização"]),
        2: simnao(IA, "Avalie as frases sobre modelos generativos.", [
            ("O modelo pode escrever algo errado com tom de certeza.", True, "Por isso, as respostas importantes precisam ser conferidas."),
            ("O modelo é treinado de novo a cada pergunta.", False, "Ele usa o que já aprendeu para gerar a resposta."),
            ("O mesmo pedido pode gerar respostas diferentes.", True, "A geração pode variar, conforme ajustes como a temperatura.")]),
        4: lista(IA, "Você quer respostas mais previsíveis, com menos variação. Complete a frase.",
            "No modelo, você deve ___.",
            ["aumentar a temperatura", "aumentar o limite de tokens de saída", "diminuir a temperatura", "trocar o nome da implantação"], 2,
            "A temperatura controla a variação. Quanto mais baixa, mais previsível.",
            ["Isso deixa a resposta mais variada.", "Isso muda o tamanho máximo da resposta.", "Certa: reduz a variação.", "O nome só identifica a implantação."]),
        5: arrastar(IA, "Ligue cada necessidade à técnica de análise de texto.", [
            ("Saber se um comentário é positivo ou negativo", "Análise de sentimento", "ela identifica a opinião."),
            ("Achar nomes de pessoas, lugares e datas", "Detecção de entidades", "ela encontra itens com significado definido."),
            ("Encurtar um relatório longo", "Resumo de texto", "ele mantém só os pontos principais.")],
            ["Detecção de entidades", "Resumo de texto", "Síntese de fala", "Análise de sentimento"]),
        6: listas(IA, "Escolha a capacidade de IA certa para cada aplicativo.", [
            ("Ler em voz alta uma mensagem escrita", ["Reconhecimento de fala", "Síntese de fala", "Detecção de objetos"], 1, "A síntese transforma texto em voz."),
            ("Escrever o que a pessoa falou", ["Reconhecimento de fala", "Síntese de fala", "Detecção de objetos"], 0, "O reconhecimento transforma voz em texto."),
            ("Localizar carros em uma foto", ["Reconhecimento de fala", "Síntese de fala", "Detecção de objetos"], 2, "A detecção mostra o que há na imagem e onde está.")]),
        9: lista(APPS, "No portal do Microsoft Foundry, você escolheu um modelo do catálogo que ainda não está em uso. Complete a frase.",
            "Antes de conversar com ele no playground, você precisa ___.",
            ["implantar o modelo", "treinar o modelo do zero", "publicar um site", "criar um banco de dados SQL"], 0,
            "A implantação deixa o modelo pronto para receber pedidos.",
            ["Certa: depois disso, você pode testá-lo.", "O modelo do catálogo já vem treinado.", "O playground funciona dentro do portal.", "O banco não é necessário para esse teste."]),
        11: simnao(APPS, "Avalie as frases sobre agentes criados no Microsoft Foundry.", [
            ("Um agente pode usar ferramentas para cumprir uma tarefa.", True, "Ferramentas permitem buscar dados e executar ações."),
            ("Uma fonte de conhecimento com os manuais ajuda o agente a responder sobre a empresa.", True, "As respostas passam a se apoiar nesses documentos."),
            ("As instruções do agente não mudam o jeito como ele responde.", False, "Elas definem o papel, o tom e os limites do agente.")]),
        12: multipla(APPS, "Você quer melhorar o pedido \"Fale sobre férias\". Quais duas mudanças ajudam a ter uma resposta mais precisa?", [
            ("Pedir 5 tópicos curtos", True, "Define o formato da resposta."),
            ("Tirar todo o contexto", False, "Sem contexto, o modelo precisa adivinhar."),
            ("Incluir o texto com as regras de férias", True, "Dá ao modelo a fonte da resposta."),
            ("Trocar o nome da implantação", False, "O nome não muda a resposta.")],
            "Um bom pedido diz a tarefa, o formato e o contexto."),
        15: multipla(VISAO, "Um modelo multimodal aceita texto e imagem e responde em texto. Quais duas tarefas ele pode fazer?", [
            ("Descrever o que aparece em uma foto", True, "Ele recebe a foto e escreve a descrição."),
            ("Responder a uma pergunta sobre um gráfico", True, "Ele recebe a imagem junto com a pergunta."),
            ("Responder com um arquivo de voz", False, "Esse modelo só responde em texto."),
            ("Criar uma ilustração nova como resposta", False, "Para isso, é preciso um modelo que gere imagens.")],
            "Esse modelo entende imagens, mas a resposta dele é um texto."),
        16: listas(VISAO, "Escolha o que usar em cada pedido sobre imagens.", [
            ("Criar uma ilustração a partir de uma descrição", ["Modelo de geração de imagens", "Leitura de texto em imagens (OCR)", "Reconhecimento de fala"], 0, "Esse modelo cria a figura a partir do texto."),
            ("Copiar o texto escrito em uma placa fotografada", ["Modelo de geração de imagens", "Leitura de texto em imagens (OCR)", "Reconhecimento de fala"], 1, "O OCR lê o texto que já existe na imagem.")]),
        18: multipla(EXTRACAO, "Além de documentos e imagens, de quais outros dois tipos de conteúdo o Azure Content Understanding extrai informações?", [
            ("Áudio", True, "Ele pode, por exemplo, extrair dados de uma ligação gravada."),
            ("Tráfego de rede", False, "Isso não é um conteúdo analisado por ele."),
            ("Vídeo", True, "Ele pode, por exemplo, descrever trechos de um vídeo."),
            ("Regras do Azure Policy", False, "O Policy aplica regras aos recursos do Azure.")],
            "O Content Understanding trabalha com documentos, imagens, áudio e vídeo."),
        19: simnao(EXTRACAO, "Avalie as frases sobre o Azure Content Understanding.", [
            ("Você pode definir os campos a extrair, como Nome, CPF e Data.", True, "Esse conjunto de campos se chama esquema."),
            ("Ele só funciona com formulários preenchidos à mão.", False, "Ele aceita vários tipos de documento e também outros conteúdos."),
            ("O resultado pode ser usado por outro programa.", True, "Ele devolve dados organizados, em formato próprio para programas.")]),
    },
}
