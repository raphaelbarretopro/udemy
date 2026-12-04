# Simulado grátis da DP-900. Questões inéditas, escritas a partir do guia oficial e da documentação da Microsoft.
from simulados_formatos import multipla, simnao, lista, listas, arrastar
BASE = "Descrever conceitos fundamentais de dados"
REL = "Identificar considerações sobre dados relacionais no Azure"
NREL = "Descrever dados não relacionais no Azure"
ANA = "Descrever uma carga de trabalho de analytics"
L = "https://learn.microsoft.com/pt-br/"

def unica(assunto, pergunta, ops, certa, expl, porques):
    return dict(tipo="unica", assunto=assunto, pergunta=pergunta, ops=[(o, i == certa, m) for i, (o, m) in enumerate(zip(ops, porques))], expl=expl)
def f(q, url):
    q["fonte"] = [L + url]
    return q

DESTINOS = ["Banco de Dados SQL do Azure", "SQL Server em uma máquina virtual do Azure", "Banco de Dados do Azure para PostgreSQL"]
VISUAIS = ["Gráfico de linhas", "Mapa", "Cartão"]

DP900 = [
    f(arrastar(BASE, "Uma clínica guarda três tipos de dados. Ligue cada exemplo ao tipo.", [
        ("Tabela de pacientes com colunas fixas", "Estruturado", "todas as linhas seguem as mesmas colunas."),
        ("Arquivos JSON em que alguns registros têm campos a mais", "Semiestruturado", "há uma organização, mas os campos podem variar."),
        ("Imagens de raio X", "Não estruturado", "uma imagem não segue linhas, colunas ou campos.")],
        ["Não estruturado", "Estruturado", "Transacional", "Semiestruturado"]), "training/modules/explore-core-data-concepts/"),
    f(unica(BASE, "Em uma rede de farmácias, quem costuma criar os processos que trazem, limpam e transformam os dados para outras pessoas usarem?",
        ["Analista de dados", "Engenheiro de dados", "Administrador de banco de dados", "Vendedor da loja"], 1,
        "O engenheiro de dados cria e mantém o caminho dos dados, da origem até o uso.",
        ["O analista explora os dados e cria visuais e relatórios.", "Certa: ele cria os processos de integração e limpeza.", "O administrador cuida de acesso, backup e funcionamento do banco.", "Vendas usam os dados, mas não constroem esses processos."]), "training/modules/explore-roles-responsibilities-world-of-data/"),
    f(simnao(BASE, "Avalie as frases sobre cargas transacionais (OLTP) e analíticas (OLAP).", [
        ("Registrar cada venda no caixa é um exemplo de OLTP.", True, "São muitas operações pequenas do dia a dia."),
        ("Uma carga OLAP costuma ter muito mais gravações do que leituras.", False, "A OLAP é feita para muita leitura e pouca gravação."),
        ("Se uma parte de uma transação atômica falha, a transação inteira é desfeita.", True, "Atomicidade quer dizer tudo ou nada.")]), "azure/architecture/data-guide/relational-data/online-transaction-processing"),
    f(lista(BASE, "Um arquivo grande será usado em análises que leem só algumas colunas. Complete a frase.",
        "O formato que organiza os dados por coluna é o ___.",
        ["CSV", "JSON", "Parquet", "XML"], 2,
        "O Parquet guarda os dados por coluna. Assim, a análise lê só as colunas de que precisa.",
        ["O CSV guarda uma linha por registro.", "O JSON guarda objetos com campos e valores.", "Certa: ele é um formato em colunas.", "O XML organiza os dados com marcações."]), "training/modules/explore-core-data-concepts/"),
    f(multipla(BASE, "Quais duas tarefas são típicas de um administrador de banco de dados?", [
        ("Fazer backup e restaurar o banco", True, "Isso protege os dados contra perda."),
        ("Desenhar a logomarca do relatório", False, "Aparência de marca não é tarefa do banco."),
        ("Gerenciar as permissões de acesso ao banco", True, "Ele decide, conforme as regras, quem acessa o quê."),
        ("Escolher o melhor visual para mostrar as vendas", False, "Essa é uma tarefa do analista de dados.")],
        "O administrador cuida da disponibilidade, da segurança e do backup do banco."), "training/modules/explore-roles-responsibilities-world-of-data/"),
    f(unica(BASE, "Uma loja quer guardar o carrinho de cada cliente e buscá-lo rapidamente só pelo código do cliente. Que tipo de banco combina melhor?",
        ["Banco em grafo", "Data warehouse", "Banco de séries temporais", "Banco de chave-valor"], 3,
        "No banco de chave-valor, uma chave única leva direto ao valor guardado.",
        ["O grafo é feito para percorrer relações entre itens.", "O data warehouse é feito para análise de grandes volumes.", "Ele é feito para valores medidos ao longo do tempo.", "Certa: o código é a chave, e o carrinho é o valor."]), "azure/architecture/guide/technology-choices/data-store-overview"),
    f(unica(REL, "Uma empresa quer levar um SQL Server para um serviço gerenciado, mudando o mínimo. O sistema usa recursos da instância, como o SQL Server Agent. Qual serviço escolher?",
        ["Instância Gerenciada de SQL do Azure", "Armazenamento de Tabelas do Azure", "Azure Cosmos DB para NoSQL", "Banco de Dados do Azure para MySQL"], 0,
        "A Instância Gerenciada tem quase 100% de compatibilidade com o mecanismo do SQL Server.",
        ["Certa: é gerenciada e muito compatível.", "Guarda dados não relacionais por chave.", "É um banco não relacional.", "O MySQL é outro mecanismo de banco."]), "azure/azure-sql/managed-instance/sql-managed-instance-paas-overview"),
    f(listas(REL, "Escolha a opção que melhor atende a cada necessidade.", [
        ("Um banco SQL para um aplicativo novo, sem cuidar do sistema operacional", DESTINOS, 0, "É um banco gerenciado, oferecido como plataforma (PaaS)."),
        ("Controle total do sistema operacional e do SQL Server", DESTINOS, 1, "A máquina virtual dá controle do sistema, como infraestrutura (IaaS)."),
        ("Um serviço gerenciado para um sistema que já usa PostgreSQL", DESTINOS, 2, "O serviço gerenciado mantém o mecanismo PostgreSQL.")]), "azure/azure-sql/azure-sql-iaas-vs-paas-what-is-overview"),
    f(unica(REL, "O endereço de cada cliente aparece repetido em milhares de pedidos. A equipe cria uma tabela só de clientes e liga os pedidos a ela. O que ela fez?",
        ["Um backup", "Uma criptografia", "Uma normalização", "Uma réplica geográfica"], 2,
        "A normalização separa os dados em tabelas para reduzir repetições e erros.",
        ["O backup é uma cópia para recuperar dados.", "A criptografia protege os dados contra leitura.", "Certa: o endereço passa a ficar em um só lugar.", "A réplica geográfica copia o banco para outra região."]), "training/modules/explore-relational-data-offerings/"),
    f(simnao(REL, "Avalie as frases sobre tabelas e objetos do banco.", [
        ("A chave primária identifica cada linha da tabela.", True, "O valor dela não se repete."),
        ("Uma exibição (view) comum guarda outra cópia de todos os dados da tabela.", False, "Ela é uma consulta salva, que mostra os dados das tabelas."),
        ("Uma chave estrangeira pode ligar uma tabela à chave primária de outra.", True, "Ela cria a relação entre as tabelas.")]), "sql/relational-databases/tables/primary-and-foreign-key-constraints"),
    f(multipla(REL, "Quais dois comandos SQL mudam os dados guardados nas linhas de uma tabela?", [
        ("SELECT", False, "Ele lê os dados."),
        ("UPDATE", True, "Ele altera linhas que já existem."),
        ("INSERT", True, "Ele coloca linhas novas."),
        ("GRANT", False, "Ele dá permissões.")],
        "INSERT, UPDATE e DELETE são comandos que mudam as linhas."), "training/modules/explore-relational-data-offerings/"),
    f(arrastar(NREL, "Uma empresa vai usar o Azure Cosmos DB. Ligue cada necessidade à API.", [
        ("Guardar documentos JSON e consultá-los com uma linguagem parecida com SQL", "API para NoSQL", "ela é a API nativa para documentos."),
        ("Percorrer quem conhece quem em uma rede social", "API para Gremlin", "ela trabalha com grafos e relações."),
        ("Usar um aplicativo feito para o Apache Cassandra", "API para Cassandra", "ela entende a linguagem e as ferramentas do Cassandra.")],
        ["API para Cassandra", "API para Tabela", "API para NoSQL", "API para Gremlin"]), "azure/cosmos-db/"),
    f(unica(NREL, "Vários servidores precisam abrir a mesma pasta de arquivos pela rede, usando o protocolo SMB. Que serviço usar?",
        ["Armazenamento de Tabelas do Azure", "Arquivos do Azure", "Azure Cosmos DB", "Banco de Dados SQL do Azure"], 1,
        "Arquivos do Azure oferece pastas compartilhadas por SMB e NFS.",
        ["Guarda entidades com propriedades, e não pastas de rede.", "Certa: cria compartilhamentos de arquivos na nuvem.", "É um banco de dados não relacional.", "É um banco de dados relacional."]), "azure/storage/files/storage-files-introduction"),
    f(unica(NREL, "No Armazenamento de Tabelas do Azure, que par de propriedades identifica uma entidade dentro da tabela?",
        ["Nome do servidor e senha", "Chave estrangeira e exibição", "Linha e página", "PartitionKey e RowKey"], 3,
        "A chave de partição (PartitionKey) e a chave de linha (RowKey), juntas, identificam a entidade.",
        ["Esses dados não identificam uma entidade.", "Esses são conceitos de bancos relacionais.", "Esse par não é usado como chave.", "Certa: as duas juntas formam a chave única."]), "azure/storage/tables/table-storage-overview"),
    f(unica(NREL, "Um aplicativo grava registros de atividade e só acrescenta linhas no fim do arquivo. Que tipo de blob foi feito para isso?",
        ["Blob de acréscimo (append)", "Blob de página (page)", "Arquivo compartilhado", "Tabela relacional"], 0,
        "O blob de acréscimo é otimizado para adicionar dados no fim, como em registros de log.",
        ["Certa: foi feito para acrescentar dados.", "Foi feito para leitura e gravação em pontos variados, como discos virtuais.", "É de outro serviço, o Arquivos do Azure.", "Tabela relacional não é um tipo de blob."]), "azure/storage/blobs/storage-blobs-introduction"),
    f(simnao(ANA, "Avalie as frases sobre processamento em lote e em fluxo.", [
        ("Somar as vendas uma vez por dia, durante a madrugada, é processamento em lote.", True, "Os dados são juntados e processados depois."),
        ("No processamento em fluxo, os dados são tratados à medida que chegam.", True, "É útil quando a resposta precisa ser rápida."),
        ("Um alerta que precisa sair em segundos pede um processamento em lote mensal.", False, "Para isso, o processamento em fluxo é o indicado.")]), "azure/architecture/data-guide/big-data/real-time-processing"),
    f(lista(ANA, "Sensores de uma fábrica enviam dados sem parar. A equipe usa o Microsoft Fabric. Complete a frase.",
        "Para capturar, transformar e encaminhar esses eventos em tempo real, a equipe pode usar ___.",
        ["um relatório paginado", "um eventstream", "um rótulo de confidencialidade", "uma planilha impressa"], 1,
        "O eventstream recebe eventos em tempo real, transforma os dados e os envia ao destino.",
        ["Ele mostra dados prontos para imprimir ou exportar.", "Certa: faz parte da Inteligência em Tempo Real do Fabric.", "Ele classifica e protege conteúdo.", "Ela não recebe eventos em tempo real."]), "fabric/real-time-intelligence/overview"),
    f(unica(ANA, "Em um modelo estrela, a tabela Vendas guarda quantidade, valor e as chaves de produto e de data. Que tipo de tabela é ela?",
        ["Tabela de dimensão", "Tabela temporária", "Tabela de fatos", "Tabela de permissões"], 2,
        "A tabela de fatos guarda os acontecimentos, com números e chaves para as dimensões.",
        ["A dimensão descreve itens, como produto, cliente e data.", "Ela guarda dados por pouco tempo.", "Certa: cada venda é um fato.", "Esse não é um tipo de tabela do modelo estrela."]), "power-bi/guidance/star-schema"),
    f(multipla(ANA, "Quais duas frases sobre relatórios e painéis (dashboards) do Power BI estão certas?", [
        ("Um painel tem uma única página", True, "A página do painel também é chamada de tela."),
        ("Um relatório só pode ter um visual", False, "Um relatório pode ter vários visuais."),
        ("Um relatório pode ter várias páginas", True, "O relatório tem uma ou mais páginas."),
        ("Um painel precisa ter pelo menos duas páginas", False, "O painel tem só uma página.")],
        "O painel tem uma página só. O relatório tem uma ou mais páginas."), "power-bi/consumer/end-user-dashboards"),
    f(listas(ANA, "Escolha o visual do Power BI para cada pedido.", [
        ("Ver como as vendas mudaram mês a mês", VISUAIS, 0, "A linha mostra bem a mudança ao longo do tempo."),
        ("Comparar as vendas pela localização das cidades", VISUAIS, 1, "O mapa mostra os valores em cada lugar."),
        ("Destacar um único número: o total do ano", VISUAIS, 2, "O cartão mostra um valor em destaque.")]), "power-bi/visuals/power-bi-visualization-types-for-reports-and-q-and-a"),
]
