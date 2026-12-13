# Conceitos Básicos de Banco de Dados

## Conceitos

- **Banco de dados (BD):** **coleção logicamente coerente de dados inter-relacionados**, **com algum significado**, que **representam um aspecto do mundo real** ("**minimundo**" ou "**universo de discurso**"), **projetado** para uma **finalidade** e **usuários específicos**. Um conjunto aleatório de dados **não** é um banco de dados.

| | Dados | Informação |
|---|---|---|
| O que é | **Fatos registrados** com algum **significado implícito** | **Conjunto de dados organizados e combinados de maneira útil** |
| Natureza | **Elementos brutos** | **Faz sentido** e **gera conhecimento** |

- **SGBD (Sistema Gerenciador de Banco de Dados):** **coleção de programas** que permite aos usuários **criar e manter** bancos de dados, facilitando a **definição, construção, manipulação, compartilhamento, proteção e manutenção** de um banco.
- **Documentação:** **registro organizado das decisões, estruturas e regras** do projeto do BD, contendo o **modelo de dados** (conceitual, lógico, físico), a **descrição das tabelas**, as **regras de negócio**, as decisões de **segurança, acesso e integridade**, os **padrões e convenções**, entre outros.
- **Prototipação:** criação de uma **versão inicial**, para **testar ideias, validar** e **obter feedback**.
- **SGBDs mais conhecidos:** **SQL Server, Oracle, DB2, MySQL, PostgreSQL, Firebird** (relacionais; PostgreSQL e Oracle também têm recursos **objeto-relacionais**: ver `classificacao-dos-sgbd.md`).
- **SQL:** linguagem usada para **gerenciar e manipular BD relacionais**. Seus comandos costumam ser agrupados em:

| Grupo | Para quê | Comandos |
|---|---|---|
| **DDL** (definição) | Criar e alterar a estrutura | CREATE, ALTER, DROP |
| **DML** (manipulação) | Incluir, alterar, excluir e consultar dados | INSERT, UPDATE, DELETE, SELECT (há quem separe o SELECT como **DQL**) |
| **DCL** (controle) | Conceder e retirar permissões | GRANT, REVOKE |
| **DTL/TCL** (transação) | Confirmar ou desfazer transações | COMMIT, ROLLBACK |

- **CRUD:** as quatro operações básicas sobre os dados:

| Letra | Operação | Comando SQL |
|---|---|---|
| **C** (Create) | **Inserção** | INSERT |
| **R** (Read) | **Consulta** | SELECT |
| **U** (Update) | **Modificação** | UPDATE |
| **D** (Delete) | **Remoção** | DELETE |

## Sistema de Banco de Dados (SBD)

> **SBD = BD + SGBD + Aplicações** (estas últimas, **não obrigatórias**)

### Componentes

1. **Usuários e programadores:** **interagem** com o sistema, consultando, desenvolvendo...
2. **Aplicações e consultas:** camada usada **diretamente pelo usuário** (um sistema, um software interno, uma interface de comandos SQL...).
3. **Softwares de SGBD:** softwares que **gerenciam todo o banco**, divididos em:
   1. **Processador de consultas/programas**;
   2. **Acesso a dados armazenados**.
4. **Metadados:** **definições do banco** (estrutura de tabelas, relacionamentos, tipos de dados, chaves...), guardadas no **catálogo** do SGBD.
5. **BD armazenado:** onde estão os **dados reais** do sistema.

## Características dos BD

### Abordagem esparsa × abordagem de BD

- Na **abordagem esparsa** (**processamento tradicional de arquivos**), **cada aplicação mantém seus próprios arquivos**, o que gera **redundância** e **inconsistência**. Na **abordagem de BD**, há **um repositório único**, definido uma vez e **compartilhado** por vários usuários e aplicações.

### Vantagens

- **Dados compartilháveis**;
- **Redução de redundância** (redundância **controlada**, não eliminada: às vezes se duplica dado de propósito, por desempenho);
- **Minimização da inconsistência**;
- **Melhoria na segurança**;
- **Garantia de integridade**;
- **Suporte a transações** (**A**tômicas, **C**onsistentes, **I**soladas e **D**uráveis: ver `transacoes-e-propriedades-acid.md`);
- **Padronização** de dados;
- **Conciliação de conflitos** (equilíbrio entre requisitos conflitantes dos usuários).

### Diferenças (características da abordagem de BD)

| Característica | Significado |
|---|---|
| **Natureza de autodescrição** de um SBD | Os **metadados** ficam dentro do **catálogo** do SGBD, e não embutidos nos programas |
| **Isolamento entre programas e dados**, e **abstração de dados** | Permite **modificar a estrutura sem afetar o código** (independência programa-dados) |
| **Suporte de múltiplas visões** dos dados | Cada usuário vê o banco **adequado às suas necessidades** |
| **Compartilhamento de dados** e **processamento de transação multiusuário** | Vários usuários ao mesmo tempo, com **mecanismos de controle de concorrência** |

## Pegadinhas

- "Qualquer conjunto aleatório de dados armazenados em computador constitui um banco de dados" → **ERRADO** (coleção logicamente coerente, com significado e finalidade).
- "SGBD e banco de dados são sinônimos" → **ERRADO** (o SGBD é o software que gerencia o banco).
- "Sistema de banco de dados é o conjunto formado pelo banco de dados e pelo SGBD" → **CERTO** (as aplicações podem ser incluídas, mas não são obrigatórias).
- "A abordagem de banco de dados elimina totalmente a redundância" → **ERRADO** (reduz e controla).
- "Num SBD, a estrutura dos dados fica definida dentro de cada programa de aplicação" → **ERRADO** (fica no catálogo: autodescrição).
- "No acrônimo CRUD, o R corresponde à remoção de registros" → **ERRADO** (R = Read, consulta; a remoção é o D).
- "GRANT e REVOKE são comandos de DDL" → **ERRADO** (DCL).

## Referência

- ELMASRI, R.; NAVATHE, S. *Sistemas de Banco de Dados*; DATE, C. J. *Introdução a Sistemas de Bancos de Dados*.

## Relações com outros assuntos

- Transações e ACID → `transacoes-e-propriedades-acid.md`
- Papéis e administração do banco → `papeis-e-usuarios-do-banco-de-dados.md`
- Níveis de abstração e independência de dados → `arquitetura-ansi-sparc.md`
- Projeto e modelos de dados → `modelos-de-dados-e-projeto-de-banco-de-dados.md`
- Tipos de SGBD → `classificacao-dos-sgbd.md`

## Mapa mental

- Conceitos
  - BD: coleção coerente, minimundo, finalidade
  - Dados brutos × informação útil
  - SGBD: programas para criar e manter
- SQL e CRUD
  - DDL, DML, DCL, DTL
  - Inserção, consulta, modificação, remoção
- Sistema de banco de dados
  - BD + SGBD (+ aplicações opcionais)
  - Usuários, aplicações, software, metadados, BD armazenado
- Vantagens
  - Compartilhamento, menos redundância e inconsistência
  - Segurança, integridade, transações, padronização
- Características
  - Autodescrição (catálogo)
  - Isolamento e abstração
  - Múltiplas visões; multiusuário
