# Questões turbo — Arquitetura ANSI/SPARC (Três Esquemas)
<!-- cobertura
Conceito = fc5d3faa6d
Esquema × instância = d980a7cb51
Níveis arquiteturais = dd967f7e4b
Independência de dados = 0072487dfc
Pegadinhas = 0fd0061c04
Referência = de39c6cbce
-->

## Q001 · fácil · Conceito
A arquitetura ANSI/SPARC é um modelo teórico de organização dos SGBDs que separa as aplicações dos usuários do banco de dados físico, promovendo a independência entre os dados e os programas que os utilizam.
- Gabarito: CERTO
- Comentário: A arquitetura de três esquemas estabelece um padrão de organização dos SGBDs, promovendo independência lógica e física entre dados e programas, o que facilita a manutenção e a segurança e dá flexibilidade ao gerenciamento e à expansão.

## Q002 · fácil · Esquema × instância
Após a inclusão de duzentos novos contribuintes na tabela de cadastro de um órgão, alterou-se o estado do banco de dados, mas o seu esquema permaneceu o mesmo.
- Gabarito: CERTO
- Comentário: A instância (ou estado) é o conjunto atual de dados e muda a cada inserção, alteração ou exclusão. O esquema é a descrição da estrutura do banco, estática e pouco variável.

## Q003 · difícil · Esquema × instância
Na terminologia de bancos de dados, o esquema é também denominado extensão, e a instância, intensão.
- Gabarito: ERRADO
- Comentário: Os termos estão trocados: o esquema é a intensão; a instância é a extensão, também chamada de estado ou ocorrência do banco.

## Q004 · médio · Esquema × instância
A instância do banco de dados é definida na fase de projeto e registrada no catálogo do SGBD, permanecendo inalterada até que haja reformulação da estrutura do banco.
- Gabarito: ERRADO
- Comentário: Quem é definido no projeto e guardado no catálogo é o esquema. A instância é dinâmica: muda a cada inserção, alteração ou exclusão de dados.

## Q005 · fácil · Níveis arquiteturais
O nível externo, também denominado nível de visão, é o mais próximo dos usuários e oferece a cada um deles uma visão do banco que oculta os dados desnecessários ou cujo acesso lhe seja vedado.
- Gabarito: CERTO
- Comentário: O nível externo reúne as views de cada usuário, que simplificam o banco e ocultam o desnecessário ou proibido, garantindo segurança, simplicidade e independência lógica.

## Q006 · médio · Níveis arquiteturais
O nível conceitual descreve a estrutura do banco de dados para a comunidade de usuários, ocultando os detalhes das estruturas de armazenamento físico e concentrando-se na descrição dos dados, nas operações e nas restrições.
- Gabarito: CERTO
- Comentário: O nível conceitual (lógico, ou lógico de comunidade) é o intermediário. Seu esquema descreve a estrutura do banco para a comunidade de usuários, sem os detalhes do armazenamento físico.

## Q007 · difícil · Níveis arquiteturais
O nível interno descreve detalhadamente o armazenamento dos dados, com atenção a aspectos como o desempenho e a economia de espaço; por essa razão, ele se confunde com a própria mídia física em que os dados estão gravados.
- Gabarito: ERRADO
- Comentário: O nível interno é o mais próximo do armazenamento físico, mas fica um nível de abstração acima da mídia física real. Ele descreve o armazenamento; não é o dispositivo em si.

## Q008 · médio · Níveis arquiteturais
O nível conceitual, situado entre o externo e o interno, é também chamado de nível de armazenamento, por descrever a forma como os dados são gravados em disco.
- Gabarito: ERRADO
- Comentário: "Nível de armazenamento" (ou físico) é o nome do nível interno. O conceitual, também chamado lógico ou lógico de comunidade, oculta justamente os detalhes do armazenamento físico.

## Q009 · difícil · Níveis arquiteturais
Na arquitetura de três esquemas, a expressão "nível lógico" pode designar o nível conceitual, ao passo que a expressão "nível lógico do usuário" se refere ao nível externo.
- Gabarito: CERTO
- Comentário: O nível conceitual também é chamado lógico (ou lógico de comunidade), e o nível externo também é chamado de visão ou lógico do usuário. O interno é o de armazenamento, ou físico.

## Q010 · médio · Níveis arquiteturais
Na arquitetura ANSI/SPARC, cada um dos três esquemas armazena sua própria cópia dos dados, de modo que os dados reais existem simultaneamente nos níveis externo, conceitual e interno.
- Gabarito: ERRADO
- Comentário: Os três esquemas são apenas descrições. Os dados reais existem só no nível físico.

## Q011 · fácil · Níveis arquiteturais
Na prática, nem todos os SGBDs separam completamente os três níveis previstos na arquitetura ANSI/SPARC.
- Gabarito: CERTO
- Comentário: A arquitetura é um modelo teórico de referência; muitos SGBDs não separam completamente os três níveis.

## Q012 · médio · Níveis arquiteturais
O mapeamento, processo de tradução entre os níveis da arquitetura de três esquemas, ocorre entre o nível externo e o conceitual e entre o conceitual e o interno, em ambos os sentidos.
- Gabarito: CERTO
- Comentário: Há dois mapeamentos, externo/conceitual e conceitual/interno, e a tradução se faz nos dois sentidos.

## Q013 · fácil · Independência de dados
Os arquivos do banco de dados de uma prefeitura foram transferidos para um novo dispositivo de armazenamento, sem que fosse necessário alterar o esquema conceitual nem os programas de aplicação. A situação exemplifica a independência física de dados.
- Gabarito: CERTO
- Comentário: A independência física permite mudar a forma de armazenamento (esquema interno) sem alterar o esquema conceitual. Trocar o dispositivo, reorganizar arquivos e criar índices são exemplos típicos.

## Q014 · médio · Independência de dados
Acrescentou-se à tabela de contribuintes uma coluna que nenhuma das visões existentes utiliza, e as aplicações continuaram funcionando sem modificação. Trata-se de exemplo de independência física, pois a alteração atingiu o armazenamento da tabela.
- Gabarito: ERRADO
- Comentário: Incluir uma coluna altera a estrutura lógica (esquema conceitual) sem afetar os esquemas externos nem os programas: é independência lógica, que relaciona os níveis conceitual e externo.

## Q015 · médio · Independência de dados
Por estarem os programas de aplicação diretamente vinculados à estrutura lógica dos dados, obter a independência lógica é mais difícil do que obter a independência física.
- Gabarito: CERTO
- Comentário: A independência lógica é a mais difícil de alcançar, porque as aplicações dependem diretamente da estrutura lógica dos dados.

## Q016 · difícil · Independência de dados
A independência física de dados consiste na capacidade de alterar o esquema conceitual sem que seja necessário modificar o esquema interno.
- Gabarito: ERRADO
- Comentário: O sentido está invertido. Independência física é alterar o esquema interno (o armazenamento) sem afetar o esquema conceitual, que é o nível imediatamente superior.
