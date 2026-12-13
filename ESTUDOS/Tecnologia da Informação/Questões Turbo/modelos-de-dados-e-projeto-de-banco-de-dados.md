# Questões turbo — Projeto de Banco de Dados e Modelos de Dados
<!-- cobertura
Etapas do projeto = e9451e4581
Modelos = 916ee7bf42
Pegadinhas = 49732925ea
Referência = d1ac699c2b
-->

## Q001 · fácil · Etapas do projeto
No projeto de banco de dados, a sequência usual de etapas compreende o levantamento e a análise de requisitos, o projeto conceitual, o projeto lógico e o projeto físico, cada qual produzindo um modelo, do mais abstrato ao mais concreto.
- Gabarito: CERTO
- Comentário: As etapas são requisitos → projeto conceitual → projeto lógico (mapeamento para o modelo de dados do SGBD) → projeto físico, do modelo mais abstrato ao mais concreto.

## Q002 · médio · Etapas do projeto
O projeto lógico antecede o conceitual, pois é necessário conhecer o modelo de dados do SGBD antes de representar abstratamente as necessidades do negócio.
- Gabarito: ERRADO
- Comentário: O projeto conceitual vem primeiro, logo após o levantamento de requisitos. O projeto lógico é o passo seguinte, que mapeia o modelo conceitual para o modelo de dados do SGBD.

## Q003 · fácil · Modelos
O modelo conceitual, de alto nível, funciona como um rascunho do banco de dados e serve de ponte entre a equipe de desenvolvimento e o cliente.
- Gabarito: CERTO
- Comentário: O modelo conceitual é a primeira etapa da modelagem, o "rascunho", que descreve abstratamente o que importa ao negócio e conecta a equipe de desenvolvimento e o cliente.

## Q004 · difícil · Modelos
Os modelos de dados denominados representativos, ou de implementação, correspondem aos modelos lógicos, voltados sobretudo a desenvolvedores e ao DBA.
- Gabarito: CERTO
- Comentário: O modelo lógico também é chamado de implementação ou representativo. O conceitual é o de alto nível, e o físico, o de baixo nível.

## Q005 · médio · Modelos
Definições como tipos de dados, índices, criptografia e compressão pertencem ao modelo lógico, que é independente de tecnologia específica.
- Gabarito: ERRADO
- Comentário: Tipos de dados, índices, criptografia e compressão são definições do modelo físico, dependente da tecnologia escolhida. O lógico é a tradução técnica do conceitual, ainda independente de tecnologia específica.

## Q006 · médio · Modelo conceitual
O DER, representação usual do modelo conceitual, concentra-se em entidades, atributos e relacionamentos; nele, as entidades correspondem às conexões estabelecidas entre os objetos do negócio.
- Gabarito: ERRADO
- Comentário: As entidades representam o que está sendo guardado; os atributos, as características das entidades; e os relacionamentos, as conexões entre as entidades.

## Q007 · fácil · Modelo conceitual
O modelo entidade-relacionamento, cuja representação gráfica usual é o DER, foi proposto por Peter Chen na década de 1970.
- Gabarito: CERTO
- Comentário: O DER é o mapa visual abstrato do modelo entidade-relacionamento, proposto por Peter Chen em 1976.

## Q008 · difícil · Modelo conceitual
Ao elaborar o modelo conceitual de um sistema de arrecadação, a equipe ainda não havia decidido se o banco seria relacional ou orientado a objetos. Essa indefinição impede a conclusão do modelo conceitual, já que ele depende do tipo de modelo lógico a ser adotado.
- Gabarito: ERRADO
- Comentário: O modelo conceitual é independente do SGBD e também do tipo de modelo lógico que será usado. A escolha entre relacional, hierárquico, em rede ou orientado a objetos só importa no projeto lógico.

## Q009 · médio · Modelo lógico
O modelo lógico independe do SGBD específico que será utilizado, mas depende do tipo genérico de banco de dados escolhido, como o relacional ou o hierárquico.
- Gabarito: CERTO
- Comentário: O modelo lógico é independente de tecnologia específica, mas depende do tipo genérico de modelo (relacional, hierárquico, em rede, orientado a objetos).

## Q010 · médio · Modelo lógico
No modelo lógico, a representação dos dados por meio de grafos é característica do tipo hierárquico, ao passo que a estrutura em árvore, com pais e filhos, caracteriza o modelo em rede.
- Gabarito: ERRADO
- Comentário: Os tipos estão trocados: o hierárquico organiza os dados em árvores com pais e filhos; o modelo em rede usa grafos.

## Q011 · médio · Modelo lógico
No modelo lógico relacional, os relacionamentos identificados no modelo conceitual são implementados por meio de chaves estrangeiras.
- Gabarito: CERTO
- Comentário: O modelo lógico trata os relacionamentos, no relacional por chaves estrangeiras, além do mapeamento dos atributos compostos, multivalorados e derivados e da normalização.

## Q012 · difícil · Modelo lógico
No modelo conceitual de um cadastro de contribuintes, o atributo "endereço" é composto de logradouro, número e CEP, e o atributo "telefones" é multivalorado. No mapeamento para o modelo relacional, o endereço deve ser decomposto em colunas simples, e os telefones devem dar origem a uma tabela própria.
- Gabarito: CERTO
- Comentário: No relacional, o atributo composto vira colunas simples e o multivalorado vira uma tabela própria. Esses tipos de atributo são conceitos do modelo ER, e não colunas do modelo lógico.

## Q013 · difícil · Modelo lógico
O atributo derivado, como a idade calculada a partir da data de nascimento, deve, em regra, ser armazenado em coluna própria no modelo relacional, a fim de evitar recálculos.
- Gabarito: ERRADO
- Comentário: O atributo derivado, em regra, não é armazenado no modelo relacional: ele é calculado a partir de outros dados.

## Q014 · médio · Modelo lógico
A normalização é tarefa própria do projeto físico, realizada somente após a escolha do SGBD específico em que o banco será implantado.
- Gabarito: ERRADO
- Comentário: A normalização é tratada no modelo lógico, que ainda independe do SGBD específico. O físico define tipos de dados, índices, criptografia, compressão, particionamento e demais detalhes de armazenamento.

## Q015 · fácil · Modelo físico
Decidido que o banco de dados de um sistema tributário seria implantado em PostgreSQL, a equipe passou a definir o particionamento das tabelas e os índices. Essas definições integram o modelo físico, dependente da tecnologia escolhida.
- Gabarito: CERTO
- Comentário: O modelo físico depende da tecnologia (PostgreSQL, MySQL, SQL Server...) e define tipos de dados, índices, criptografia, compressão, particionamento e demais detalhes de armazenamento.

## Q016 · fácil · Modelos
O modelo físico, também chamado de modelo de alto nível, é o primeiro produzido no projeto e o mais próximo do usuário de negócio.
- Gabarito: ERRADO
- Comentário: O modelo físico é o de baixo nível e o último a ser produzido. O de alto nível, primeira etapa da modelagem e ponte com o cliente, é o modelo conceitual.
