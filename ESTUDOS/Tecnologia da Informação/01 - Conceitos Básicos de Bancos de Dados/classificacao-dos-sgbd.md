# Classificação dos SGBD

## Quanto ao modelo de dados

| Modelo | Como organiza os dados | Destaque |
|---|---|---|
| **Relacional** | Em **tabelas**, com **linhas e colunas**, usando os conceitos da **álgebra relacional**; cada tabela normalmente representa uma **entidade específica**, e as tabelas se conectam por **chaves (primárias e estrangeiras)** | Voltado para a **manutenção da integridade e da consistência**; usa por padrão a linguagem **SQL** (*Structured Query Language*) |
| **Hierárquico** | **Estrutura de árvore**, com cada registro ligado a um **único caminho**: **um filho só tem um pai**; **um pai pode ter mais de um filho** | Voltado para **velocidade**, mas de **manutenção mais difícil** quando os dados não se encaixam bem nas regras (ex.: IMS, da IBM) |
| **Em rede** | **Evolução do hierárquico**, com mais liberdade: o **filho pode ter mais de um pai** (grafo) | **Manutenção e navegação mais complexas** (ex.: padrão CODASYL) |
| **Orientado a objetos** | Dados tratados como **objetos**, com **classes, herança, encapsulamento**; devem ser **guardados por completo**, **sem limitações tabulares**, mantendo seus **métodos e comportamentos** | **Mais complexo**; usado onde **dados tabulares não são apropriados** |
| **Objeto-relacional** | Une a **solidez dos bancos relacionais** com a **flexibilidade da orientação a objetos**: **tabelas e relações**, mas com a possibilidade de criar **tipos de dados personalizados**, **coleções**, **herança**, **métodos** e estruturas mais complexas (**JSON, XML, objetos espaciais**) | Ex.: PostgreSQL e Oracle |
| **NoSQL** | **Abre mão de regras rígidas** do modelo relacional e ganha em **escalabilidade horizontal** e **desempenho** | Vários submodelos (abaixo) |

### Submodelos NoSQL

| Submodelo | Para quê | Exemplos |
|---|---|---|
| **Chave-valor** | **Buscas rápidas** | Redis, DynamoDB |
| **Documentos** | Dados **sem estrutura fixa** (JSON) | MongoDB |
| **Grafos** | **Foco nas relações** | Neo4j |
| **Colunas largas** | **Análises massivas** e grande volume de escrita | Cassandra, HBase |

- Muitos bancos NoSQL flexibilizam as garantias ACID em favor da disponibilidade, adotando o modelo **BASE** (*basically available, soft state, eventual consistency*: consistência **eventual**).

## Quanto à arquitetura (armazenamento)

| Tipo | Como funciona | Ganho |
|---|---|---|
| **Distribuído** | **Armazenamento em servidores distintos**, inclusive **fragmentado** (horizontal ou verticalmente) ou **replicado**, com **cópias completas ou parciais nos nós**, distribuindo a carga de trabalho | Mais **desempenho**, **disponibilidade** e **tolerância a falhas** |
| **Em memória** | **Mantém tudo na RAM**, com cópia, em geral, **em disco**, para **backup** | **Velocidade** |

- O contrário do distribuído é o **centralizado** (tudo em um só local). O distribuído pode ser **homogêneo** (o mesmo SGBD em todos os nós) ou **heterogêneo** (SGBDs diferentes).

## Quanto ao propósito de uso

| Tipo | Característica |
|---|---|
| **Analíticos (OLAP)** | **Otimizados para consultas mais complexas, análises históricas e cálculos pesados**, em relação aos **OLTP**, que **focam em CRUD** (transações do dia a dia). **Muito usados em BI** |
| **Data Warehouse / Data Lake** | **Armazenamento de dados em larga escala**: o **DW** é uma versão **organizada, tratada, estruturada e integrada**, garantindo **consistência**; o **DL** é **mais flexível**, com **vários tipos de dados armazenados em estado bruto** |
| **Temporais** | Guardam **dados atuais e versões anteriores**, registrando as **mudanças ao longo do tempo**, com foco em **rastreabilidade** |
| **Espaciais** | Lidam com **dados geográficos**, com funções específicas de **cálculo de distância, interseções, medições** |
| **Tempo real** | **Respondem a transações em curto espaço de tempo**, mantendo a **consistência** |

| | OLTP | OLAP |
|---|---|---|
| Uso | Operações do dia a dia (CRUD) | Análise e apoio à decisão |
| Consultas | Simples e frequentes | Complexas, sobre grande volume histórico |
| Dados | Atuais, normalizados | Históricos, consolidados |

## Outras classificações

- **Número de usuários:** monousuário × multiusuário.
- **Finalidade:** de propósito geral × de propósito específico.
- **Custo e licença:** código aberto (ex.: PostgreSQL, MySQL Community) × licença paga.

## Pegadinhas

- "No modelo hierárquico, um registro filho pode ter vários pais" → **ERRADO** (isso é o modelo em rede).
- "O modelo objeto-relacional abandona as tabelas e passa a armazenar apenas objetos" → **ERRADO** (mantém tabelas e relações, acrescentando recursos de orientação a objetos).
- "Bancos NoSQL privilegiam a escalabilidade horizontal em troca da rigidez do modelo relacional" → **CERTO**.
- "Bancos de grafos são indicados quando o foco está nas relações entre os dados" → **CERTO**.
- "Sistemas OLTP são otimizados para consultas analíticas sobre grandes volumes históricos" → **ERRADO** (isso é OLAP; OLTP foca no CRUD).
- "O data lake armazena apenas dados já tratados e integrados" → **ERRADO** (dados brutos; o tratado e integrado é o data warehouse).
- "Banco em memória dispensa qualquer cópia em disco" → **ERRADO** (em geral mantém cópia em disco para backup).

## Referência

- ELMASRI, R.; NAVATHE, S. *Sistemas de Banco de Dados*.

## Relações com outros assuntos

- Modelo lógico conforme o tipo de banco → `modelos-de-dados-e-projeto-de-banco-de-dados.md`
- ACID e transações → `transacoes-e-propriedades-acid.md`
- NoSQL (aula própria) — a estudar
- Data Warehouse e Business Intelligence (aula própria) — a estudar

## Mapa mental

- Modelo de dados
  - Relacional: tabelas, chaves, SQL
  - Hierárquico (um pai) e em rede (vários pais)
  - Orientado a objetos e objeto-relacional
  - NoSQL: chave-valor, documentos, grafos, colunas largas
- Arquitetura
  - Distribuído: fragmentação e replicação
  - Em memória: RAM, cópia em disco
- Propósito
  - OLAP × OLTP; BI
  - Data warehouse × data lake
  - Temporais, espaciais, tempo real
