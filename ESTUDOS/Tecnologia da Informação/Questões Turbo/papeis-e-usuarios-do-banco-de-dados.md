# Questões turbo — Papéis e Usuários do Banco de Dados
<!-- cobertura
Papéis (roles) = ef970a6e13
DBA × AD = 5579d02855
Outros atores do ambiente de banco de dados = 588564f94f
Pegadinhas = ae885bdd2b
Referência = de39c6cbce
-->

## Q001 · médio · Papéis (roles)
Em uma secretaria de fazenda, cinquenta auditores precisam dos mesmos privilégios de consulta. Em vez de conceder cada privilégio a cada servidor, o administrador do banco criou um papel, concedeu-lhe os privilégios e o atribuiu aos auditores. Esse procedimento simplifica a gestão de acessos e pode ser realizado em SQL com os comandos CREATE ROLE e GRANT.
- Gabarito: CERTO
- Comentário: Papel (role) é um conjunto de permissões e privilégios que facilita a gestão de acesso: cria-se o papel, concedem-se a ele os privilégios e atribui-se o papel aos usuários (CREATE ROLE e GRANT).

## Q002 · fácil · Papéis (roles)
Cada papel (role) pode ser atribuído a um único usuário, razão pela qual a criação de papéis não reduz o trabalho de gestão de acessos em órgãos com muitos servidores.
- Gabarito: ERRADO
- Comentário: O papel é um conjunto de privilégios atribuível a vários usuários. É exatamente isso que facilita a gestão: em vez de conceder cada privilégio a cada pessoa, concede-se o papel.

## Q003 · médio · Papéis (roles)
As funções de gerenciamento dos dados, como as de administrador de banco de dados (DBA) e de administrador de dados (AD), podem ser desempenhadas por uma ou por várias pessoas.
- Gabarito: CERTO
- Comentário: Fala-se também em papéis de gerenciamento dos dados, funções que podem ser executadas por uma ou mais pessoas, entre elas o DBA e o AD.

## Q004 · fácil · DBA × AD
Ao perceber lentidão nas consultas ao cadastro de contribuintes, o profissional responsável criou índices e ajustou finamente os parâmetros do SGBD (fine-tuning). Essas tarefas são próprias do administrador de banco de dados (DBA).
- Gabarito: CERTO
- Comentário: O DBA cuida da parte técnica: cria índices para o desempenho das consultas, faz o fine-tuning, monitora o desempenho, faz backup e controla o acesso, entre outras atribuições.

## Q005 · médio · DBA × AD
Em uma autarquia, a profissional encarregada de definir o significado de cada dado do órgão, de zelar pela qualidade da informação e de manter o dicionário de dados exerce o papel de DBA, uma vez que essas tarefas recaem sobre o banco em produção.
- Gabarito: ERRADO
- Comentário: Significado dos dados, qualidade da informação e criação e manutenção do dicionário de dados são atribuições do administrador de dados (AD), que atua no nível conceitual, ligado ao negócio. O DBA cuida da parte técnica.

## Q006 · médio · DBA × AD
O administrador de dados atua predominantemente no nível conceitual, de caráter estratégico e gerencial, ligado ao negócio, ao passo que o DBA atua nos níveis físico e lógico do banco de dados.
- Gabarito: CERTO
- Comentário: O AD trabalha no nível conceitual (estratégico e gerencial). O DBA atua no físico (armazenamento em disco) e no lógico (organização e estruturação no banco), e não apenas no físico.

## Q007 · difícil · DBA × AD
Na divisão de responsabilidades sobre os dados da organização, cabe ao DBA tomar as decisões estratégicas e fixar as políticas sobre os dados, enquanto ao administrador de dados incumbe prestar o suporte técnico necessário à implementação dessas políticas.
- Gabarito: ERRADO
- Comentário: As funções estão invertidas: o AD toma as decisões estratégicas e define as políticas sobre os dados da organização; o DBA dá o suporte técnico para implementá-las.

## Q008 · médio · DBA × AD
Entre as atribuições do DBA incluem-se instalar, configurar e atualizar o SGBD, realizar backups e controlar o acesso ao banco, ao passo que a modelagem dos dados e a definição das regras de negócio cabem ao administrador de dados.
- Gabarito: CERTO
- Comentário: Instalação, configuração, atualização, manutenção, backup e controle de acesso são tarefas técnicas do DBA; modelagem, dicionário de dados, regras de negócio e qualidade da informação são tarefas do AD.

## Q009 · fácil · Outros atores do ambiente de banco de dados
O caixa de uma agência bancária que, ao longo do dia, executa repetidamente transações pré-programadas de saque e de depósito enquadra-se como usuário final paramétrico.
- Gabarito: CERTO
- Comentário: Os usuários finais iniciantes, ou paramétricos, usam transações prontas e repetitivas, como as do caixa de banco e as de reservas.

## Q010 · médio · Outros atores do ambiente de banco de dados
Os usuários finais casuais caracterizam-se por acessar o banco de dados diariamente, sempre por meio das mesmas transações padronizadas.
- Gabarito: ERRADO
- Comentário: Os usuários casuais acessam o banco ocasionalmente, com consultas variadas. O uso diário de transações prontas e repetitivas caracteriza o usuário paramétrico.

## Q011 · médio · Outros atores do ambiente de banco de dados
Um engenheiro que conhece a fundo os recursos do SGBD e elabora, por conta própria, consultas complexas para atender a requisitos específicos classifica-se como usuário final sofisticado.
- Gabarito: CERTO
- Comentário: Usuários sofisticados, como engenheiros e analistas, conhecem o SGBD e montam consultas complexas, sem depender de transações prontas.

## Q012 · fácil · Outros atores do ambiente de banco de dados
O profissional autônomo que mantém, em seu computador pessoal, um banco de dados próprio, gerenciado por um pacote de software pronto, classifica-se como usuário isolado.
- Gabarito: CERTO
- Comentário: Usuários isolados (autônomos) mantêm bancos pessoais com pacotes prontos.

## Q013 · difícil · Outros atores do ambiente de banco de dados
Cabe aos projetistas de banco de dados definir os requisitos dos usuários finais e implementar as transações programadas que estes utilizarão no dia a dia.
- Gabarito: ERRADO
- Comentário: Definir requisitos e implementar as transações programadas é papel dos analistas de sistemas e dos programadores de aplicações. Os projetistas identificam os dados a armazenar e escolhem as estruturas para representá-los.

## Q014 · difícil · Outros atores do ambiente de banco de dados
Os profissionais que projetam e implementam o próprio SGBD e desenvolvem as ferramentas que o acompanham, por lidarem com o sistema em seu nível mais técnico, classificam-se como usuários finais sofisticados.
- Gabarito: ERRADO
- Comentário: Quem projeta e implementa o próprio SGBD, desenvolve ferramentas e opera e mantém o ambiente são os trabalhadores dos bastidores. Usuários sofisticados apenas usam o SGBD, montando consultas complexas.
