# Questões turbo — Classificação dos SGBD
<!-- cobertura
Quanto ao modelo de dados = 1a6f084466
Quanto à arquitetura (armazenamento) = bce3bdf339
Quanto ao propósito de uso = 733a84c65d
Outras classificações = 6c21bca563
Pegadinhas = 9117b6ebac
Referência = ba563d42e4
-->

## Q001 · fácil · Quanto ao modelo de dados
No modelo relacional, os dados organizam-se em tabelas compostas de linhas e colunas, que se conectam por meio de chaves primárias e estrangeiras, sendo a SQL a linguagem adotada por padrão.
- Gabarito: CERTO
- Comentário: O modelo relacional usa tabelas (linhas e colunas), apoia-se na álgebra relacional, conecta as tabelas por chaves primárias e estrangeiras e usa por padrão a SQL. É voltado para a manutenção da integridade e da consistência.

## Q002 · médio · Quanto ao modelo de dados
No modelo hierárquico, cada registro filho subordina-se a um único pai, embora um pai possa ter vários filhos; esse modelo privilegia a velocidade, mas sua manutenção se torna difícil quando os dados não se ajustam bem a essas regras.
- Gabarito: CERTO
- Comentário: O hierárquico tem estrutura de árvore, com um único caminho para cada registro: um filho só tem um pai, e um pai pode ter mais de um filho. É voltado para velocidade, com manutenção mais difícil.

## Q003 · médio · Quanto ao modelo de dados
O modelo em rede, evolução do hierárquico, restringe ainda mais a estrutura dos dados, pois impede que um registro filho se vincule a mais de um pai.
- Gabarito: ERRADO
- Comentário: O modelo em rede dá mais liberdade que o hierárquico: o filho pode ter mais de um pai, formando um grafo. A restrição de um único pai é do modelo hierárquico.

## Q004 · difícil · Quanto ao modelo de dados
O IMS, da IBM, é exemplo clássico de SGBD em rede, e o padrão CODASYL está associado ao modelo hierárquico.
- Gabarito: ERRADO
- Comentário: Os exemplos estão trocados: o IMS, da IBM, é exemplo de SGBD hierárquico; o padrão CODASYL é exemplo do modelo em rede.

## Q005 · médio · Quanto ao modelo de dados
Nos bancos de dados orientados a objetos, os objetos são armazenados por completo, com seus métodos e comportamentos, sem as limitações da estrutura tabular, o que os torna indicados para contextos em que dados tabulares não são apropriados.
- Gabarito: CERTO
- Comentário: No modelo orientado a objetos, os dados são objetos (com classes, herança e encapsulamento), guardados por completo, sem limitações tabulares. É mais complexo e usado onde dados tabulares não são apropriados.

## Q006 · difícil · Quanto ao modelo de dados
Uma empresa precisa manter seus dados em tabelas relacionadas entre si, mas deseja também criar tipos de dados personalizados e armazenar documentos JSON. Um SGBD objeto-relacional, como o PostgreSQL, atende a essa necessidade, pois conjuga a estrutura relacional com recursos da orientação a objetos.
- Gabarito: CERTO
- Comentário: O objeto-relacional une a solidez do relacional (tabelas e relações) à flexibilidade da orientação a objetos: tipos personalizados, coleções, herança, métodos e estruturas mais complexas, como JSON, XML e objetos espaciais. Exemplos: PostgreSQL e Oracle.

## Q007 · médio · Quanto ao modelo de dados
Os bancos de dados NoSQL caracterizam-se por manter integralmente as regras rígidas do modelo relacional, obtendo ganho de desempenho por meio da escalabilidade vertical.
- Gabarito: ERRADO
- Comentário: O NoSQL abre mão de regras rígidas do modelo relacional e, com isso, ganha em escalabilidade horizontal e em desempenho.

## Q008 · fácil · Submodelos NoSQL
Uma plataforma que precisa armazenar registros em formato JSON, sem estrutura fixa, encontra nos bancos NoSQL orientados a documentos, como o MongoDB, solução adequada.
- Gabarito: CERTO
- Comentário: O submodelo de documentos serve para dados sem estrutura fixa (JSON); o MongoDB é o exemplo típico.

## Q009 · médio · Submodelos NoSQL
Redis e DynamoDB são exemplos de bancos NoSQL de grafos, indicados quando o foco está nas relações entre os dados.
- Gabarito: ERRADO
- Comentário: Redis e DynamoDB são exemplos do submodelo chave-valor, voltado para buscas rápidas. O exemplo de banco de grafos, focado nas relações, é o Neo4j.

## Q010 · médio · Submodelos NoSQL
Cassandra e HBase são exemplos de bancos NoSQL de colunas largas, voltados para análises massivas e para grande volume de escrita.
- Gabarito: CERTO
- Comentário: O submodelo de colunas largas serve a análises massivas e a grande volume de escrita; Cassandra e HBase são os exemplos.

## Q011 · difícil · Submodelos NoSQL
O modelo BASE, adotado por muitos bancos NoSQL, caracteriza-se pela consistência imediata dos dados após cada operação, em contraposição às garantias flexibilizadas do modelo ACID.
- Gabarito: ERRADO
- Comentário: É o contrário: o BASE (basically available, soft state, eventual consistency) flexibiliza as garantias ACID em favor da disponibilidade e adota a consistência eventual.

## Q012 · médio · Quanto à arquitetura (armazenamento)
Em um banco de dados distribuído, os dados podem ser fragmentados, horizontal ou verticalmente, ou replicados entre os nós, com cópias completas ou parciais, o que aumenta o desempenho, a disponibilidade e a tolerância a falhas.
- Gabarito: CERTO
- Comentário: O distribuído armazena os dados em servidores distintos, fragmentados ou replicados, distribuindo a carga de trabalho. O ganho está no desempenho, na disponibilidade e na tolerância a falhas.

## Q013 · difícil · Quanto à arquitetura (armazenamento)
Um banco de dados distribuído em que cada nó executa um SGBD de fabricante diferente classifica-se como homogêneo, pois todos os nós integram um mesmo sistema distribuído.
- Gabarito: ERRADO
- Comentário: Com SGBDs diferentes nos nós, o banco distribuído é heterogêneo. Homogêneo é aquele em que todos os nós usam o mesmo SGBD.

## Q014 · fácil · Quanto à arquitetura (armazenamento)
Os SGBDs em memória mantêm os dados na memória RAM para ganhar velocidade, costumando conservar cópia em disco para fins de backup.
- Gabarito: CERTO
- Comentário: O SGBD em memória mantém tudo na RAM, com cópia, em geral, em disco, para backup. O ganho é a velocidade.

## Q015 · médio · Quanto ao propósito de uso
O sistema que registra cada nota fiscal emitida pelos contribuintes, com inclusões, alterações e consultas simples e frequentes, é típico de ambiente OLTP; já o painel que compara a arrecadação dos últimos dez anos por setor econômico enquadra-se em ambiente OLAP.
- Gabarito: CERTO
- Comentário: O OLTP foca nas operações do dia a dia (CRUD), com consultas simples e frequentes sobre dados atuais. O OLAP serve à análise e ao apoio à decisão, com consultas complexas sobre grande volume histórico.

## Q016 · médio · Quanto ao propósito de uso
Em sistemas OLTP, os dados costumam ser históricos e consolidados, ao passo que, em sistemas OLAP, predominam dados atuais e normalizados.
- Gabarito: ERRADO
- Comentário: É o inverso: no OLTP, os dados são atuais e normalizados; no OLAP, históricos e consolidados.

## Q017 · médio · Quanto ao propósito de uso
O data warehouse armazena, em larga escala, dados organizados, tratados e integrados, enquanto o data lake, mais flexível, guarda dados de vários tipos em estado bruto.
- Gabarito: CERTO
- Comentário: Ambos armazenam dados em larga escala. O DW é a versão organizada, tratada, estruturada e integrada, que garante consistência; o DL é mais flexível, com vários tipos de dados em estado bruto.

## Q018 · difícil · Quanto ao propósito de uso
Para atender a exigências de rastreabilidade, um órgão precisa consultar não só o endereço atual de cada contribuinte, mas também todos os endereços anteriores e as datas das alterações. Para essa necessidade, o tipo de SGBD mais indicado é o espacial.
- Gabarito: ERRADO
- Comentário: Guardar dados atuais e versões anteriores, registrando as mudanças ao longo do tempo para rastreabilidade, é o papel do SGBD temporal. O espacial lida com dados geográficos (distâncias, interseções, medições).

## Q019 · fácil · Quanto ao propósito de uso
Os SGBDs espaciais lidam com dados geográficos e oferecem funções específicas, como o cálculo de distâncias e de interseções.
- Gabarito: CERTO
- Comentário: Os SGBDs espaciais trabalham com dados geográficos e têm funções de cálculo de distância, interseções e medições.

## Q020 · médio · Quanto ao propósito de uso
Os SGBDs de tempo real respondem às transações em curto espaço de tempo, ainda que, para isso, abram mão da consistência dos dados.
- Gabarito: ERRADO
- Comentário: Os SGBDs de tempo real respondem às transações em curto espaço de tempo mantendo a consistência, e não sacrificando-a.

## Q021 · fácil · Outras classificações
Quanto ao número de usuários, os SGBDs classificam-se em monousuário e multiusuário; quanto à finalidade, em de propósito geral e de propósito específico.
- Gabarito: CERTO
- Comentário: Além do modelo, da arquitetura e do propósito de uso, os SGBDs se classificam pelo número de usuários (mono × multiusuário), pela finalidade (geral × específica) e pelo custo e licença (código aberto × licença paga).

## Q022 · médio · Outras classificações
A classificação dos SGBDs em centralizados e distribuídos toma por critério o custo e o tipo de licença do software.
- Gabarito: ERRADO
- Comentário: Centralizado × distribuído é classificação quanto à arquitetura (armazenamento). Quanto ao custo e à licença, os SGBDs dividem-se em de código aberto (ex.: PostgreSQL, MySQL Community) e de licença paga.
