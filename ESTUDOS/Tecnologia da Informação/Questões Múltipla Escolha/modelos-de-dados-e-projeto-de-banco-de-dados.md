# Questões de múltipla escolha — Projeto de Banco de Dados e Modelos de Dados
<!-- cobertura
Etapas do projeto = e9451e4581
Modelos = 916ee7bf42
Pegadinhas = 49732925ea
Referência = d1ac699c2b
-->

## M001 · fácil · CEBRASPE · Etapas do projeto
Assinale a opção que apresenta, na ordem usual, as etapas do projeto de banco de dados.

- A) projeto conceitual, levantamento de requisitos, projeto físico e projeto lógico
- B) levantamento de requisitos, projeto lógico, projeto conceitual e projeto físico
- C) projeto lógico, projeto conceitual, projeto físico e levantamento de requisitos
- D) levantamento de requisitos, projeto conceitual, projeto lógico e projeto físico
- E) levantamento de requisitos, projeto físico, projeto lógico e projeto conceitual
- Gabarito: D
- Comentário: O projeto começa pelo levantamento e pela análise de requisitos e segue pelos projetos conceitual, lógico (mapeamento para o modelo de dados do SGBD) e físico, do modelo mais abstrato ao mais concreto. As demais sequências invertem alguma etapa, como o lógico antes do conceitual (B) ou o físico antes do lógico (A e E).

## M002 · médio · FGV · Modelos
Uma equipe encarregada do novo sistema de controle do IPVA do Estado Lambda produziu três artefatos:

I. diagrama com as entidades Veículo e Proprietário e o relacionamento entre elas, usado nas reuniões com os gestores da área;

II. descrição das tabelas, com suas chaves primárias e estrangeiras, sem referência a nenhum produto específico;

III. definição dos tipos de dados, dos índices, da compressão e da criptografia a serem usados no PostgreSQL.

Os artefatos I, II e III correspondem, respectivamente, aos modelos

- A) lógico, conceitual e físico.
- B) conceitual, lógico e físico.
- C) conceitual, físico e lógico.
- D) físico, lógico e conceitual.
- E) lógico, físico e conceitual.
- Gabarito: B
- Comentário: O diagrama de entidades e relacionamentos, que conecta a equipe e o cliente, é o modelo conceitual (I); a tradução técnica em tabelas com chaves, independente de tecnologia específica, é o modelo lógico relacional (II); e a definição de tipos de dados, índices, compressão e criptografia para um SGBD determinado é o modelo físico (III).

## M003 · médio · CEBRASPE · Modelos
Acerca da dependência dos modelos de dados em relação à tecnologia, assinale a opção correta.

- A) O modelo conceitual depende do tipo genérico de banco, mas independe do SGBD específico.
- B) O modelo lógico depende do SGBD específico escolhido, como PostgreSQL ou SQL Server.
- C) O modelo físico é independente de tecnologia, pois apenas descreve o que importa ao negócio.
- D) O modelo lógico é independente do tipo de banco, seja ele relacional, hierárquico ou em rede.
- E) O modelo lógico depende do tipo genérico de banco, mas independe do SGBD específico.
- Gabarito: E
- Comentário: O modelo lógico depende só do tipo genérico de modelo (relacional, hierárquico, rede, orientado a objetos) e é independente de tecnologia específica. O conceitual é independente do SGBD e do tipo de modelo lógico (A); a dependência do SGBD específico é do modelo físico (B e C); e D nega a dependência do lógico em relação ao tipo genérico.

## M004 · fácil · FGV · Modelo conceitual
No diagrama entidade-relacionamento de um sistema de fiscalização, Contribuinte e Auto de Infração representam o que está sendo guardado; CPF e data de lavratura representam características desses elementos; e a lavratura de um auto contra um contribuinte representa a conexão entre eles.

Esses elementos correspondem, respectivamente, a

- A) entidades, atributos e relacionamento.
- B) atributos, entidades e relacionamento.
- C) entidades, relacionamentos e atributo.
- D) tabelas, colunas e chave estrangeira.
- E) relacionamentos, atributos e entidade.
- Gabarito: A
- Comentário: No DER, entidades representam o que está sendo guardado, atributos são suas características e relacionamentos são as conexões entre as entidades. B, C e E trocam os conceitos; tabelas, colunas e chaves estrangeiras (D) pertencem ao modelo lógico relacional, e não ao diagrama do modelo conceitual.

## M005 · médio · CEBRASPE · Modelo conceitual
A respeito do modelo conceitual e do diagrama entidade-relacionamento (DER), assinale a opção correta.

- A) O DER é usado no modelo físico, para indicar os tipos de dados e os índices de cada tabela.
- B) O modelo conceitual depende do SGBD escolhido, motivo pelo qual só é elaborado após a escolha do produto.
- C) O DER, ligado ao modelo proposto por Peter Chen em 1976, aproxima a equipe de desenvolvimento e o cliente.
- D) O modelo conceitual é a última etapa da modelagem, elaborada quando o banco já está pronto para ser criado.
- E) O DER representa as tabelas e as chaves estrangeiras de um banco relacional específico.
- Gabarito: C
- Comentário: O DER é um mapa visual abstrato do modelo entidade-relacionamento (Peter Chen, 1976), útil para conectar a equipe de desenvolvimento e o cliente. Tipos de dados e índices são do modelo físico (A); o modelo conceitual é independente do SGBD (B) e é a primeira etapa da modelagem, o "rascunho" (D); e tabelas e chaves estrangeiras são do modelo lógico (E).

## M006 · difícil · FGV · Modelo lógico
Analise as afirmativas a seguir sobre o modelo lógico.

I. É nele que se tratam os relacionamentos, que, no modelo relacional, são representados por chaves estrangeiras.

II. É nele que se faz o mapeamento dos atributos compostos, multivalorados e derivados do modelo conceitual, bem como a normalização.

III. Atributos compostos, multivalorados e derivados são colunas próprias do modelo lógico, sem correspondência no modelo entidade-relacionamento.

Está correto o que se afirma em

- A) I, apenas.
- B) II, apenas.
- C) I e II, apenas.
- D) I e III, apenas.
- E) II e III, apenas.
- Gabarito: C
- Comentário: I e II estão corretas: o modelo lógico trata os relacionamentos (por chaves estrangeiras, no relacional), o mapeamento dos atributos compostos, multivalorados e derivados e a normalização. III está errada: esses tipos de atributo são conceitos do modelo ER, e não colunas do modelo lógico; no lógico, eles são mapeados.

## M007 · difícil · CEBRASPE · Modelo lógico
No modelo conceitual de um sistema tributário, a entidade Contribuinte tem os atributos endereço (composto por logradouro, número e CEP), telefones (multivalorado) e idade (derivado da data de nascimento). No mapeamento para o modelo relacional, em regra,

- A) os telefones ocupam uma única coluna com vários valores, e a idade é armazenada em coluna própria.
- B) o endereço vira uma tabela própria, os telefones viram colunas simples, e a idade é armazenada.
- C) o endereço ocupa uma única coluna composta, e os telefones viram uma tabela própria.
- D) o endereço vira colunas simples, os telefones viram uma tabela própria, e a idade não é armazenada.
- E) os três atributos são mantidos como estão, pois os tipos de atributo do ER valem no modelo lógico.
- Gabarito: D
- Comentário: No modelo relacional, o atributo composto vira colunas simples (logradouro, número e CEP), o multivalorado vira uma tabela própria (telefones) e o derivado, em regra, não é armazenado, mas calculado (idade). A e B erram no tratamento dos telefones e da idade; C mantém o composto em coluna única; e E ignora que os tipos de atributo são conceitos do ER, que precisam ser mapeados.

## M008 · médio · FGV · Modelo lógico
Relacione cada tipo genérico de modelo lógico à forma como representa os dados.

1. Relacional

2. Hierárquico

3. Em rede

4. Orientado a objetos

( ) Grafos.

( ) Classes, atributos e herança.

( ) Tabelas com chaves.

( ) Árvores com pais e filhos.

Assinale a opção que apresenta a sequência correta, de cima para baixo.

- A) 2 – 4 – 1 – 3.
- B) 3 – 1 – 4 – 2.
- C) 4 – 3 – 1 – 2.
- D) 3 – 4 – 2 – 1.
- E) 3 – 4 – 1 – 2.
- Gabarito: E
- Comentário: O modelo em rede representa os dados como grafos (3); o orientado a objetos, por classes, atributos e herança (4); o relacional, por tabelas com chaves (1); e o hierárquico, por árvores com pais e filhos (2). A sequência é 3 – 4 – 1 – 2.

## M009 · fácil · CEBRASPE · Modelo físico
Assinale a opção que apresenta apenas definições próprias do modelo físico de dados.

- A) tipos de dados, índices, compressão e criptografia
- B) entidades, atributos, relacionamentos e índices
- C) tipos de dados, entidades, regras de negócio e compressão
- D) relacionamentos, chaves estrangeiras, normalização e entidades
- E) atributos derivados, entidades, criptografia e índices
- Gabarito: A
- Comentário: O modelo físico, dependente da tecnologia escolhida, define tipos de dados, índices, criptografia, compressão, particionamento e demais detalhes de armazenamento. Entidades, atributos e relacionamentos são do modelo conceitual (B, C, D e E); chaves estrangeiras e normalização são tratadas no modelo lógico (D); e regras de negócio dizem respeito ao que importa ao negócio, e não ao armazenamento (C).

## M010 · médio · FGV · Modelos
Os modelos conceitual, lógico e físico recebem também outras denominações.

Assinale a opção que associa corretamente cada modelo a uma dessas denominações.

- A) conceitual: de baixo nível; lógico: representativo; físico: de alto nível.
- B) conceitual: de alto nível; lógico: de implementação; físico: de baixo nível.
- C) conceitual: de implementação; lógico: de alto nível; físico: de baixo nível.
- D) conceitual: de alto nível; lógico: de baixo nível; físico: representativo.
- E) conceitual: representativo; lógico: de alto nível; físico: de implementação.
- Gabarito: B
- Comentário: O modelo conceitual é também chamado de alto nível; o lógico, de implementação ou representativo; e o físico, de baixo nível. As demais alternativas trocam essas denominações entre os modelos.
