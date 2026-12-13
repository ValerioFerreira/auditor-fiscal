# Questões de múltipla escolha — Arquitetura ANSI/SPARC (Três Esquemas)
<!-- cobertura
Conceito = fc5d3faa6d
Esquema × instância = d980a7cb51
Níveis arquiteturais = dd967f7e4b
Independência de dados = 0072487dfc
Pegadinhas = 0fd0061c04
Referência = de39c6cbce
-->

## M001 · fácil · CEBRASPE · Conceito
Assinale a opção correta a respeito da arquitetura ANSI/SPARC de três esquemas.

- A) Trata-se de SGBD comercial que impôs aos demais fabricantes um formato único de armazenamento físico.
- B) Seu objetivo é aproximar as aplicações do banco de dados físico, para que acessem diretamente o armazenamento.
- C) Trata-se de modelo teórico que padroniza a organização dos SGBDs e promove a independência entre dados e programas.
- D) Seu objetivo principal é dispensar o catálogo, já que os esquemas passam a ficar embutidos nas aplicações.
- E) Trata-se de linguagem padronizada para a definição e a manipulação de dados em bancos relacionais.
- Gabarito: C
- Comentário: A arquitetura ANSI/SPARC é modelo teórico que estabelece um padrão de organização dos SGBDs e promove a independência (lógica e física) entre os dados e os programas. Não é produto comercial (A); separa, e não aproxima, as aplicações do banco físico (B); não dispensa o catálogo, onde o esquema é guardado (D); e a linguagem de definição e manipulação de bancos relacionais é a SQL (E).

## M002 · médio · FGV · Esquema × instância
Durante o projeto do sistema de cadastro fiscal do Estado Kappa, definiu-se que a tabela Contribuinte teria as colunas CPF, nome e município. Em 31 de dezembro, essa tabela continha 1.250.000 linhas; no dia seguinte, após novas inscrições e baixas, passou a conter 1.251.300 linhas.

Considerando os conceitos de esquema e de instância, assinale a afirmativa correta.

- A) A definição das colunas integra o esquema, que é estável, e o conteúdo de cada dia corresponde a uma instância.
- B) A definição das colunas integra a instância, que é estável, e o conteúdo de cada dia corresponde ao esquema.
- C) O esquema mudou de um dia para o outro, já que linhas foram incluídas e excluídas da tabela.
- D) A instância é única e imutável, pois foi fixada no projeto e guardada no catálogo do SGBD.
- E) Esquema e instância são sinônimos, pois ambos designam o conjunto de linhas armazenadas.
- Gabarito: A
- Comentário: O esquema é a descrição da estrutura do banco, definida no projeto e guardada no catálogo, de natureza estática; a instância é o conjunto atual de dados em determinado momento, dinâmica, que muda a cada inserção, alteração ou exclusão. B inverte os conceitos; inclusões e baixas alteram a instância, e não o esquema (C); o que fica fixado no projeto e no catálogo é o esquema (D); e os conceitos não se confundem (E).

## M003 · médio · CEBRASPE · Esquema × instância
No que se refere à terminologia associada a esquema e instância de banco de dados, assinale a opção correta.

- A) O esquema também é chamado de extensão, por abranger todas as linhas armazenadas no banco.
- B) A instância também é chamada de intensão, por expressar a estrutura definida no projeto.
- C) O estado do banco de dados é sinônimo de esquema e só se altera com a reorganização física.
- D) A ocorrência do banco de dados corresponde à descrição estática de sua estrutura.
- E) A instância também é chamada de extensão ou estado, e o esquema, de intensão.
- Gabarito: E
- Comentário: O esquema é também chamado de intensão; a instância, de extensão, estado ou ocorrência do banco. A e B trocam os nomes; estado e ocorrência são sinônimos de instância, que é dinâmica, e não de esquema (C e D).

## M004 · fácil · CEBRASPE · Níveis arquiteturais
Na arquitetura ANSI/SPARC, o nível mais próximo do usuário, que reúne as visões (views) de cada usuário, simplifica o banco e oculta o que é desnecessário ou proibido, é o nível

- A) interno.
- B) externo.
- C) conceitual.
- D) de armazenamento.
- E) lógico de comunidade.
- Gabarito: B
- Comentário: O nível externo (de visão, ou lógico do usuário) é o mais próximo do usuário: reúne as views, simplifica o banco e oculta o desnecessário ou proibido, com ganho de segurança, simplicidade e independência lógica. Interno e de armazenamento (A e D) são o nível mais próximo do armazenamento físico; conceitual e lógico de comunidade (C e E) são o nível intermediário.

## M005 · médio · FGV · Níveis arquiteturais
Relacione cada nível da arquitetura ANSI/SPARC às denominações alternativas que recebe.

1. Externo

2. Conceitual

3. Interno

( ) Nível de armazenamento ou físico.

( ) Nível de visão ou lógico do usuário.

( ) Nível lógico ou lógico de comunidade.

Assinale a opção que apresenta a sequência correta, de cima para baixo.

- A) 1 – 3 – 2.
- B) 3 – 2 – 1.
- C) 2 – 1 – 3.
- D) 3 – 1 – 2.
- E) 1 – 2 – 3.
- Gabarito: D
- Comentário: O nível interno também é chamado de armazenamento ou físico (3); o externo, de visão ou lógico do usuário (1); e o conceitual, de lógico ou lógico de comunidade (2). A sequência é 3 – 1 – 2.

## M006 · médio · CEBRASPE · Níveis arquiteturais
Acerca do nível interno da arquitetura ANSI/SPARC, assinale a opção correta.

- A) Seu esquema descreve em detalhes o armazenamento, com foco em desempenho, segurança física e economia de espaço.
- B) Corresponde à própria mídia física real, razão pela qual dispensa qualquer abstração dos dados armazenados.
- C) Reúne as visões de cada usuário, ocultando os dados que lhe são desnecessários ou proibidos.
- D) Descreve a estrutura do banco para a comunidade de usuários, ocultando os detalhes de armazenamento.
- E) Situa-se entre os níveis externo e conceitual e concentra a modelagem e a manutenção do banco.
- Gabarito: A
- Comentário: O nível interno tem um esquema interno que descreve em detalhes o armazenamento físico, focando no que afeta desempenho, segurança física e economia de espaço. Ele fica um nível de abstração acima da mídia física real (B); as views são do nível externo (C); a descrição para a comunidade é do nível conceitual (D), que é o intermediário, entre o interno e o externo, e onde reside a modelagem (E).

## M007 · médio · FGV · Níveis arquiteturais
Analise as afirmativas a seguir sobre o nível conceitual da arquitetura ANSI/SPARC.

I. Seu esquema descreve a estrutura do banco de dados para a comunidade de usuários e oculta os detalhes das estruturas de armazenamento físico.

II. Concentra-se na descrição, nas operações e nas restrições dos dados e costuma basear-se em um projeto conceitual de alto nível.

III. É o nível mais próximo do usuário, composto pelas visões que cada usuário tem do banco.

Está correto o que se afirma em

- A) I, apenas.
- B) III, apenas.
- C) I e II, apenas.
- D) I e III, apenas.
- E) II e III, apenas.
- Gabarito: C
- Comentário: I e II estão corretas: o esquema conceitual descreve a estrutura do BD para a comunidade de usuários, oculta os detalhes do armazenamento físico, concentra-se na descrição, nas operações e nas restrições e é normalmente baseado em um projeto conceitual de alto nível. III está errada: o nível mais próximo do usuário, com as views, é o externo; o conceitual é o intermediário.

## M008 · difícil · CEBRASPE · Níveis arquiteturais
Com relação aos esquemas e aos mapeamentos da arquitetura ANSI/SPARC, assinale a opção correta.

- A) O mapeamento ocorre em um único sentido, traduzindo as requisições do nível externo para o interno.
- B) Cada um dos três níveis armazena sua própria cópia dos dados, sincronizada por meio de mapeamentos.
- C) Todos os SGBDs comerciais separam completamente os três níveis, como condição de conformidade.
- D) Os esquemas externo, conceitual e interno são alterados a cada inserção ou exclusão de dados.
- E) Os três esquemas são descrições, já que os dados efetivamente existem apenas no nível físico.
- Gabarito: E
- Comentário: Os três esquemas são descrições: os dados reais existem só no nível físico. O mapeamento, isto é, a tradução entre os níveis (externo/conceitual e conceitual/interno), ocorre nos dois sentidos (A); os níveis não guardam cópias próprias dos dados (B); muitos SGBDs não separam completamente os três níveis (C); e o que muda a cada inserção ou exclusão é a instância, e não o esquema (D).

## M009 · fácil · FGV · Independência de dados
Para acelerar as consultas ao cadastro de imóveis, a equipe de banco de dados de um município criou um índice e reorganizou os arquivos de armazenamento. O esquema conceitual, os esquemas externos e os programas de aplicação não precisaram ser alterados.

Essa situação ilustra a

- A) independência lógica de dados, que envolve os níveis conceitual e externo.
- B) independência física de dados, que envolve os níveis interno e conceitual.
- C) independência lógica de dados, que envolve os níveis interno e conceitual.
- D) independência física de dados, que envolve os níveis conceitual e externo.
- E) natureza de autodescrição, que envolve os níveis externo e interno.
- Gabarito: B
- Comentário: Criar índice e reorganizar arquivos alteram o esquema interno sem afetar o conceitual: é a independência física, que relaciona os níveis interno e conceitual. A independência lógica envolve os níveis conceitual e externo e trata de mudança no esquema conceitual (A e C); D atribui à independência física os níveis da lógica; e a autodescrição refere-se aos metadados no catálogo (E).

## M010 · difícil · CEBRASPE · Independência de dados
Em um banco de dados de uma secretaria de fazenda, foi incluída nova coluna na tabela de processos fiscais. Nenhuma das visões existentes utiliza essa coluna, e os programas que acessam o banco por meio delas não precisaram ser modificados. Nessa situação,

- A) houve independência física, pois a alteração ocorreu apenas no esquema interno.
- B) houve independência física, pois os esquemas externos não foram afetados.
- C) houve independência lógica, pois a alteração ocorreu apenas no esquema interno.
- D) houve independência lógica, pois mudou o esquema conceitual, e não os externos.
- E) não houve independência de dados, pois o esquema conceitual foi alterado.
- Gabarito: D
- Comentário: Incluir tabela ou coluna que as views existentes não usam é o exemplo típico de independência lógica: muda-se o esquema conceitual sem alterar os esquemas externos nem os programas. A inclusão de coluna é mudança na estrutura lógica, e não no esquema interno (A e C); a independência física preserva o esquema conceitual diante de mudanças no interno (B); e alterar o esquema conceitual sem afetar os externos é justamente a independência lógica (E).

## M011 · difícil · FGV · Independência de dados
Analise as afirmativas a seguir sobre a independência de dados.

I. A independência lógica é mais difícil de alcançar que a física, porque as aplicações dependem diretamente da estrutura lógica dos dados.

II. A independência física permite alterar o esquema interno sem alterar o esquema conceitual.

III. A troca do dispositivo de armazenamento sem impacto sobre o esquema conceitual exemplifica a independência lógica.

Está correto o que se afirma em

- A) I, apenas.
- B) II, apenas.
- C) I e II, apenas.
- D) I e III, apenas.
- E) II e III, apenas.
- Gabarito: C
- Comentário: I está correta: a independência lógica é mais difícil de alcançar, porque as aplicações dependem diretamente da estrutura lógica. II está correta: a independência física altera a forma de armazenamento (esquema interno) sem alterar o conceitual. III está errada: trocar o dispositivo de armazenamento é exemplo de independência física.

## M012 · fácil · FGV · Independência de dados
Na arquitetura de três esquemas, a capacidade de alterar a estrutura de um nível sem necessariamente impactar o nível imediatamente superior denomina-se

- A) independência de dados.
- B) mapeamento entre níveis.
- C) natureza de autodescrição.
- D) serialização lógica.
- E) redundância controlada.
- Gabarito: A
- Comentário: Independência de dados é a capacidade de alterar a estrutura de um nível sem necessariamente impactar o nível imediatamente superior. O mapeamento é o processo de tradução entre os níveis (B); a autodescrição refere-se aos metadados no catálogo (C); a serialização lógica liga-se ao isolamento das transações (D); e a redundância controlada é vantagem da abordagem de banco de dados (E).
