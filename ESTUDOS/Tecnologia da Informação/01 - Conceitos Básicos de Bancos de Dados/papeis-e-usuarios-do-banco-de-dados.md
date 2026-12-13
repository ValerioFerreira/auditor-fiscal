# Papéis e Usuários do Banco de Dados

## Papéis (roles)

- **Conjunto de permissões e privilégios** que **facilita a gestão de acesso a objetos e dados do banco**: em vez de conceder cada privilégio a cada usuário, cria-se o papel, concedem-se a ele os privilégios e atribui-se o papel aos usuários (em SQL, `CREATE ROLE` e `GRANT`).
- Também se fala em **papéis de gerenciamento dos dados**, funções que **podem ser executadas por uma ou mais pessoas**, entre elas o **DBA** e o **AD**.

## DBA × AD

| | DBA (Database Administrator) | AD (Administrador de Dados) |
|---|---|---|
| Foco | **Parte técnica** | **Nível conceitual**: o **significado dos dados**, sua **lógica e organização** |
| Atribuições | **Instala, configura, atualiza e dá manutenção** ao SGBD; **monitora o desempenho**; faz **backup**; **controle de acesso**; **cria índices** para o desempenho das consultas; **fine-tuning**; **zela pelo ACID** (configura e monitora os mecanismos do SGBD: níveis de isolamento, log, backup e recuperação; quem **garante** as propriedades são os **subsistemas do SGBD**) | **Modelagem**; **criação e manutenção do dicionário de dados**; **regras de negócio**; **qualidade da informação** |
| Níveis em que atua | **Físico** (armazenamento no disco) e **lógico** (organização e estruturação no banco) | **Conceitual** (estratégico e gerencial, ligado ao negócio) |

- Em resumo: o **AD toma as decisões estratégicas e define as políticas** sobre os dados da organização; o **DBA dá o suporte técnico** para implementá-las.

## Outros atores do ambiente de banco de dados

| Ator | Papel |
|---|---|
| **Projetistas de BD** | Identificam os dados a armazenar e escolhem as estruturas para representá-los |
| **Usuários finais casuais** | Acessam ocasionalmente, com consultas variadas |
| **Usuários finais iniciantes (paramétricos)** | Usam transações prontas e repetitivas (ex.: caixa de banco, reservas) |
| **Usuários finais sofisticados** | Conhecem o SGBD e montam consultas complexas (engenheiros, analistas) |
| **Usuários isolados (autônomos)** | Mantêm bancos pessoais com pacotes prontos |
| **Analistas de sistemas e programadores de aplicações** | Definem os requisitos e implementam as transações programadas |
| **Trabalhadores dos bastidores** | Projetam e implementam o próprio SGBD, desenvolvem ferramentas, operam e mantêm o ambiente |

## Pegadinhas

- "Papel (role) é o nome dado a cada usuário individual do banco de dados" → **ERRADO** (é um conjunto de privilégios atribuível a vários usuários).
- "Cabe ao administrador de dados instalar o SGBD, fazer backup e criar índices" → **ERRADO** (atribuições do DBA).
- "A manutenção do dicionário de dados e das regras de negócio é tarefa típica do AD" → **CERTO**.
- "O DBA atua apenas no nível físico do banco" → **ERRADO** (físico e lógico).
- "Usuários paramétricos elaboram consultas complexas, sem transações prontas" → **ERRADO** (usam transações prontas; quem monta consultas complexas é o usuário sofisticado).

## Referência

- ELMASRI, R.; NAVATHE, S. *Sistemas de Banco de Dados*; DATE, C. J. *Introdução a Sistemas de Bancos de Dados*.

## Relações com outros assuntos

- SGBD e sistema de banco de dados → `conceitos-basicos-de-banco-de-dados.md`
- ACID, garantido pelos subsistemas do SGBD e acompanhado pelo DBA → `transacoes-e-propriedades-acid.md`
- Níveis físico, conceitual e externo → `arquitetura-ansi-sparc.md`
- Modelagem e dicionário de dados → `modelos-de-dados-e-projeto-de-banco-de-dados.md`

## Mapa mental

- Papéis (roles)
  - Conjunto de permissões e privilégios
  - Facilita a gestão de acesso
- DBA
  - Parte técnica: instala, configura, backup, índices
  - Níveis físico e lógico; zela pelo ACID
- AD
  - Nível conceitual: significado e organização dos dados
  - Modelagem, dicionário de dados, regras de negócio, qualidade
- Outros atores
  - Projetistas; usuários casuais, paramétricos, sofisticados, isolados
  - Analistas e programadores; bastidores
