# Arquitetura ANSI/SPARC (Três Esquemas)

## Conceito

- **Modelo teórico** para estabelecer um **padrão de organização dos SGBD**, promovendo **independência (lógica e física)** entre os **dados** e os **programas** que os utilizam, **facilitando manutenção e segurança** e garantindo **flexibilidade** no gerenciamento e na expansão. Separa as aplicações dos usuários do banco de dados físico.

## Esquema × instância

| | Esquema | Instância |
|---|---|---|
| O que é | O **modelo do banco** (a descrição da sua estrutura) | O **conjunto atual de dados** em determinado momento |
| Natureza | **Estática**, **pouco variável** | **Dinâmica**, **variável** |
| Outros nomes | Intensão | Extensão, estado ou ocorrência do banco |

- O esquema é definido no projeto e guardado no **catálogo** do SGBD; a instância muda a cada inserção, alteração ou exclusão.

## Níveis arquiteturais

| Nível | Também chamado | O que descreve |
|---|---|---|
| **Externo** | **De visão**, **lógico do usuário** | A camada **mais próxima do usuário**: as **"views"** de cada usuário, que **simplificam o banco** e **ocultam o desnecessário ou proibido**, garantindo **segurança, simplicidade** e **independência lógica** (alterações no banco que não envolvem a view não a afetam) |
| **Conceitual** | **Lógico**, **lógico de comunidade** | Nível **intermediário** entre o interno e o externo. Tem um **esquema conceitual** que descreve a **estrutura do BD para a comunidade** de usuários, **ocultando detalhes das estruturas de armazenamento físico** e concentrando-se na **descrição, nas operações e nas restrições**. É normalmente baseado em um **projeto conceitual de alto nível**, e nele **reside a modelagem e a manutenção** do banco |
| **Interno** | **De armazenamento**, **físico** | O mais **próximo do armazenamento físico**, com um **esquema interno** que o descreve **em detalhes**. Fica **um nível de abstração acima da mídia física real**, focando no que afeta **desempenho, segurança física e economia de espaço** |

- **Nota:** o processo de **tradução entre os níveis** (**nos dois sentidos**) chama-se **mapeamento** (externo/conceitual e conceitual/interno).
- Os três esquemas são **descrições**: os dados reais existem só no nível físico. Muitos SGBDs **não separam completamente** os três níveis.

## Independência de dados

- **Capacidade de alterar a estrutura de um nível sem necessariamente impactar o outro** (o nível imediatamente superior):

| Tipo | O que muda | Relação entre níveis | Exemplo |
|---|---|---|---|
| **Lógica** | A **estrutura lógica** (esquema conceitual), sem alterar os esquemas externos nem os programas | **Conceitual e externo** | Incluir uma tabela ou uma coluna que as views existentes não usam |
| **Física** | A **forma de armazenamento físico** (esquema interno), sem alterar o esquema conceitual | **Interno e conceitual** | Criar um índice, reorganizar arquivos, trocar o dispositivo de armazenamento |

- A **independência lógica é mais difícil de alcançar** que a física, porque as aplicações dependem diretamente da estrutura lógica dos dados.

## Pegadinhas

- "A instância do banco de dados é estática, e o esquema muda a cada atualização" → **ERRADO** (é o contrário).
- "O nível externo descreve detalhadamente as estruturas de armazenamento e os caminhos de acesso" → **ERRADO** (isso é o nível interno).
- "Criar um índice sem precisar alterar o esquema conceitual é exemplo de independência lógica" → **ERRADO** (independência física).
- "A independência lógica relaciona os níveis conceitual e externo" → **CERTO**.
- "A independência física é mais difícil de obter que a lógica" → **ERRADO** (a lógica é a mais difícil).
- "O mapeamento entre os níveis ocorre em um único sentido, do externo para o interno" → **ERRADO** (nos dois sentidos).

## Referência

- ELMASRI, R.; NAVATHE, S. *Sistemas de Banco de Dados*; DATE, C. J. *Introdução a Sistemas de Bancos de Dados*.

## Relações com outros assuntos

- Isolamento entre programas e dados e múltiplas visões → `conceitos-basicos-de-banco-de-dados.md`
- Modelos conceitual, lógico e físico → `modelos-de-dados-e-projeto-de-banco-de-dados.md`
- Atuação do DBA e do AD por nível → `papeis-e-usuarios-do-banco-de-dados.md`

## Mapa mental

- Objetivo
  - Padrão de organização dos SGBD
  - Independência entre dados e programas
- Esquema × instância
  - Esquema: modelo, estático
  - Instância: dados atuais, dinâmica
- Níveis
  - Externo: views, segurança
  - Conceitual: estrutura para a comunidade
  - Interno: armazenamento físico
- Mapeamento
  - Tradução entre níveis, nos dois sentidos
- Independência de dados
  - Lógica: conceitual × externo (mais difícil)
  - Física: interno × conceitual
