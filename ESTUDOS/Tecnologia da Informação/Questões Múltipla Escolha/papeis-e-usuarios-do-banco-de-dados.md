# Questões de múltipla escolha — Papéis e Usuários do Banco de Dados
<!-- cobertura
Papéis (roles) = ef970a6e13
DBA × AD = 5579d02855
Outros atores do ambiente de banco de dados = 588564f94f
Pegadinhas = ae885bdd2b
Referência = de39c6cbce
-->

## M001 · médio · CEBRASPE · Papéis (roles)
Acerca dos papéis no ambiente de banco de dados, assinale a opção correta.

- A) Papel (role) é o nome atribuído a cada usuário individual, não podendo ser compartilhado entre usuários.
- B) O papel substitui a concessão de privilégios, razão pela qual dispensa o uso do comando GRANT.
- C) As funções de DBA e de AD devem ser exercidas por uma mesma pessoa, sob pena de conflito de atribuições.
- D) Os papéis de gerenciamento dos dados, como os de DBA e de AD, podem ser exercidos por uma ou mais pessoas.
- E) Papel (role) é a visão que oculta do usuário as colunas que ele não está autorizado a consultar.
- Gabarito: D
- Comentário: Os papéis de gerenciamento dos dados, entre eles o DBA e o AD, são funções que podem ser executadas por uma ou mais pessoas. O papel (role) é um conjunto de permissões e privilégios atribuível a vários usuários (A e E), e os privilégios lhe são concedidos com GRANT (B); não há exigência de que DBA e AD sejam a mesma pessoa (C).

## M002 · médio · FGV · Papéis (roles)
A Secretaria de Fazenda do Estado Sigma tem quarenta auditores que precisam exatamente dos mesmos privilégios de consulta sobre as tabelas do sistema de fiscalização. Para facilitar a gestão desse acesso, o DBA decidiu não conceder cada privilégio a cada auditor individualmente.

Assinale a opção que descreve a solução adequada.

- A) Criar uma visão para cada auditor, com as colunas permitidas, e revogar os privilégios sobre as tabelas.
- B) Criar um papel com CREATE ROLE, conceder-lhe os privilégios com GRANT e atribuí-lo aos auditores.
- C) Criar um índice para cada auditor, com GRANT, de modo que as consultas fiquem restritas às suas linhas.
- D) Criar um usuário único compartilhado pelos auditores e conceder-lhe os privilégios com REVOKE.
- E) Criar um esquema externo com DROP ROLE e atribuir a cada auditor os privilégios que lhe faltarem.
- Gabarito: B
- Comentário: O papel (role) facilita a gestão de acesso: cria-se o papel (CREATE ROLE), concedem-se a ele os privilégios (GRANT) e atribui-se o papel aos usuários. Criar uma visão por auditor mantém a gestão individual que se quer evitar (A); índice serve ao desempenho das consultas, e não ao controle de acesso (C); REVOKE retira permissões (D); e DROP ROLE exclui papel, em vez de criá-lo (E).

## M003 · fácil · FGV · DBA × AD
Considere as seguintes atribuições relativas à gestão de dados em uma organização:

I. criar índices para melhorar o desempenho das consultas;

II. criar e manter o dicionário de dados;

III. realizar o backup do banco de dados;

IV. definir as regras de negócio e zelar pela qualidade da informação.

São atribuições típicas do administrador de dados (AD) as indicadas em

- A) I e II, apenas.
- B) I e III, apenas.
- C) II e IV, apenas.
- D) III e IV, apenas.
- E) II, III e IV, apenas.
- Gabarito: C
- Comentário: O AD cuida do nível conceitual: modelagem, criação e manutenção do dicionário de dados, regras de negócio e qualidade da informação (II e IV). Criar índices para o desempenho das consultas e fazer backup (I e III) são atribuições técnicas do DBA.

## M004 · fácil · CEBRASPE · DBA × AD
Assinale a opção que apresenta atribuição típica do administrador de banco de dados (DBA).

- A) definir as regras de negócio que orientam o uso dos dados da organização
- B) criar e manter o dicionário de dados corporativo da organização
- C) zelar pela qualidade da informação no nível conceitual do negócio
- D) modelar o significado dos dados, sua lógica e sua organização
- E) instalar e configurar o SGBD e monitorar o seu desempenho
- Gabarito: E
- Comentário: O DBA cuida da parte técnica: instala, configura, atualiza e dá manutenção ao SGBD, monitora o desempenho, faz backup, controla o acesso, cria índices e faz o fine-tuning. Regras de negócio (A), dicionário de dados (B), qualidade da informação (C) e modelagem do significado dos dados (D) são atribuições do AD.

## M005 · médio · CEBRASPE · DBA × AD
No que se refere aos níveis em que atuam o administrador de banco de dados (DBA) e o administrador de dados (AD), assinale a opção correta.

- A) O DBA atua nos níveis físico e lógico, e o AD, no nível conceitual, ligado ao negócio.
- B) O DBA atua apenas no nível físico, e o AD, nos níveis lógico e conceitual.
- C) O DBA atua no nível conceitual, e o AD, nos níveis físico e lógico.
- D) O DBA e o AD atuam exclusivamente no nível conceitual, estratégico e gerencial.
- E) O AD atua no nível físico, cuidando do armazenamento dos dados em disco.
- Gabarito: A
- Comentário: O DBA atua no nível físico (armazenamento no disco) e no lógico (organização e estruturação no banco); o AD, no conceitual (estratégico e gerencial, ligado ao negócio). B restringe o DBA ao físico e dá o lógico ao AD; C inverte os papéis; D e E atribuem os níveis de modo indevido.

## M006 · difícil · FGV · DBA × AD
Na Secretaria de Fazenda do Município Alfa, decidiu-se que o CPF passaria a ser o identificador único do contribuinte em todos os sistemas e que o endereço eletrônico seria dado de preenchimento obrigatório, para melhorar a qualidade das informações cadastrais. Em seguida, para que as consultas por CPF ficassem mais rápidas, foi criado um índice sobre essa coluna e ajustada a configuração do SGBD.

A definição da política sobre os dados e a criação do índice cabem, respectivamente, ao

- A) DBA e ao AD, porque a política sobre os dados é decisão técnica, e o índice, decisão de negócio.
- B) AD e ao projetista de BD, porque a criação de índices integra a escolha das estruturas de dados.
- C) DBA e ao DBA, porque ambas as tarefas envolvem o controle de acesso ao banco de dados.
- D) AD e ao DBA, porque o AD define as políticas, e o DBA dá o suporte técnico para implementá-las.
- E) AD e ao AD, porque a criação de índices integra a modelagem conceitual dos dados.
- Gabarito: D
- Comentário: O AD toma as decisões estratégicas e define as políticas sobre os dados da organização (regras de negócio, qualidade da informação); o DBA dá o suporte técnico para implementá-las, o que inclui criar índices para o desempenho das consultas e fazer o fine-tuning do SGBD. A inverte a natureza das tarefas; a criação de índices é atribuição do DBA, e não do projetista (B) nem do AD (E); e nenhuma das tarefas descritas é controle de acesso (C).

## M007 · fácil · CEBRASPE · Outros atores do ambiente de banco de dados
No ambiente de banco de dados, as pessoas que projetam e implementam o próprio SGBD, desenvolvem ferramentas e operam e mantêm o ambiente são denominadas

- A) usuários finais sofisticados.
- B) trabalhadores dos bastidores.
- C) projetistas de banco de dados.
- D) administradores de dados.
- E) usuários isolados.
- Gabarito: B
- Comentário: Os trabalhadores dos bastidores projetam e implementam o próprio SGBD, desenvolvem ferramentas e operam e mantêm o ambiente. Usuários sofisticados montam consultas complexas (A); projetistas de BD identificam os dados a armazenar e escolhem as estruturas para representá-los (C); o AD cuida do nível conceitual dos dados (D); e usuários isolados mantêm bancos pessoais com pacotes prontos (E).

## M008 · médio · FGV · Outros atores do ambiente de banco de dados
Relacione cada categoria de usuário final à respectiva descrição.

1. Usuário casual

2. Usuário iniciante (paramétrico)

3. Usuário sofisticado

4. Usuário isolado (autônomo)

( ) Utiliza transações prontas e repetitivas, como o operador de caixa de um banco.

( ) Mantém banco de dados pessoal, com o auxílio de pacotes prontos.

( ) Acessa o banco ocasionalmente, com consultas variadas.

( ) Conhece o SGBD e elabora consultas complexas, como engenheiros e analistas.

Assinale a opção que apresenta a sequência correta, de cima para baixo.

- A) 2 – 1 – 4 – 3.
- B) 3 – 4 – 1 – 2.
- C) 2 – 4 – 3 – 1.
- D) 1 – 4 – 2 – 3.
- E) 2 – 4 – 1 – 3.
- Gabarito: E
- Comentário: Transações prontas e repetitivas caracterizam o usuário iniciante ou paramétrico (2); o banco pessoal com pacotes prontos, o usuário isolado ou autônomo (4); o acesso ocasional com consultas variadas, o usuário casual (1); e as consultas complexas de quem conhece o SGBD, o usuário sofisticado (3). A sequência é 2 – 4 – 1 – 3.

## M009 · difícil · CEBRASPE · Outros atores do ambiente de banco de dados
A respeito dos atores do ambiente de banco de dados, assinale a opção correta.

- A) Analistas de sistemas e programadores de aplicações definem requisitos e implementam as transações programadas.
- B) Usuários finais paramétricos dispensam transações prontas e elaboram consultas complexas e variadas.
- C) Projetistas de banco de dados limitam-se a operar e manter o ambiente, sem escolher estruturas de dados.
- D) Trabalhadores dos bastidores são os usuários que acessam o banco ocasionalmente, com consultas variadas.
- E) Usuários isolados acessam o banco corporativo por meio de transações prontas, repetitivas e predefinidas.
- Gabarito: A
- Comentário: Analistas de sistemas e programadores de aplicações definem os requisitos e implementam as transações programadas. Usuários paramétricos usam transações prontas e repetitivas, em vez de dispensá-las (B); usuários isolados mantêm bancos pessoais com pacotes prontos, e não operam o banco corporativo por transações predefinidas (E); projetistas identificam os dados e escolhem as estruturas para representá-los (C); e o acesso ocasional com consultas variadas é do usuário casual (D).

## M010 · médio · FGV · Outros atores do ambiente de banco de dados
Analise as afirmativas a seguir sobre os atores do ambiente de banco de dados.

I. Os projetistas de banco de dados identificam os dados a serem armazenados e escolhem as estruturas apropriadas para representá-los.

II. Os usuários finais sofisticados utilizam exclusivamente transações prontas e repetitivas, como as de reserva de passagens.

III. Os usuários isolados, também chamados autônomos, mantêm bancos de dados pessoais com o auxílio de pacotes prontos.

Está correto o que se afirma em

- A) I, apenas.
- B) II, apenas.
- C) I e III, apenas.
- D) II e III, apenas.
- E) I, II e III.
- Gabarito: C
- Comentário: I está correta: é o papel dos projetistas de BD. III está correta: usuários isolados (autônomos) mantêm bancos pessoais com pacotes prontos. II está errada: transações prontas e repetitivas, como as de reservas, são próprias dos usuários iniciantes (paramétricos); os sofisticados conhecem o SGBD e montam consultas complexas.
