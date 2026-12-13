# Questões de múltipla escolha — Classificação dos SGBD
<!-- cobertura
Quanto ao modelo de dados = 1a6f084466
Quanto à arquitetura (armazenamento) = bce3bdf339
Quanto ao propósito de uso = 733a84c65d
Outras classificações = 6c21bca563
Pegadinhas = 9117b6ebac
Referência = ba563d42e4
-->

## M001 · fácil · CEBRASPE · Quanto ao modelo de dados
O SGBD que organiza os dados em estrutura de árvore, na qual cada registro filho tem um único pai e cada pai pode ter mais de um filho, adota o modelo

- A) em rede.
- B) hierárquico.
- C) relacional.
- D) orientado a objetos.
- E) de grafos.
- Gabarito: B
- Comentário: No modelo hierárquico, a estrutura é de árvore: um filho só tem um pai, e um pai pode ter mais de um filho. No modelo em rede, o filho pode ter mais de um pai (A); o relacional usa tabelas (C); o orientado a objetos trata os dados como objetos (D); e o NoSQL de grafos foca nas relações entre os dados (E).

## M002 · médio · FGV · Quanto ao modelo de dados
A Secretaria de Fazenda do Estado Épsilon pretende manter seus dados em tabelas e relações, consultadas por SQL, mas precisa também criar tipos de dados personalizados, usar herança e métodos e armazenar documentos JSON e XML e dados espaciais dos imóveis rurais.

Assinale a opção que indica o modelo de SGBD que atende a esses requisitos.

- A) Hierárquico, por organizar os dados em árvores voltadas à velocidade de acesso.
- B) Em rede, por permitir que cada registro filho tenha mais de um registro pai.
- C) NoSQL de chave-valor, por abrir mão das tabelas em favor de buscas rápidas.
- D) Objeto-relacional, por unir as tabelas relacionais a recursos de orientação a objetos.
- E) Relacional puro, por vedar tipos personalizados e estruturas complexas nas tabelas.
- Gabarito: D
- Comentário: O modelo objeto-relacional une a solidez dos bancos relacionais (tabelas e relações) à flexibilidade da orientação a objetos: tipos personalizados, coleções, herança, métodos e estruturas como JSON, XML e objetos espaciais (ex.: PostgreSQL e Oracle). Hierárquico e em rede (A e B) não mantêm tabelas e relações; o chave-valor abandona as tabelas, que o órgão quer manter (C); e um modelo que vedasse tipos personalizados não atenderia ao caso (E).

## M003 · médio · CEBRASPE · Quanto ao modelo de dados
Acerca dos SGBDs orientados a objetos, assinale a opção correta.

- A) Os objetos são guardados por completo, sem limitações tabulares, preservando seus métodos e comportamentos.
- B) Os objetos são decompostos em linhas e colunas, e seus métodos são descartados no armazenamento.
- C) São mais simples que os relacionais, razão pela qual os substituíram nas aplicações tabulares.
- D) Dispensam classes e herança, tratando os dados como simples pares de chave e valor.
- E) Organizam os registros em árvore, em que cada registro filho se vincula a um único pai.
- Gabarito: A
- Comentário: No modelo orientado a objetos, os dados são objetos, com classes, herança e encapsulamento, guardados por completo, sem limitações tabulares, mantendo seus métodos e comportamentos. B nega essa característica; o modelo é mais complexo e usado onde dados tabulares não são apropriados (C); pares de chave e valor são do NoSQL chave-valor (D); e a árvore é do modelo hierárquico (E).

## M004 · difícil · FGV · Quanto ao modelo de dados
Analise as afirmativas a seguir sobre os modelos de dados adotados pelos SGBDs.

I. O modelo em rede, evolução do hierárquico, admite que um registro filho tenha mais de um pai, o que torna a manutenção e a navegação mais complexas.

II. O modelo hierárquico é voltado à velocidade, mas tem manutenção mais difícil quando os dados não se encaixam bem em suas regras.

III. O modelo objeto-relacional abandona as tabelas e as relações e passa a armazenar apenas objetos.

Está correto o que se afirma em

- A) I, apenas.
- B) II, apenas.
- C) III, apenas.
- D) I e II, apenas.
- E) I, II e III.
- Gabarito: D
- Comentário: I está correta: o modelo em rede (ex.: padrão CODASYL) é evolução do hierárquico, com mais liberdade, e tem manutenção e navegação mais complexas. II está correta: o hierárquico (ex.: IMS) é voltado à velocidade, com manutenção mais difícil quando os dados não se encaixam nas regras. III está errada: o objeto-relacional mantém tabelas e relações e acrescenta recursos de orientação a objetos.

## M005 · fácil · FGV · Submodelos NoSQL
Relacione cada submodelo NoSQL à finalidade para a qual é mais indicado.

1. Chave-valor

2. Documentos

3. Grafos

4. Colunas largas

( ) Análises massivas e grande volume de escrita.

( ) Dados sem estrutura fixa, como os registrados em JSON.

( ) Buscas rápidas.

( ) Situações em que o foco está nas relações entre os dados.

Assinale a opção que apresenta a sequência correta, de cima para baixo.

- A) 4 – 1 – 2 – 3.
- B) 3 – 2 – 1 – 4.
- C) 2 – 4 – 1 – 3.
- D) 4 – 2 – 3 – 1.
- E) 4 – 2 – 1 – 3.
- Gabarito: E
- Comentário: Colunas largas servem a análises massivas e grande volume de escrita (4); documentos, a dados sem estrutura fixa, como JSON (2); chave-valor, a buscas rápidas (1); e grafos, aos casos com foco nas relações (3). A sequência é 4 – 2 – 1 – 3.

## M006 · médio · CEBRASPE · Submodelos NoSQL
Assinale a opção que associa corretamente o produto ao submodelo NoSQL a que pertence.

- A) MongoDB – chave-valor
- B) Cassandra – grafos
- C) Neo4j – grafos
- D) Redis – documentos
- E) HBase – documentos
- Gabarito: C
- Comentário: Neo4j é exemplo de banco de grafos. MongoDB é banco de documentos (A); Cassandra e HBase são de colunas largas (B e E); e Redis é de chave-valor (D).

## M007 · difícil · CEBRASPE · Submodelos NoSQL
Acerca dos bancos de dados NoSQL, assinale a opção correta.

- A) Mantêm as regras rígidas do modelo relacional e privilegiam a escalabilidade vertical.
- B) Muitos flexibilizam as garantias ACID em favor da disponibilidade, adotando consistência eventual.
- C) Adotam o modelo BASE, que assegura consistência imediata após cada operação de escrita.
- D) Constituem submodelo do modelo relacional, com o qual compartilham a organização em tabelas.
- E) Adotam o modelo BASE, que reforça as garantias ACID e torna a consistência mais rígida.
- Gabarito: B
- Comentário: Muitos bancos NoSQL flexibilizam as garantias ACID em favor da disponibilidade e adotam o modelo BASE (basically available, soft state, eventual consistency), de consistência eventual. O NoSQL abre mão de regras rígidas do relacional e ganha em escalabilidade horizontal (A e D); e a consistência do BASE é eventual, e não imediata nem mais rígida (C e E).

## M008 · difícil · FGV · Quanto à arquitetura (armazenamento)
O Estado Zeta reorganizou seu banco de dados de arrecadação. As linhas da tabela de contribuintes passaram a ficar em dois servidores, conforme a região do domicílio fiscal (norte em um, sul em outro), e uma cópia completa da tabela de municípios foi mantida em todos os nós. Todos os servidores executam o mesmo SGBD.

Assinale a opção que descreve corretamente essa arquitetura.

- A) SGBD distribuído homogêneo, com fragmentação dos contribuintes e replicação dos municípios.
- B) SGBD distribuído homogêneo, com replicação dos contribuintes e fragmentação dos municípios.
- C) SGBD centralizado, pois contribuintes e municípios continuam integrando um mesmo banco.
- D) SGBD distribuído heterogêneo, com fragmentação dos contribuintes e replicação dos municípios.
- E) SGBD em memória, pois a divisão entre servidores visa manter todos os dados na RAM.
- Gabarito: A
- Comentário: O banco distribuído armazena os dados em servidores distintos, fragmentados ou replicados: os contribuintes foram divididos entre os nós (fragmentação), e os municípios, copiados por completo em todos eles (replicação). Como todos os nós usam o mesmo SGBD, o distribuído é homogêneo (e não heterogêneo, como em D). B inverte fragmentação e replicação; o centralizado manteria tudo em um só local (C); e o banco em memória se define por manter os dados na RAM, e não pela divisão entre servidores (E).

## M009 · fácil · CEBRASPE · Quanto à arquitetura (armazenamento)
A respeito dos SGBDs em memória, assinale a opção correta.

- A) Dispensam, por definição, qualquer cópia dos dados em disco, inclusive para backup.
- B) Fragmentam os dados entre servidores distintos para obter tolerância a falhas.
- C) Mantêm os dados na RAM, em geral com cópia em disco para backup, e ganham velocidade.
- D) Mantêm os dados apenas em disco e usam a memória RAM somente para backup.
- E) Caracterizam-se por executar SGBDs diferentes em cada nó da rede.
- Gabarito: C
- Comentário: O banco em memória mantém tudo na RAM, em geral com cópia em disco para backup, e tem como ganho a velocidade. Não dispensa por definição a cópia em disco (A) e não inverte os papéis da RAM e do disco (D); a fragmentação entre servidores é do banco distribuído (B); e SGBDs diferentes nos nós caracterizam o distribuído heterogêneo (E).

## M010 · médio · CEBRASPE · Quanto ao propósito de uso
Com relação aos sistemas OLTP e OLAP, assinale a opção correta.

- A) Os sistemas OLTP são otimizados para consultas complexas sobre grandes volumes de dados históricos.
- B) Os sistemas OLAP concentram-se nas operações CRUD das transações do dia a dia.
- C) Os sistemas OLTP trabalham com dados históricos e consolidados, voltados ao apoio à decisão.
- D) Os sistemas OLAP trabalham com dados atuais e normalizados, em consultas simples e frequentes.
- E) Os sistemas OLAP são muito usados em BI, com consultas complexas sobre dados históricos.
- Gabarito: E
- Comentário: Os sistemas OLAP (analíticos) são otimizados para consultas complexas, análises históricas e cálculos pesados e são muito usados em BI. Os OLTP focam no CRUD das transações do dia a dia, com dados atuais e normalizados e consultas simples e frequentes; por isso A, B, C e D trocam as características dos dois tipos.

## M011 · médio · FGV · Quanto ao propósito de uso
O órgão de fiscalização Theta mantém dois repositórios de larga escala. No primeiro, os dados de notas fiscais, declarações e pagamentos são tratados, estruturados e integrados antes da carga, o que garante consistência aos relatórios gerenciais. No segundo, imagens, planilhas, arquivos de texto e registros de sistemas são armazenados em estado bruto, com maior flexibilidade.

Os repositórios descritos correspondem, respectivamente, a

- A) data lake e data warehouse.
- B) data warehouse e data lake.
- C) banco temporal e banco espacial.
- D) sistema OLTP e data warehouse.
- E) data lake e banco em memória.
- Gabarito: B
- Comentário: O data warehouse é a versão organizada, tratada, estruturada e integrada dos dados, que garante consistência; o data lake é mais flexível e armazena vários tipos de dados em estado bruto. A inverte os conceitos; bancos temporais e espaciais (C) tratam de versões ao longo do tempo e de dados geográficos; o OLTP foca no CRUD do dia a dia (D); e o banco em memória se define por manter os dados na RAM (E).

## M012 · médio · FGV · Quanto ao propósito de uso
Relacione cada tipo de SGBD, classificado quanto ao propósito de uso, à respectiva característica.

1. Temporal

2. Espacial

3. De tempo real

( ) Responde às transações em curto espaço de tempo, mantendo a consistência.

( ) Guarda os dados atuais e as versões anteriores, com foco em rastreabilidade.

( ) Lida com dados geográficos, com funções de cálculo de distância, interseções e medições.

Assinale a opção que apresenta a sequência correta, de cima para baixo.

- A) 1 – 3 – 2.
- B) 2 – 1 – 3.
- C) 3 – 2 – 1.
- D) 3 – 1 – 2.
- E) 1 – 2 – 3.
- Gabarito: D
- Comentário: A resposta às transações em curto espaço de tempo, com consistência, caracteriza o banco de tempo real (3); a guarda de dados atuais e versões anteriores, com foco em rastreabilidade, o banco temporal (1); e o tratamento de dados geográficos, o banco espacial (2). A sequência é 3 – 1 – 2.

## M013 · difícil · CEBRASPE · Outras classificações
Assinale a opção que associa corretamente um critério de classificação dos SGBDs às respectivas categorias.

- A) finalidade: código aberto ou licença paga
- B) custo e licença: propósito geral ou propósito específico
- C) número de usuários: monousuário ou multiusuário
- D) modelo de dados: centralizado ou distribuído
- E) arquitetura: relacional ou hierárquico
- Gabarito: C
- Comentário: Quanto ao número de usuários, o SGBD é monousuário ou multiusuário. A e B trocam os critérios: a finalidade separa os de propósito geral e os de propósito específico, e o custo e a licença separam os de código aberto e os de licença paga; centralizado e distribuído dizem respeito à arquitetura (D); e relacional e hierárquico, ao modelo de dados (E).

## M014 · fácil · FGV · Quanto ao modelo de dados
Assinale a afirmativa **incorreta** acerca dos SGBDs relacionais.

- A) Os dados são organizados em tabelas, com linhas e colunas, segundo conceitos da álgebra relacional.
- B) Cada tabela costuma representar uma entidade específica do domínio tratado pelo sistema.
- C) As tabelas conectam-se umas às outras por meio de chaves primárias e estrangeiras.
- D) A linguagem SQL é, por padrão, a utilizada para definir, consultar e manipular os dados.
- E) Por priorizarem a escalabilidade horizontal, abrem mão da integridade e da consistência dos dados.
- Gabarito: E
- Comentário: O modelo relacional é voltado para a manutenção da integridade e da consistência; quem abre mão de regras rígidas em troca de escalabilidade horizontal é o NoSQL. As demais afirmativas descrevem corretamente o relacional: tabelas com linhas e colunas e álgebra relacional (A), tabela por entidade (B), chaves primárias e estrangeiras (C) e SQL como linguagem padrão (D).
