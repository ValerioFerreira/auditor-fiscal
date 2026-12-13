# Questões de múltipla escolha — Conceitos Básicos de Banco de Dados
<!-- cobertura
Conceitos = 2b761f9c45
Sistema de Banco de Dados (SBD) = 2bf18c6555
Características dos BD = fa05442cef
Pegadinhas = 12455de92f
Referência = de39c6cbce
-->

## M001 · fácil · CEBRASPE · Conceitos
Assinale a opção correta a respeito do conceito de banco de dados.

- A) Qualquer conjunto de dados gravados em meio digital constitui banco de dados, ainda que reunidos de forma aleatória.
- B) Banco de dados é a coleção de programas que permite aos usuários criar, manter e proteger as bases de dados.
- C) Banco de dados é coleção logicamente coerente de dados inter-relacionados, com significado, projetada para finalidade específica.
- D) Banco de dados é o conjunto formado, obrigatoriamente, pelos dados armazenados, pelo SGBD e pelos programas de aplicação.
- E) Banco de dados deve representar todo o mundo real da organização, sem vínculo com finalidade ou usuários determinados.
- Gabarito: C
- Comentário: Banco de dados é uma coleção logicamente coerente de dados inter-relacionados, com algum significado, que representa um aspecto do mundo real (o minimundo) e é projetada para finalidade e usuários específicos. Um conjunto aleatório de dados não é banco de dados (A); a coleção de programas é o SGBD (B); BD + SGBD + aplicações é o sistema de banco de dados, e as aplicações nem são obrigatórias (D); o banco representa um aspecto do mundo real, e não o todo (E).

## M002 · fácil · FGV · Conceitos
Na Secretaria de Fazenda do Estado Alfa, um sistema registra, para cada nota fiscal, o CNPJ do emitente, a data e o valor da operação. Um analista cruza esses registros e produz um relatório que mostra a evolução mensal do faturamento declarado por setor econômico, o que permite à fiscalização selecionar contribuintes para auditoria.

Os registros isolados e o relatório produzido correspondem, respectivamente, a

- A) informação e dados.
- B) metadados e informação.
- C) dados e metadados.
- D) dados e informação.
- E) informação e metadados.
- Gabarito: D
- Comentário: Dados são fatos registrados, com significado implícito, e funcionam como elementos brutos (cada CNPJ, data e valor); informação é o conjunto de dados organizados e combinados de maneira útil, que faz sentido e gera conhecimento (o relatório que orienta a seleção). A inversão (A e E) troca os conceitos, e metadados são as definições do banco (estrutura das tabelas, tipos de dados, chaves), não o conteúdo nem o relatório (B e C).

## M003 · fácil · FGV · Conceitos
Na construção do banco de dados de um novo sistema de controle do ITCMD, a equipe do Estado Gama adotou duas providências:

I. registrou, de forma organizada, os modelos conceitual, lógico e físico, a descrição das tabelas, as regras de negócio e as decisões de segurança, acesso e integridade;

II. construiu uma versão inicial do sistema para testar ideias, validá-las com os usuários e obter feedback.

As providências I e II correspondem, respectivamente, a

- A) documentação e prototipação.
- B) prototipação e documentação.
- C) documentação e normalização.
- D) modelagem física e prototipação.
- E) modelagem conceitual e implantação.
- Gabarito: A
- Comentário: A documentação é o registro organizado das decisões, estruturas e regras do projeto (modelos conceitual, lógico e físico, tabelas, regras de negócio, segurança, acesso e integridade); a prototipação é a criação de versão inicial para testar ideias, validar e obter feedback. A alternativa B inverte os conceitos; a providência I não se limita ao modelo físico nem ao conceitual (D e E), e a versão inicial para validação não é normalização nem implantação (C e E).

## M004 · médio · FGV · Conceitos
Em um sistema de cadastro de contribuintes, as quatro operações básicas sobre os dados, representadas pelo acrônimo CRUD, foram associadas aos comandos SQL correspondentes.

Assinale a opção que apresenta a associação correta.

- A) C – CREATE; R – SELECT; U – UPDATE; D – DROP.
- B) C – INSERT; R – REVOKE; U – UPDATE; D – DELETE.
- C) C – INSERT; R – SELECT; U – ALTER; D – DELETE.
- D) C – CREATE; R – READ; U – UPDATE; D – DELETE.
- E) C – INSERT; R – SELECT; U – UPDATE; D – DELETE.
- Gabarito: E
- Comentário: No CRUD, Create (inserção) corresponde a INSERT, Read (consulta) a SELECT, Update (modificação) a UPDATE e Delete (remoção) a DELETE. CREATE, ALTER e DROP são comandos de DDL, que mexem na estrutura, e não nos dados (A, C e D); REVOKE é comando de DCL, que retira permissões (B); e READ não é comando SQL (D).

## M005 · médio · CEBRASPE · Sistema de Banco de Dados (SBD)
Acerca do sistema de banco de dados (SBD), assinale a opção correta.

- A) O SBD é sinônimo de SGBD, pois as duas siglas designam o software que gerencia o banco.
- B) O SBD reúne o banco de dados e o SGBD, e as aplicações podem integrá-lo, sem serem obrigatórias.
- C) O SBD exige programas de aplicação, componentes obrigatórios que o distinguem do próprio SGBD.
- D) O SBD corresponde apenas ao banco de dados armazenado, excluídos o software gerenciador e o catálogo.
- E) O SBD é formado apenas pelo SGBD e pelas aplicações, mantendo-se os dados fora do sistema.
- Gabarito: B
- Comentário: SBD = BD + SGBD + aplicações, sendo as aplicações não obrigatórias. O SGBD é só o software gerenciador, parte do SBD (A); as aplicações não são obrigatórias (C); e o SBD não se reduz ao banco armazenado (D) nem dispensa o próprio banco de dados (E).

## M006 · médio · FGV · Componentes
Analise as afirmativas a seguir, a respeito dos componentes de um sistema de banco de dados (SBD).

I. Os metadados, como a estrutura das tabelas, os tipos de dados e as chaves, ficam guardados no catálogo do SGBD.

II. O banco de dados armazenado é o componente em que se encontram os dados reais do sistema.

III. A camada de aplicações e consultas, usada diretamente pelo usuário, é componente obrigatório do SBD, sem o qual ele não existe.

Está correto o que se afirma em

- A) I, apenas.
- B) III, apenas.
- C) I e II, apenas.
- D) II e III, apenas.
- E) I, II e III.
- Gabarito: C
- Comentário: I está correta: os metadados são as definições do banco (estrutura de tabelas, relacionamentos, tipos de dados, chaves), guardadas no catálogo do SGBD. II está correta: os dados reais ficam no BD armazenado. III está errada: as aplicações e consultas são a camada usada diretamente pelo usuário, mas não são obrigatórias no SBD (SBD = BD + SGBD + aplicações, estas não obrigatórias).

## M007 · fácil · CEBRASPE · Abordagem esparsa × abordagem de BD
No processamento tradicional de arquivos (abordagem esparsa), cada aplicação mantém seus próprios arquivos. Uma consequência típica dessa abordagem é

- A) a redundância e a inconsistência dos dados.
- B) a existência de repositório único, compartilhado por todas as aplicações.
- C) a definição da estrutura dos dados uma única vez, no catálogo do SGBD.
- D) o controle centralizado da concorrência entre usuários simultâneos.
- E) a independência entre os programas e a estrutura dos dados.
- Gabarito: A
- Comentário: Como cada aplicação mantém seus próprios arquivos, os mesmos dados se repetem e podem divergir: redundância e inconsistência. Repositório único compartilhado (B), estrutura definida uma vez no catálogo (C), controle de concorrência (D) e independência entre programas e dados (E) são características da abordagem de banco de dados.

## M008 · difícil · FGV · Vantagens
Ao unificar em um só banco de dados os cadastros antes mantidos em arquivos próprios pelos setores de arrecadação e de fiscalização, o órgão Beta decidiu manter, de propósito, uma cópia do nome do contribuinte na tabela de autos de infração, para acelerar a emissão de relatórios.

À luz das vantagens da abordagem de banco de dados, assinale a afirmativa correta sobre essa decisão.

- A) É vedada, porque a abordagem de banco de dados exige a eliminação total de qualquer redundância.
- B) É inviável, porque o SGBD bloqueia automaticamente toda duplicação de dados entre tabelas distintas.
- C) É típica do processamento tradicional de arquivos e descaracteriza o repositório único adotado.
- D) É admissível, porque a abordagem de BD controla a redundância e aceita duplicá-la por desempenho.
- E) É exemplo de autodescrição, porque o nome copiado passa a integrar os metadados do catálogo.
- Gabarito: D
- Comentário: A abordagem de banco de dados reduz a redundância, que passa a ser controlada, e não eliminada: às vezes se duplica dado de propósito, por desempenho. Não há exigência de eliminação total (A) nem bloqueio automático de toda duplicação (B); a duplicação controlada não converte o banco em arquivos esparsos (C); e o nome do contribuinte é dado, não metadado (E).

## M009 · médio · CEBRASPE · Vantagens
Assinale a opção que apresenta apenas vantagens da abordagem de banco de dados.

- A) eliminação total da redundância, padronização de dados e garantia de integridade
- B) compartilhamento de dados, garantia de integridade e conciliação de requisitos conflitantes
- C) arquivos próprios para cada aplicação, melhoria na segurança e padronização de dados
- D) estrutura dos dados embutida nos programas, suporte a transações e menor inconsistência
- E) aumento da inconsistência, suporte a múltiplas visões e compartilhamento de dados
- Gabarito: B
- Comentário: Dados compartilháveis, garantia de integridade e conciliação de conflitos (equilíbrio entre requisitos conflitantes dos usuários) estão entre as vantagens da abordagem de BD. A redundância é reduzida e controlada, não eliminada (A); arquivos próprios por aplicação são a abordagem esparsa (C); a estrutura fica no catálogo, e não nos programas (D); e a abordagem minimiza a inconsistência (E).

## M010 · difícil · FGV · Diferenças (características da abordagem de BD)
Relacione cada característica da abordagem de banco de dados à situação que a ilustra.

1. Natureza de autodescrição

2. Isolamento entre programas e dados, e abstração de dados

3. Suporte de múltiplas visões dos dados

4. Compartilhamento de dados e processamento de transação multiusuário

( ) O setor de cobrança enxerga apenas os débitos em aberto, enquanto a ouvidoria enxerga somente os dados de contato dos contribuintes.

( ) Dois atendentes atualizam cadastros ao mesmo tempo, e o SGBD aplica mecanismos de controle de concorrência.

( ) A equipe acrescenta um campo a uma tabela sem precisar reescrever o código dos programas que não o utilizam.

( ) A definição das tabelas, dos tipos de dados e das chaves fica registrada no catálogo, e não no código das aplicações.

Assinale a opção que apresenta a sequência correta, de cima para baixo.

- A) 3 – 2 – 4 – 1.
- B) 1 – 4 – 2 – 3.
- C) 3 – 4 – 1 – 2.
- D) 2 – 4 – 3 – 1.
- E) 3 – 4 – 2 – 1.
- Gabarito: E
- Comentário: Cada setor vendo o banco conforme suas necessidades é o suporte de múltiplas visões (3); vários usuários ao mesmo tempo, com controle de concorrência, é o processamento de transação multiusuário (4); modificar a estrutura sem afetar o código é o isolamento entre programas e dados (2); e os metadados no catálogo, e não nos programas, são a natureza de autodescrição (1). A sequência é 3 – 4 – 2 – 1.

## M011 · fácil · CEBRASPE · Diferenças (características da abordagem de BD)
Em um sistema de banco de dados, o fato de os metadados que descrevem a estrutura do banco ficarem armazenados no catálogo do SGBD, e não embutidos nos programas de aplicação, corresponde à característica denominada

- A) suporte de múltiplas visões.
- B) processamento de transação multiusuário.
- C) natureza de autodescrição.
- D) conciliação de conflitos.
- E) controle da redundância.
- Gabarito: C
- Comentário: A natureza de autodescrição do SBD consiste em manter os metadados no catálogo do SGBD, e não nos programas. Múltiplas visões (A) dizem respeito ao que cada usuário enxerga; o processamento multiusuário (B), ao acesso simultâneo com controle de concorrência; e a conciliação de conflitos (D) e o controle da redundância (E) são vantagens da abordagem, sem relação com o lugar dos metadados.

## M012 · médio · CEBRASPE · Vantagens
Entre as vantagens da abordagem de banco de dados, a conciliação de conflitos consiste no(a)

- A) equilíbrio entre requisitos conflitantes dos diversos usuários do banco de dados.
- B) controle das transações simultâneas, para que não interfiram umas nas outras.
- C) desfazimento das operações de uma transação que falhou antes de sua conclusão.
- D) eliminação dos registros duplicados mantidos por aplicações diferentes.
- E) recuperação dos dados após falha, a partir de logs e de cópias de segurança.
- Gabarito: A
- Comentário: A conciliação de conflitos é o equilíbrio entre requisitos conflitantes dos usuários. O controle de transações simultâneas é o controle de concorrência, ligado ao isolamento (B); desfazer a transação que falhou é o ROLLBACK, ligado à atomicidade (C); a redundância é controlada, e não eliminada (D); e a recuperação após falha liga-se à durabilidade (E).

## M013 · médio · FGV · Conceitos
Em um órgão fazendário, o analista precisa indicar o tipo de software que permite aos usuários criar e manter bancos de dados, facilitando a definição, a construção, a manipulação, o compartilhamento, a proteção e a manutenção das bases.

Esse conjunto de programas é denominado

- A) dicionário de dados.
- B) catálogo de metadados.
- C) sistema de banco de dados.
- D) sistema gerenciador de banco de dados.
- E) linguagem de consulta estruturada.
- Gabarito: D
- Comentário: O SGBD é a coleção de programas que permite criar e manter bancos de dados, facilitando definição, construção, manipulação, compartilhamento, proteção e manutenção. O sistema de banco de dados é mais amplo (BD + SGBD + aplicações), por isso não é a resposta (C); o catálogo guarda os metadados (B); o dicionário de dados não é o software gerenciador (A); e SQL é a linguagem usada para gerenciar e manipular bancos relacionais, e não um conjunto de programas (E).

## M014 · difícil · CEBRASPE · Conceitos
Um analista precisa, nesta ordem, (i) criar uma tabela de parcelamentos, (ii) conceder a um colega permissão de consulta sobre ela, (iii) incluir os primeiros registros e (iv) confirmar a transação. Os grupos de comandos SQL a que pertencem essas operações são, respectivamente,

- A) DDL, DML, DCL e DTL.
- B) DDL, DCL, DML e DTL.
- C) DML, DCL, DDL e DTL.
- D) DDL, DCL, DTL e DML.
- E) DCL, DDL, DML e DTL.
- Gabarito: B
- Comentário: Criar a tabela (CREATE) é DDL, que define a estrutura; conceder permissão (GRANT) é DCL; incluir registros (INSERT) é DML; e confirmar a transação (COMMIT) é DTL, também chamada TCL. As demais sequências trocam a posição de algum grupo, como a concessão de permissão em DML (A) ou a inclusão de dados em DDL (C).

## M015 · médio · FGV · Diferenças (características da abordagem de BD)
Assinale a afirmativa **incorreta** acerca das características que distinguem a abordagem de banco de dados do processamento tradicional de arquivos.

- A) O repositório é definido uma única vez e compartilhado por vários usuários e aplicações.
- B) O suporte de múltiplas visões permite a cada usuário ver o banco conforme suas necessidades.
- C) O isolamento entre programas e dados permite alterar a estrutura sem afetar o código.
- D) Os metadados ficam no catálogo do SGBD, e não embutidos nos programas de aplicação.
- E) O processamento multiusuário dispensa controle de concorrência, pois cada usuário tem cópia própria.
- Gabarito: E
- Comentário: O compartilhamento de dados e o processamento de transação multiusuário pressupõem vários usuários acessando o mesmo banco ao mesmo tempo, com mecanismos de controle de concorrência; não há cópia própria para cada usuário. As demais afirmativas reproduzem corretamente o repositório único compartilhado (A), as múltiplas visões (B), a abstração de dados (C) e a autodescrição (D).
