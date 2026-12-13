# Questões turbo — Conceitos Básicos de Banco de Dados
<!-- cobertura
Conceitos = 2b761f9c45
Sistema de Banco de Dados (SBD) = 2bf18c6555
Características dos BD = fa05442cef
Pegadinhas = 12455de92f
Referência = de39c6cbce
-->

## Q001 · fácil · Conceitos
Um arquivo digital em que foram reunidos, sem nenhum critério, números de telefone, receitas culinárias e placas de veículos constitui banco de dados, pois todo conjunto de dados armazenado em meio eletrônico recebe essa denominação.
- Gabarito: ERRADO
- Comentário: Banco de dados é coleção logicamente coerente de dados inter-relacionados, com significado, que representa um aspecto do mundo real e é projetada para finalidade e usuários específicos. Um amontoado aleatório de dados não se enquadra no conceito, ainda que esteja em meio eletrônico.

## Q002 · médio · Conceitos
O conjunto de dados inter-relacionados que retrata um recorte da realidade, o chamado universo de discurso, mantido com coerência lógica e concebido para atender a propósito e a público determinados, enquadra-se no conceito de banco de dados.
- Gabarito: CERTO
- Comentário: É a definição clássica de banco de dados com outras palavras: o aspecto do mundo real representado é o minimundo (ou universo de discurso), e o banco é projetado para uma finalidade e para usuários específicos.

## Q003 · médio · Conceitos
Em uma secretaria de fazenda, a relação bruta das notas fiscais emitidas em um mês, ainda sem nenhum agrupamento, constitui informação, ao passo que o relatório que totaliza o imposto devido por contribuinte, elaborado a partir dessa relação, constitui dado.
- Gabarito: ERRADO
- Comentário: Os conceitos estão invertidos. Dados são fatos registrados, elementos brutos com significado implícito (a relação de notas); informação é o conjunto de dados organizados e combinados de maneira útil, que faz sentido e gera conhecimento (o relatório consolidado).

## Q004 · médio · Conceitos
O banco de dados corresponde à coleção de programas que permite aos usuários criar e manter dados, ao passo que o SGBD é a coleção de dados inter-relacionados por esses programas gerenciada.
- Gabarito: ERRADO
- Comentário: Os papéis estão trocados. O SGBD é a coleção de programas (o software) que permite criar e manter bancos de dados; o banco de dados é a coleção logicamente coerente de dados que ele gerencia.

## Q005 · fácil · Conceitos
Além de permitir a criação e a manutenção de bancos de dados, o SGBD facilita a definição, a construção, a manipulação e o compartilhamento desses bancos, bem como a sua proteção.
- Gabarito: CERTO
- Comentário: O SGBD é a coleção de programas que permite criar e manter bancos de dados, facilitando sua definição, construção, manipulação, compartilhamento, proteção e manutenção.

## Q006 · médio · Conceitos
A documentação de um projeto de banco de dados restringe-se à descrição das tabelas, não abrangendo as regras de negócio nem as decisões de segurança, de acesso e de integridade, que ficam a cargo exclusivo do código das aplicações.
- Gabarito: ERRADO
- Comentário: A documentação é o registro organizado das decisões, estruturas e regras do projeto: inclui o modelo de dados (conceitual, lógico e físico), a descrição das tabelas, as regras de negócio, as decisões de segurança, acesso e integridade e os padrões e convenções, entre outros.

## Q007 · fácil · Conceitos
No desenvolvimento de um banco de dados, a prototipação consiste na elaboração de uma versão preliminar, destinada a testar ideias, validá-las e colher o retorno dos interessados.
- Gabarito: CERTO
- Comentário: Prototipação é a criação de uma versão inicial para testar ideias, validar e obter feedback.

## Q008 · fácil · Conceitos
Os comandos CREATE, ALTER e DROP, por atuarem sobre a estrutura do banco de dados, integram a linguagem de manipulação de dados (DML) da SQL.
- Gabarito: ERRADO
- Comentário: Comandos que criam e alteram a estrutura pertencem à DDL (linguagem de definição de dados). A DML reúne INSERT, UPDATE, DELETE e SELECT, que atuam sobre o conteúdo das tabelas.

## Q009 · médio · Conceitos
Em determinada repartição, o administrador do banco retirou de um servidor a permissão de consultar a tabela de contribuintes. O comando SQL adequado a essa tarefa pertence ao mesmo grupo do comando empregado para conceder permissões, a DCL.
- Gabarito: CERTO
- Comentário: Retirar permissão é tarefa do REVOKE; concedê-la, do GRANT. Ambos integram a DCL (linguagem de controle de dados).

## Q010 · médio · Conceitos
COMMIT e ROLLBACK classificam-se como comandos de DML, pois ambos produzem efeitos sobre o conteúdo das tabelas.
- Gabarito: ERRADO
- Comentário: COMMIT e ROLLBACK confirmam ou desfazem transações e formam o grupo DTL/TCL (controle de transações). A DML é composta de INSERT, UPDATE, DELETE e SELECT.

## Q011 · difícil · Conceitos
O comando SELECT, empregado para consultar dados, é por vezes tratado em grupo próprio, denominado DQL, embora seja usualmente enquadrado na DML, ao lado de INSERT, UPDATE e DELETE.
- Gabarito: CERTO
- Comentário: A DML abrange inclusão, alteração, exclusão e consulta de dados (INSERT, UPDATE, DELETE e SELECT), mas há quem separe o SELECT em um grupo próprio, a DQL (linguagem de consulta).

## Q012 · difícil · Conceitos
No acrônimo CRUD, que sintetiza as operações básicas sobre os dados, a letra C refere-se à criação de tabelas, operação executada em SQL pelo comando CREATE.
- Gabarito: ERRADO
- Comentário: No CRUD, C (Create) é a inserção de dados, feita pelo INSERT. O CREATE cria estruturas (é comando de DDL), e não registros. As demais letras: R = consulta (SELECT), U = modificação (UPDATE), D = remoção (DELETE).

## Q013 · fácil · Conceitos
Firebird, DB2 e SQL Server são exemplos de sistemas gerenciadores de bancos de dados relacionais.
- Gabarito: CERTO
- Comentário: Entre os SGBDs mais conhecidos, todos relacionais, estão SQL Server, Oracle, DB2, MySQL, PostgreSQL e Firebird.

## Q014 · médio · Sistema de Banco de Dados (SBD)
Para que se configure um sistema de banco de dados, é indispensável a presença conjunta do banco de dados, do SGBD e de programas de aplicação, de modo que a ausência de aplicações descaracteriza o sistema.
- Gabarito: ERRADO
- Comentário: SBD = BD + SGBD + aplicações, mas as aplicações não são obrigatórias. O banco de dados e o SGBD bastam para formar o sistema de banco de dados.

## Q015 · médio · Componentes
Os metadados, que descrevem a estrutura das tabelas, os relacionamentos, os tipos de dados e as chaves, são guardados no catálogo do SGBD e não se confundem com o banco de dados armazenado, no qual residem os dados reais.
- Gabarito: CERTO
- Comentário: Entre os componentes do sistema de banco de dados, os metadados são as definições do banco, guardadas no catálogo; o BD armazenado é onde ficam os dados reais do sistema.

## Q016 · difícil · Componentes
No sistema de banco de dados, o banco de dados armazenado, onde ficam os dados reais, integra o software do SGBD, ao lado do processador de consultas/programas.
- Gabarito: ERRADO
- Comentário: O software do SGBD divide-se em processador de consultas/programas e acesso a dados armazenados. O BD armazenado é componente distinto do sistema, assim como os metadados, os usuários e as aplicações.

## Q017 · fácil · Componentes
Um sistema interno de emissão de certidões, usado pelos servidores de um órgão para consultar a situação fiscal dos contribuintes, corresponde, entre os componentes de um sistema de banco de dados, à camada de aplicações e consultas.
- Gabarito: CERTO
- Comentário: A camada de aplicações e consultas é a usada diretamente pelo usuário: um sistema, um software interno, uma interface de comandos SQL.

## Q018 · médio · Abordagem esparsa × abordagem de BD
Em um órgão, os setores de cadastro e de arrecadação mantêm, cada qual, arquivo próprio com o endereço dos contribuintes; após uma mudança de endereço registrada apenas no cadastro, os dois arquivos passam a divergir. A situação ilustra o problema típico do processamento tradicional de arquivos, que a abordagem de banco de dados procura minimizar com um repositório único e compartilhado.
- Gabarito: CERTO
- Comentário: Na abordagem esparsa, cada aplicação mantém seus próprios arquivos, o que gera redundância e inconsistência. Na abordagem de banco de dados, há um repositório único, definido uma vez e compartilhado por vários usuários e aplicações.

## Q019 · médio · Vantagens
Mesmo na abordagem de banco de dados, admite-se a duplicação proposital de dados, por exemplo para ganho de desempenho, razão pela qual se diz que a redundância é controlada, e não eliminada.
- Gabarito: CERTO
- Comentário: A redução da redundância é vantagem do banco de dados, mas se trata de redundância controlada: às vezes se duplica um dado de propósito, por desempenho.

## Q020 · difícil · Vantagens
Na abordagem de banco de dados, a centralização dos dados inviabiliza a conciliação de requisitos conflitantes dos usuários, que só se torna possível quando cada setor mantém seus próprios arquivos.
- Gabarito: ERRADO
- Comentário: A conciliação de conflitos, isto é, o equilíbrio entre requisitos conflitantes dos usuários, é justamente uma das vantagens da abordagem de banco de dados, ao lado do compartilhamento, da padronização e da garantia de integridade.

## Q021 · médio · Diferenças (características da abordagem de BD)
Ao migrar um sistema legado baseado em arquivos para um SGBD, a equipe constatou que a estrutura dos registros, antes declarada no código de cada programa, passou a ser armazenada no catálogo do sistema. Essa mudança evidencia a natureza de autodescrição da abordagem de banco de dados.
- Gabarito: CERTO
- Comentário: Pela autodescrição, os metadados ficam no catálogo do SGBD, e não embutidos nos programas, como ocorria no processamento tradicional de arquivos.

## Q022 · difícil · Diferenças (características da abordagem de BD)
A característica da abordagem de banco de dados que permite modificar a estrutura dos dados sem afetar o código dos programas que os utilizam é o suporte de múltiplas visões.
- Gabarito: ERRADO
- Comentário: Modificar a estrutura sem afetar o código decorre do isolamento entre programas e dados e da abstração de dados (independência programa-dados). O suporte de múltiplas visões permite que cada usuário veja o banco adequado às suas necessidades.

## Q023 · fácil · Diferenças (características da abordagem de BD)
No banco de dados de uma secretaria de fazenda, o setor de fiscalização enxerga apenas os dados das autuações, e o de atendimento, somente os dados cadastrais. Esse arranjo ilustra o suporte de múltiplas visões dos dados.
- Gabarito: CERTO
- Comentário: O suporte de múltiplas visões faz com que cada usuário veja o banco de dados de forma adequada às suas necessidades.

## Q024 · médio · Diferenças (características da abordagem de BD)
Na abordagem de banco de dados, o compartilhamento de dados entre vários usuários simultâneos dispensa mecanismos de controle de concorrência, uma vez que cada usuário dispõe de visão própria do banco.
- Gabarito: ERRADO
- Comentário: O compartilhamento de dados e o processamento de transação multiusuário exigem mecanismos de controle de concorrência, justamente porque vários usuários acessam os dados ao mesmo tempo. A existência de visões próprias não afasta essa necessidade.

## Q025 · médio · Vantagens
Entre as vantagens da abordagem de banco de dados incluem-se a padronização dos dados, a melhoria da segurança e o suporte a transações, as quais devem ser atômicas, confidenciais, isoladas e duráveis.
- Gabarito: ERRADO
- Comentário: As propriedades das transações são atomicidade, consistência, isolamento e durabilidade (ACID). Confidencialidade é conceito de segurança da informação e não integra o acrônimo. As demais vantagens citadas estão corretas.
