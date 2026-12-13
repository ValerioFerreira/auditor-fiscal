# Guia da banca — Tecnologia da Informação

> Guia de **estilo** para redigir itens inéditos de Certo/Errado no padrão CEBRASPE. O **conteúdo** vem dos temas da base; este guia só descreve como a banca pergunta. Escrito em 13/12/2026, com os primeiros temas da matéria (Conceitos Básicos de Bancos de Dados), a partir de pesquisa na web sobre itens do CEBRASPE em provas de controle externo e área fiscal (TCDF 2023, CAPES 2024, TCE-RJ 2021, PCDF 2024, CNMP 2023) e de conhecimento geral. Exemplos escritos para este guia, não são questões reais. Atualize quando entrarem assuntos novos (SQL, normalização, BI, segurança, governança).

## 1. Padrões de redação do CEBRASPE em TI (área fiscal e de controle)
- **Definição com uma peça trocada.** O item reproduz a definição clássica (de livro: Elmasri, Date, Silberschatz) e troca um elemento: um nível da arquitetura, uma propriedade, o responsável por uma tarefa. Ex. de troca: "independência lógica" descrita com a definição da física.
- **Enumeração com intruso.** Listas como "as propriedades ACID garantem atomicidade, confidencialidade, isolamento e durabilidade": um termo de outro assunto (confidencialidade é segurança da informação) torna o item errado.
- **Atribuição de responsabilidade.** "Cabe ao DBA..." / "o administrador de dados é responsável por..." / "o subsistema de controle de concorrência garante...": troca de papel ou de módulo do SGBD.
- **Nível de projeto trocado.** Estruturas de armazenamento e métodos de acesso no projeto **lógico** (são do físico); entidades e relacionamentos no **físico** (são do conceitual).
- **Absolutos.** "Sempre", "elimina totalmente a redundância", "qualquer alteração": SGBD **controla** (reduz) a redundância, não necessariamente a elimina; a independência lógica é mais difícil de obter que a física.
- **Comparações de modelos.** Relacional × hierárquico × rede × orientado a objetos × NoSQL; OLTP × OLAP; ACID × BASE: o item atribui a um modelo a característica do outro.
- **Esquema × instância (estado).** Esquema é a descrição, muda pouco; a instância é o conteúdo em um momento. Item errado inverte.
- **Incompleto não é errado.** Definição parcial mas correta tende a ser CERTO; o item só erra quando afirma algo falso ou restringe indevidamente ("apenas", "somente").
- **Cenário curto.** "Em uma empresa, o analista alterou a estrutura de índices sem que os programas precisassem mudar: trata-se de independência física de dados."

## 2. Trocas preferidas por assunto
| Assunto | Troca típica |
|---|---|
| Banco de dados × SGBD × sistema de banco de dados | Chamar o software (SGBD) de banco de dados; dizer que banco de dados é coleção de dados sem relação lógica |
| Vantagens do SGBD | "Elimina" a redundância (controla); "dispensa" backup; independência como característica do sistema de arquivos |
| ACID | Trocar a propriedade pela descrição de outra (isolamento ↔ atomicidade); incluir "confidencialidade/disponibilidade"; atribuir a consistência só ao SGBD |
| Papéis | DBA x AD (técnico × negócio/conceitual); usuário final ingênuo × sofisticado; projetista × analista de sistemas |
| ANSI/SPARC | Três níveis (externo, conceitual, interno); mapeamentos; independência lógica (conceitual ↔ externo) × física (interno ↔ conceitual) |
| Modelos de dados | Conceitual (ER, independente de SGBD) × lógico (depende do tipo de SGBD) × físico (depende do SGBD específico) |
| Classificação de SGBD | Por modelo, usuários (mono/multiusuário), localização (centralizado/distribuído, homogêneo/heterogêneo), custo, finalidade (geral/específica) |
| NoSQL | Tipos (chave-valor, documentos, colunas, grafos) trocados entre si; BASE × ACID; "NoSQL não aceita SQL" |

## 3. Como usar na redação
- Prefira o vocabulário exato dos livros, com os sinônimos aceitos ("nível lógico" = conceitual na ANSI/SPARC; "estado" = instância; "catálogo" = dicionário de dados / metadados).
- Um único ponto de falha por item errado, e verificável pelo tema.
- Não use como ponto decisivo uma divergência registrada no tema entre autores.
- Cenários com nomes de empresas e sistemas fictícios.
