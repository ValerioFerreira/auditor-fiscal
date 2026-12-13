# Projeto de Banco de Dados e Modelos de Dados

## Etapas do projeto

- **Levantamento e análise de requisitos** → **projeto conceitual** → **projeto lógico** (mapeamento para o modelo de dados do SGBD) → **projeto físico**. Cada etapa produz um modelo, do mais abstrato ao mais concreto.

## Modelos

| Modelo | Também chamado | O que faz | Para quem |
|---|---|---|---|
| **Conceitual** | **Alto nível** | **Primeira etapa** da modelagem, o **"rascunho"**: descreve **abstratamente o que importa ao negócio**, normalmente pelo **DER** | Conecta a **equipe de desenvolvimento** e o **cliente** |
| **Lógico** | **De implementação**, **representativo** | **Tradução técnica** do conceitual, **independente de tecnologia específica** (depende só do **tipo genérico** de modelo), com **regras mais específicas e precisas** na estrutura | **Desenvolvedores** e **DBA** |
| **Físico** | **De baixo nível** | **Definição do armazenamento**: **tipos de dados, índices, criptografia, compressão**; **dependente da tecnologia** escolhida | **Desenvolvedores** e **DBA**, para criar o banco e as consultas |

### Modelo conceitual

- Normalmente utiliza o **DER (Diagrama Entidade-Relacionamento)**, um **mapa visual abstrato** do modelo entidade-relacionamento (Peter Chen, 1976), útil para **conectar a equipe de desenvolvimento e o cliente**. Foca em:
  1. **Entidades:** **o que está sendo guardado**;
  2. **Atributos:** **características** das entidades;
  3. **Relacionamentos:** **conexões** entre as entidades.
- É **independente** do SGBD e do tipo de modelo lógico que será usado.

### Modelo lógico

- Depende do **tipo genérico** de banco escolhido:
  - **Relacional:** tabelas com chaves;
  - **Hierárquico:** árvores com pais e filhos;
  - **Rede:** grafos;
  - **Orientado a objetos:** classes, atributos e herança...
- Trata os **relacionamentos** (por **chaves estrangeiras**, no relacional), o **mapeamento dos atributos compostos, multivalorados e derivados** do modelo conceitual e a **normalização**.
  - No modelo relacional, o atributo **composto** vira colunas simples; o **multivalorado** vira uma tabela própria; o **derivado** em regra **não é armazenado** (é calculado). Esses tipos de atributo são conceitos do modelo **ER**, e não colunas do modelo lógico.

### Modelo físico

- **Dependente da tecnologia** escolhida (se será PostgreSQL, MySQL, SQL Server...): define **tipos de dados, índices, criptografia, compressão**, particionamento e demais detalhes de armazenamento.

## Pegadinhas

- "O modelo conceitual já indica os tipos de dados e os índices de cada tabela" → **ERRADO** (isso é do modelo físico).
- "O modelo lógico é independente do tipo de banco (relacional, hierárquico, em rede)" → **ERRADO** (depende do tipo genérico; é independente apenas do SGBD específico).
- "O modelo físico depende do SGBD escolhido" → **CERTO**.
- "O DER é a representação usual do modelo conceitual" → **CERTO**.
- "No modelo relacional, um atributo multivalorado é armazenado como uma coluna com vários valores" → **ERRADO** (vira uma tabela própria).

## Referência

- ELMASRI, R.; NAVATHE, S. *Sistemas de Banco de Dados*; HEUSER, C. A. *Projeto de Banco de Dados*.

## Relações com outros assuntos

- Esquema conceitual e níveis da arquitetura → `arquitetura-ansi-sparc.md`
- Tipos de SGBD por modelo de dados → `classificacao-dos-sgbd.md`
- Documentação e prototipação → `conceitos-basicos-de-banco-de-dados.md`
- Modelagem conceitual (aula própria) — a estudar
- Modelagem lógica e normalização (aulas próprias) — a estudar

## Mapa mental

- Etapas
  - Requisitos → conceitual → lógico → físico
- Conceitual
  - Alto nível, rascunho do negócio
  - DER: entidades, atributos, relacionamentos
- Lógico
  - Tradução técnica; depende do tipo genérico
  - Chaves, mapeamento de atributos, normalização
- Físico
  - Baixo nível; depende do SGBD
  - Tipos de dados, índices, criptografia, compressão
