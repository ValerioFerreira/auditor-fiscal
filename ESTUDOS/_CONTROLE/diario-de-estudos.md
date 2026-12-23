# Diário de Estudos

> Versão atual da base: **v035** (23/12/2026)

## 26/09/2026 — Carga inicial (v001)

- **Origem:** arquivo "Resumos - Auditor Fiscal.docx" (resumos acumulados; as datas originais de cada sessão não foram informadas).
- **Matérias:** Direito Tributário · Contabilidade Geral e Avançada · Direito Constitucional · Direito Administrativo.

### Direito Tributário
- Fundamentos (receitas originárias x derivadas; status do CTN); conceito de tributo (art. 3º); natureza jurídica e classificação; teorias das espécies; impostos; taxas (serviço e polícia, base de cálculo, taxa x tarifa); contribuição de melhoria; empréstimo compulsório; contribuições especiais (CIDE, corporativas, COSIP); contribuições sociais e previdenciárias (seguridade, RGPS x RPPS, EC 103/2019).
- **Principais enriquecimentos:** jurisprudência atualizada sobre taxas (Tema 1.282 — bombeiros estaduais; ADPFs 512, 1.028 e 1.029; ADI 6.145; Temas 16, 217 e 919); SVs 19, 29 e 41; exceções à legalidade para alíquotas; distinção entre as três "vinculações"; transição da Reforma Tributária (CBS, extinção de PIS/COFINS em 2027); COSIP no CTN (art. 82-A, LC 227/2026).

### Contabilidade Geral e Avançada
- Noções introdutórias (objeto, objetivo, finalidade, funções, técnicas, usuários, CPC 00); patrimônio (ativo, passivo, PL, equação, situações líquidas); capital; contas e partidas dobradas; plano de contas; teorias das contas.
- **Principais enriquecimentos:** definições da CPC 00 (R2); agrupamento de contas (Lei 6.404, art. 176, §2º); capital a integralizar como redutora do PL (art. 182).

### Direito Constitucional
- Concepções da constituição; conceito ideal; estrutura (preâmbulo, parte dogmática, ADCT); elementos; supremacia; classificações (com quadro da CF/88); eficácia e aplicabilidade; regras x princípios; hierarquia das normas; gerações dos direitos fundamentais.
- **Principais enriquecimentos:** exemplos de cada tipo de eficácia; ADI 815 (Bachof), ADI 2.076 (preâmbulo), RE 466.343 (supralegalidade); terceiro tratado com status de EC; decreto autônomo (art. 84, VI).

### Direito Administrativo
- Regime jurídico administrativo; administração direta e indireta (órgãos, entidades); princípios expressos (LIMPE) e implícitos.
- **Principais enriquecimentos:** Lei 9.784/99 (art. 2º, delegação/avocação, motivação, anulação e decadência); SVs 3, 5, 13 e 21; greve de servidor (MIs, RE 693.456, ARE 654.432); encampação x caducidade; devolução de valores recebidos de boa-fé (STJ, Temas 531 e 1.009).

## 27/09/2026 — Respostas às pendências e organização (v002)

- **Sem conteúdo novo de estudo.**
- **Pendências 🔴 resolvidas:** as quatro da carga inicial (duas afirmações desconsideradas, uma reescrita confirmada e uma correção mantida).
- **Reorganização:** três sobreposições consolidadas, sem perda de conteúdo (finalidade das contribuições especiais; tutela; constituição dúctil).
- **Organização:** criado o sistema web de leitura da base (`site/index.html`, com cópia numa página privada), pronto para publicar na Vercel.
- **Fluxo de trabalho:** novos resumos entram pela pasta `ENTRADA/` ou pelo chat; commit ao fim de cada sessão; pendência 🟡 "Persistência da base" resolvida (base em disco, com git).

## 28/09/2026 — Mapas mentais e página de cada disciplina (v003)

- **Sem conteúdo novo de estudo:** a data do último resumo de cada matéria continua a de 26/09/2026.
- **Mapas mentais:** cada tema ganhou a seção "Mapa mental" (25 mapas, 554 ramos), feita só com o conteúdo do próprio tema. O sistema junta os mapas de cada matéria num mapa geral e liga cada ramo ao trecho do resumo.
- **Resumo sintético:** criada a pasta `Resumo Sintético` em cada matéria, para os seus resumos sintéticos numerados (01, 02, 03...), que o sistema junta na ordem, sem alterar o texto.
- **Sistema de leitura:** página própria para cada disciplina (resumo geral dividido em páginas, resumos por tópico, mapa mental geral e por tópico, resumo sintético e marcações), botão Lido, porcentagem de leitura do resumo geral, marca-texto em 4 cores e ordenação das disciplinas pela data do último resumo.
- **Resumo sintético pelo site:** com o site aberto no computador (`python sistema/gerar.py --servir`), a aba "Resumo sintético" recebe cada parte nova, que é salva sem alteração na pasta da matéria. No site, só a numeração dos itens é refeita, em sequência única na matéria inteira.
- **Primeiro resumo sintético:** o arquivo "01 - Sintético.docx", com as quatro matérias misturadas, foi separado pelos títulos de disciplina e salvo como a parte 01 de cada uma (em Markdown, com a mesma formatação e a imagem da pirâmide das normas), sem alteração no conteúdo. Na exibição, os títulos numerados passam a seguir em sequência: Tributário 1 a 24, Contabilidade 1 a 4, Constitucional 1 a 10 (o título repetido "Classificação das Constituições" virou continuação: 7.1 a 7.8); Administrativo já estava em ordem. As próximas partes podem ser enviadas em .docx pela aba "Resumo sintético" do site.

## 29/09/2026 — Ajustes no site (v004)

- **Sem conteúdo novo de estudo.**
- **Leitura:** o texto dos resumos ficou justificado e ocupa por padrão pelo menos 50% da largura da tela (nunca menos que uma folha A4). O controle "Largura do texto", no rodapé das páginas de leitura, logo acima do contador de páginas, aumenta ou diminui a coluna.
- **Menu da disciplina:** as abas (Visão geral, Resumo geral...) ficam numa faixa fixa logo abaixo da busca, sempre no mesmo lugar; só o conteúdo abaixo muda. A busca fica sempre centralizada no topo.
- **Última leitura:** os cards das disciplinas, a ordenação, o menu lateral e a página da disciplina mostram a data do último Lido marcado (tópico ou resumo geral), no lugar da data do último resumo.
- **Versão da base:** deixou de aparecer no site (fica só aqui e em `assuntos-estudados.md`).
- **Login de administrador e editor:** botão "Entrar" no canto superior direito (não obrigatório). Com o site aberto por `python sistema/gerar.py --servir` e o login feito, os tópicos e as partes do resumo sintético podem ser editados no próprio site (texto, títulos, listas, tabelas com largura de colunas, imagens). Só os blocos alterados são regravados no arquivo; a versão anterior fica em `edicoes-anteriores/` (fora do git).

## 30/09/2026 — Resumos de 29/09/2026 e redesign do site (v005)

- **Origem:** arquivo "29_09_26 - Resumos - Auditor Fiscal.docx" (estudo de 29/09/2026), com Direito Tributário, Contabilidade e Direito Constitucional. A seção de Direito Administrativo veio vazia (ver `pendencias.md`).

### Direito Tributário (estudo de 29/09/2026)
- Contribuições residuais x nominadas; PIS/COFINS não residuais (LC 70/1991 materialmente ordinária); contribuições sociais gerais (salário-educação e Sistema S); FGTS (não é tributo); CIDEs (combustíveis, AFRMM, SEBRAE, CIDE-Royalties, INCRA); contribuições corporativas, OAB e contribuições sindicais; contribuição estadual transitória do art. 136 do ADCT; competência residual de impostos e papel da LC (art. 146, III, "a"); classificações por finalidade, repercussão e alíquotas.
- **Principais enriquecimentos:** EC 132/2023 (CIDE-combustíveis para tarifas de transporte público; art. 136 do ADCT); STF, RE 228.321, RE 396.266, Temas 325, 495, 540, 732 e 935, ADI 3.026, ADI 5.794, ADC 1 e RE 377.457; Súmulas 353 e 516 do STJ; SV 40; CTN, art. 166 (restituição de tributo indireto); ADIs 1.145 e 3.643 (destinação de custas e emolumentos).

### Contabilidade Geral e Avançada (estudo de 29/09/2026)
- Novo tópico com a tabela de 71 contas (classificação, natureza e porquê), com filtros por classificação e natureza no site; dicas pelo nome da conta; atos e fatos administrativos (permutativos, modificativos e mistos, com lançamentos).
- **Principais enriquecimentos:** CMV como custo; PECLD (nome atual da "provisão para perdas"); duplicatas descontadas como passivo; empréstimos a dirigentes no RLP (Lei 6.404, art. 179, II); lucros acumulados nas S.A.; desconto condicional x incondicional.

### Direito Constitucional (estudo de 29/09/2026)
- Poder constituinte: teoria (Sieyès), titularidade e exercício, originário (características, classificações e divergência sobre limites), derivado reformador (limitações do art. 60), decorrente, revisor, difuso (mutação constitucional) e supranacional.
- **Principais enriquecimentos:** ADI 815, ADI 939 (anterioridade tributária como cláusula pétrea), ADI 2.024 (núcleo essencial), ADI 4.277/ADPF 132, SV 25; EC 26/1985; ECR 1 a 6/1994; natureza da Lei Orgânica do DF.

- **Site:** tabela de contas com filtros; a seção "Controle da base" deixou de aparecer; a página inicial perdeu a saudação e o subtítulo; o controle de largura do texto passou para o painel Aa; redesign de todo o site (fonte Manrope, tema escuro neutro, cards reorganizados na página de cada disciplina, novos ícones e transições).

## 30/09/2026 — Questões turbo (v006)

- **Sem conteúdo novo de estudo.**
- **Questões turbo:** 708 questões de Certo ou Errado sobre os 28 temas (Tributário 218, Contabilidade 151, Constitucional 200, Administrativo 139), com selo de dificuldade, comentário e link para a seção do tema; entre 48% e 53% de itens certos em cada matéria. Feitas por um agente por matéria (`.claude/agents/`), com base num guia de como a banca cobra cada disciplina (pesquisa na web, `.claude/questoes/guias/`). O gerador guarda a cobertura de cada seção, para que as próximas questões partam só do texto novo (`--questoes-pendentes`).
- **Base:** ⚠️ no nepotismo em cargos políticos (STF, Tema 1.000, em julgamento); divergência sobre o direito à paz (3ª dimensão x 5ª, Bonavides).
- **Site:** aba e card "Questões turbo" em cada disciplina (ordem por assunto ou aleatória, inéditas primeiro e depois revisão pelas erradas, filtros, favoritas, relatos e desempenho por tópico); o nome da banca não aparece mais no site.

## 30/09/2026 — Login com Google e questões sempre C/E (v007)

- **Sem conteúdo novo de estudo.**
- **Questões turbo:** decidido que continuam só de Certo ou Errado; se os agentes encontrarem questões de múltipla escolha na pesquisa, usam-nas como base para entender como a banca cobra o assunto e as adaptam a C/E (instruções comuns dos agentes de questões).
- **Site:** login com Google para qualquer leitor (leituras, marca-texto, favoritos e respostas das questões ficam na conta e sincronizam entre aparelhos; a edição de textos segue exclusiva do administrador). Precisa ser configurado (Google Cloud + Neon): ver README, "Login com Google", e `sistema/neon.sql`.

## 01/10/2026 — Missão Fiscal: perfil, comentários, downloads e menos texto (v008)

- Sessão de sistema (sem estudo novo). O site passou a se chamar **Missão Fiscal**; "turbo" saiu do que o site mostra.
- Novo modal de login (cartão estreito), menu da conta, página de **Perfil** e **Baixar conteúdo** em DOCX e PDF.
- **Comentários** nos textos (menu Marca-texto / Comentar ao selecionar) e **Marcar lido** por páginas ou tópicos no resumo geral, sem o bloco "Leitura" do topo.
- Topo com **Questões** (página com as disciplinas e as Pegadinhas) e **Aparência** (antes "Aa"); abas da disciplina com menus Resumos e Mapas mentais.
- Textos explicativos trocados por ícone ⓘ com balão.

## 03/10/2026 — Editar no próprio resumo geral e regras do resumo geral (v009)

- Sessão de sistema (sem estudo novo). O botão **Editar** do resumo geral agora abre o editor no lugar do texto do tema, sem levar ao tópico; ao salvar, a página volta ao mesmo ponto, e a mudança vale também em Por tópico.
- Regras registradas no CLAUDE.md: o resumo geral mostra o texto de cada tema por extenso (links são só acréscimo) e o enriquecimento dos resumos é aditivo, sem descaracterizar o que foi marcado como importante.
- Edição sua pelo site em *Conceito e Concepções* (Estado = povo, território e governo; Lassalle; Kelsen) incorporada como está; **6 questões turbo novas** (Q022 a Q027) cobrem o texto novo.
- **Ajustes pedidos por você no mesmo dia:** em *Conceito e Concepções*, o terceiro elemento do Estado passou a "governo soberano" (com as variações *poder* e *soberania*) e a célula de Lassalle foi reescrita (real/efetiva x escrita); mapa mental e questões acompanharam (Q028 e Q029 novas; Q022 a Q024 ajustadas). Pendência 🔴 resolvida.
- **Resumo sintético, parte 02 (enviada em 03/10/2026):** o arquivo "Sintético.docx", com quatro matérias misturadas, foi separado pelos títulos de disciplina e salvo, sem alteração de texto, como a **parte 02** de cada uma (`02 - 2026-10-03`): Direito Constitucional (Princípios Fundamentais), Direito Administrativo (conceito, objeto, critérios e mudanças recentes), Contabilidade Geral e Avançada (escrituração, livros e balancete, com 2 imagens) e Direito Tributário (legalidade, exceções, o que não é majorar, LC x MP). Os títulos "DIREITO ADMINISTRATIVO", "CONTABILIDADE" e "TRIBUTÁRIO" foram associados às matérias já existentes.
- **Resumo sintético, numeração na exibição:** continua a das partes 01 (Constitucional 11; Administrativo 6 a 11; Contabilidade 5 e 6; Tributário 25 a 28). Ajuste no gerador: itens de lista do Word que são títulos entram na sequência e o 3º nível (`5.1.1`) acompanha o subnível.
- **Botão Editar na barra inferior do resumo geral (pedido seu):** abre o tema que está na tela e posiciona o editor no bloco que estava sendo lido; só aparece para o administrador.

## 04/10/2026 — Editar no menu do trecho selecionado (v010)

- Sessão de sistema (sem estudo novo). O menu que aparece ao selecionar um trecho (Marca-texto, Comentar) ganhou **Editar**, só para o administrador: abre o editor do tema (no resumo geral, no tópico) ou da parte do resumo sintético, com o cursor no começo do trecho selecionado.

## 04/10/2026 — Resumos de 04/10/2026 (v011)

- **Origem:** arquivo "04_10_26 - Resumos - Auditor Fiscal.docx", com quatro títulos de matéria: Direito Tributário (sem conteúdo), Contabilidade Geral e Avançada, Direito Constitucional e Direito Administrativo.
- **Organização:** nova pasta `05 - Escrituração` em Contabilidade; em Constitucional, `02 - Princípios Fundamentais` (a antiga 02 passou a `03 - Direitos e Garantias Fundamentais`); em Administrativo, `00 - Introdução ao Direito Administrativo`, sem renumerar as demais, para não alterar temas já lidos.

### Contabilidade Geral e Avançada
- Escrituração contábil e livros (Diário, Razão, Caixa, razonete; livros da S.A.; formalidades intrínsecas e extrínsecas); lançamentos (elementos, processo manual x mecanizado, fórmulas) e retificação (estorno, transferência e complementação).
- **Principais enriquecimentos:** obrigatoriedade e dispensa (CC, arts. 1.179 e 1.180; ITG 2000 (R1), item 2; MEI até R$ 81.000); Razão conforme o referencial (comercial, IR e ITG); art. 100 da Lei 6.404/1976 conferido (o "se houver" é só do Conselho de Administração; substituição por registros eletrônicos, §§2º e 3º); escrituração resumida (CC, art. 1.184); Livro Caixa no lucro presumido (Lei 8.981/1995, art. 45); conteúdo mínimo do registro e retificação conforme a ITG 2000 (R1); quadro de erros e retificações típicas.

### Direito Constitucional
- Princípios Fundamentais (Título I): fundamentos (art. 1º), forma de Estado (federação), forma de governo (república), regime político (democracia), Estado Democrático de Direito, separação dos Poderes (art. 2º), objetivos (art. 3º) e princípios nas relações internacionais (art. 4º).
- **Principais enriquecimentos:** oito princípios do Estado Democrático de Direito (José Afonso da Silva) e sua divergência com a visão de simples soma; soberania x autonomia (arts. 18, 21, I, e 52, V); federalismo (terceiro grau, centrífugo, cooperativo); forma x sistema de governo (ADCT, art. 2º); instrumentos da democracia semidireta (art. 14, art. 61, §2º, Lei 9.709/1998); funções típicas e atípicas dos Poderes, com exemplos.

### Direito Administrativo
- Conceito, escolas e objeto do Direito Administrativo: origem francesa, conceito, função administrativa, escolas das prerrogativas públicas e do serviço público.
- **Principais enriquecimentos:** contencioso administrativo (França) x jurisdição una (CF, art. 5º, XXXV); função administrativa como aplicação da lei de ofício; os demais critérios para conceituar o Direito Administrativo; autores das escolas.

### Direito Tributário
- O título veio sem conteúdo abaixo (pendência 🔴).

- **Questões turbo:** 166 novas (Contabilidade 68, Constitucional 74, Administrativo 24), no total de 882 na base.

## 05/10/2026 — Decisões sobre os resumos de 04/10/2026 e novos recursos do site (v012)

- **Decisões suas:** as pastas de Direito Administrativo foram renumeradas (`01 - Introdução ao Direito Administrativo`, `02 - Regime Jurídico Administrativo`, `03 - Organização Administrativa`, `04 - Princípios da Administração Pública`), com as referências cruzadas ajustadas (os quatro temas que tinham referência a pastas aparecem como "mudou" nas leituras); os adendos ao Livro Razão (três referenciais) foram aprovados; o teto do MEI ficou em R$ 81.000, com ressalva entre parênteses sobre os projetos de lei complementar em tramitação.
- **Modo E-book (pedido seu):** novo modo em Aparência, com papel de tom quente (Papel, Sépia e Noite), letra serifada, coluna estreita centralizada, margens largas, contraste e brilho baixos.

## 07/10/2026 — Resumos de 06/10/2026, ajustes pedidos nos temas e questões de múltipla escolha (v013)

- **Origem:** arquivo "06_10_26 - Resumos - Auditor Fiscal.docx", com quatro títulos de matéria: Direito Tributário, Contabilidade Geral e Avançada, Direito Constitucional (sem conteúdo abaixo; pendência 🔴) e Direito Administrativo.
- **Organização:** nova pasta `04 - Limitações ao Poder de Tributar` em Tributário (dois temas); em Contabilidade, dois temas novos em `05 - Escrituração`; em Administrativo, dois temas novos em `01 - Introdução ao Direito Administrativo`.
- **Ajustes pedidos por você:** quadro-resumo da CF/88 refeito em tabela; visão geral da hierarquia das normas transformada em **imagem da pirâmide de Kelsen** (modelo de três níveis mais difundido nos materiais, com os tratados de direitos humanos, os supralegais e a norma fundamental hipotética); Art. 4º com **quadro dos dez princípios** e mnemônico (IPA · NI · DS · RCA); **critérios para definição do Direito Administrativo** unidos numa tabela única (as duas escolas do resumo de 04/10 reescritas no mesmo padrão dos seis critérios novos, sem perda), com **imagem em balões** (critério, ideia central e crítica).

### Direito Tributário (estudo de 06/10/2026)
- Limitações ao poder de tributar (visão geral: lei complementar x emenda, cláusulas pétreas) e princípio da legalidade tributária (reserva de lei, lei delegada, medida provisória, exceções, jurisprudência).
- **Principais enriquecimentos:** CTN, art. 97 completo (com o inciso VI) e §§1º e 2º; CF, arts. 62, §§1º, III, e 2º, e 68, §1º; rol atual das matérias reservadas à LC (IBS, CBS e imposto seletivo, após a EC 132/2023); fundamentos das exceções (CF, arts. 153, §1º, 177, §4º, I, "b", e 155, §§4º e 5º); Súmula 160 do STJ; SV 50; Tema 829 do STF (RE 838.284); ADI 939 como paradigma das cláusulas pétreas tributárias.

### Contabilidade Geral e Avançada (estudo de 06/10/2026)
- Exemplos de escrituração (dezessete fatos, com lançamentos e classificação) e balancete de verificação (conceito, elementos mínimos, tipos por colunas, sintético e analítico).
- **Principais enriquecimentos:** valores calculados a partir dos dados (juros, descontos, custo da venda); lançamentos das três hipóteses de vencimento no desconto de duplicatas; o que o balancete não prova. **Correção:** na venda à vista, a receita é lançada a **crédito** (o resumo indicava débito).

### Direito Administrativo (estudo de 06/10/2026)
- Critérios para definição do Direito Administrativo (oito); direito administrativo brasileiro (formação, influências e tendências); fontes do direito administrativo.
- **Principais enriquecimentos:** leis de referência das tendências (Lei 13.848/2019, EC 19/1998 e Lei 13.140/2015); súmula vinculante e controle concentrado como fontes que vinculam a Administração (CF, arts. 102, §2º, e 103-A); papel dos costumes (suprem lacunas e não contrariam a lei).

### Direito Constitucional
- O título veio sem conteúdo abaixo (pendência 🔴); os ajustes pedidos foram feitos nos temas já existentes.

- **Questões turbo (Certo ou Errado):** 161 novas (Tributário 50, Contabilidade 52, Constitucional 19 e Administrativo 40), no total de 1.043 na base.
- **Questões de múltipla escolha (pedido seu):** nova funcionalidade. Quatro agentes, um por matéria (`questoes-multipla-<matéria>`), seguem as instruções comuns (instruções comuns em .claude/questoes) e o guia de estilo da CEBRASPE e da FGV de cada disciplina (pasta guias-me, pesquisa de 06/10/2026). **469 questões**: Tributário 124, Contabilidade 140, Constitucional 105 e Administrativo 100, metade em cada estilo de banca, com alternativas de A a E.
- **Site:** a aba **Questões** passou a montar um **caderno**: formato (Certo ou Errado, múltipla escolha ou ambas), estilo da banca (CEBRASPE, FGV ou ambas), quantidade (10, 20, 30, 50, 100, outro número ou todas) e tempo (sem tempo, cronômetro ou tempo limite). No fim, o resultado mostra o percentual de acerto, de erro e em branco, o tempo, os tópicos com mais acertos e mais erros, o desempenho por tipo de questão e as questões a rever, com a opção de refazer as erradas.

## 21/10/2026 — Resumos de 21/10/2026 e resumo sintético (v014)

- **Origem:** quatro arquivos de matéria (Tributário, Contabilidade, Constitucional e Administrativo) e o "Sintético (1).docx", com quatro disciplinas misturadas.
- **Resumo sintético:** o arquivo foi separado pelos títulos de disciplina ("Direito Constitucional", "DIREITO ADMINISTRATIVO", "CONTABILIDADE" e "TRIBUTÁRIO"), sem mudar o texto, e cada trecho virou a **parte 03** do sintético da matéria correspondente (`03 - 2026-10-21`; as cinco imagens de Contabilidade ficaram ao lado). "Contabilidade" e "Tributário" foram associados a Contabilidade Geral e Avançada e a Direito Tributário.
- **Organização:** nova pasta `06 - Demonstrações Contábeis` em Contabilidade (três temas); em Tributário, oito temas novos em `04 - Limitações ao Poder de Tributar`; em Constitucional, dois temas novos em `01 - Teoria da Constituição`, a teoria geral dos direitos fundamentais ampliada e um tema novo na mesma pasta; em Administrativo, `sistemas-administrativos` em `01` e dois temas novos em `03 - Organização Administrativa` (um deles com a sua imagem). Todos os temas foram ligados entre si, dentro e fora da matéria.

### Direito Tributário (estudo de 21/10/2026)
- Isonomia; capacidade contributiva (progressividade, Súmulas 656 e 668, EC 132, sigilo bancário); vedação ao confisco e multas; irretroatividade e hipótese de incidência; anterioridade e noventena (com medidas provisórias e o quadro-resumo com a legalidade); liberdade de tráfego e princípios federativos; transparência, segurança jurídica e princípios da EC 132; imunidades (conceito e classificações).
- **Principais enriquecimentos:** CF, art. 145 (§§1º, 3º e 4º), 150 (II, III, IV, V, §5º), 151, 152, 153 (§4º), 155 (§1º, VI, e §6º, II), 156 (§1º), 182 (§4º), 195 (§§6º e 9º) e 237; CTN, arts. 104, 106, 113-A, 175 e 206; **LC 236/2026** (novo art. 113-A do CTN: multas de 75%, 100% e 150%) conferida no Planalto; LC 105/2001 e a constitucionalidade do acesso do Fisco a dados bancários; Súmula 584 (superada); lista do art. 150, VI.

### Contabilidade Geral e Avançada (estudo de 21/10/2026)
- Demonstrações contábeis (Lei 6.404/1976 e NBC TG 26), balanço patrimonial (estrutura, ativo, passivo) e patrimônio líquido (contas, reservas, ações em tesouraria, absorção de prejuízos, exemplo numérico). A primeira parte do resumo (atos e fatos, livros, contas, razonete e fórmulas) já estava na base; acrescentei só a limitação do razonete.
- **Principais enriquecimentos e correções:** a fonte das contas do PL é a Lei 6.404/1976 (o resumo dizia "CTN"); coligadas (influência significativa, presumida a partir de 20% do capital votante) e controladas (art. 243); ARLP (vendas, adiantamentos ou empréstimos: art. 179, II); art. 176 da Lei 6.404 (DFC e DVA); aviso sobre o CPC 06 (R1 x R2) no arrendamento; correção do termo "montante subscrito" no capital social.

### Direito Constitucional (estudo de 21/10/2026)
- Direito constitucional intertemporal; interpretação constitucional (correntes, mutação, métodos, princípios, interpretação conforme); direitos fundamentais (terminologia, direitos e garantias, gerações, status de Jellinek, catalogados) e, em tema próprio, características, dimensões, limites, eficácia e eficácia horizontal.
- **Principais enriquecimentos:** LINDB, art. 2º, §3º (repristinação); Lei 9.868/1999, art. 28, parágrafo único; Häberle e Hesse; STF, RE 201.819 (eficácia horizontal direta).

### Direito Administrativo (estudo de 21/10/2026)
- Fontes (agora com os entendimentos judiciais vinculantes como fonte primária), sistemas administrativos, Estado e governo (conceitos, funções, federação, sistemas e formas de governo) e Administração Pública (sentidos, atividades e atividades-meio e fim, com a sua imagem).
- **Principais enriquecimentos:** artigos da Constituição para os pontos comuns da federação; CF, art. 52, I (impeachment) e art. 5º, XXXV.

- **Questões turbo (Certo ou Errado):** 365 novas, no total de 1.408 (Tributário 406, Contabilidade 352, Constitucional 377 e Administrativo 273).
- **Questões de múltipla escolha:** 203 novas, no total de 672 (Tributário 209, Contabilidade 171, Constitucional 150 e Administrativo 142).

## 30/10/2026 — Resumo sintético e nova disciplina Língua Portuguesa (v015)

- **Origem:** o arquivo "Sintético.md", com quatro disciplinas misturadas ("Direito Constitucional", "CONTABILIDADE", "TRIBUTÁRIO" e "PORTUGUÊS").
- **Resumo sintético:** separado pelos títulos de disciplina, sem mudar o texto, e salvo como a **parte 04** de Constitucional, Contabilidade e Tributário (`04 - 2026-10-30`) e como a **parte 01** da nova disciplina (`01 - 2026-10-30`). Na parte de Português, a imagem que vinha embutida no arquivo foi gravada ao lado (`01 - 2026-10-30 - imagem 1.png`), como nas outras partes. Na exibição, os títulos numerados seguem em sequência.
- **Nova disciplina: Língua Portuguesa** (sigla PORT, cor m5): criadas a pasta da matéria, o `Resumo Sintético/` (com `LEIA-ME.txt`), a entrada em `MATERIAS` de `gerar.py` e os agentes e guias de banca de questões (Certo ou Errado e múltipla escolha). Ainda não há temas próprios nem questões; as abas de resumos, mapas e questões aparecem vazias até a chegada dos primeiros resumos. As pastas `Questões Turbo/` e `Questões Múltipla Escolha/` serão criadas junto com o primeiro tema.
- Os guias de banca de Português foram escritos de conhecimento geral, sem pesquisa na web; vale complementá-los quando os primeiros temas entrarem.

## 07/11/2026 — Fixação em detalhes: DRE (v016)

- **Pedido:** página especial de Contabilidade, **Fixação em detalhes**, aberta por um card na Visão geral, para os PDFs da pasta `ESTUDOS/Contabilidade Geral e Avançada/Feature Fixação/`. Os PDFs ficam fora do git, e o conteúdo vai reescrito para `Feature Fixação/dre/`.
- **Fontes:**
  - aula de DRE do Igor Cintra (160 questões com resolução);
  - aula de DRE do Gilmar Possati (60 questões comentadas);
  - caderno TecConcursos "DRE - 851" (851 questões, só com gabarito).
- **Questões sem repetição:** 945, todas com gabarito conferido. F0001 a F0851 seguem a numeração do caderno; as demais vêm só das aulas.
- **Estruturas (dre/estrutura.md):** DRE da Lei 6.404/76 e do CPC 26 em grade alinhada, uma seção por linha (sinal, nomes alternativos, base legal, explicação e pegadinhas), mais as diferenças entre a Lei e o CPC, o que fica fora da DRE e as mudanças à vista.
- **Catálogo de contas (dre/contas.md):** 80 contas e 1.205 nomes colhidos em todos os enunciados e na teoria, cada um ligado à linha da DRE e à forma como entra. Inclui o que fica fora (ativo, passivo, PL, destinação, caixa) e o que só entra no cálculo do CMV.
- **Resoluções minuciosas (onda 1):** 8 questões (F0001, F0004, F0008, F0090, F0184, F0201, F0215, F0323), com quadro da DRE e passo a passo. As demais aparecem com "resolução a caminho".
- **Site:** card na Visão geral de Contabilidade e página com as partes Estruturas (lado a lado + mapa de contas, com a busca "Onde vai esta conta?"), Contas, Nomes das etapas e Questões (caderno próprio, resultado por linha da DRE). Gerador: `carregar_fixacao` em `gerar.py`; interface: seção "Fixação em detalhes" em `modelo.html`.

## 07/11/2026 — Fixação em detalhes: resoluções da onda 2 (v017)

- **Resoluções minuciosas (onda 2):** 16 questões, cobrindo formas de cobrança que a onda 1 não tinha:
  - DRE acumulada até novembro mais os fatos de dezembro (F0102, F0105);
  - balancete misturado com ativo, passivo e PL até o lucro bruto e até o lucro líquido (F0300, F0301);
  - CMV pelo inventário com devoluções, abatimentos e saldos de ICMS (F0345);
  - IR e CSLL sobre o LAIR, com venda de imobilizado e destinação do lucro (F0227, F0938);
  - AVP de venda e de compra (F0298, F0299);
  - tabela SUFRAMA (F0296, F0297);
  - teóricas ligadas a elas (F0002, F0003, F0228, F0936, F0942).
- **Total:** 24 das 945 questões com resolução. O balancete da F0227, que estava em imagem, foi transcrito como tabela.

## 07/11/2026 — Fixação em detalhes: resoluções da onda 3 (v018)

- **Resoluções minuciosas (onda 3):** 15 questões de 2007, com formas de cobrança novas:
  - ficha de estoque pelo PEPS com ICMS e receita antecipada realizada (F0614, F0615);
  - balancetes de 40 e de 82 contas, com margem bruta, margem líquida, lucro operacional e PL antes do resultado (F0616, F0624 a F0628);
  - DRE pela redação antiga da Lei (resultado não operacional), com reversão de provisões, equivalência e participação de empregados (F0617 a F0623).
- **Enunciados consertados:** as tabelas de F0614, F0615, F0617, F0618, F0619 e F0624 a F0628 tinham saído embaralhadas do PDF; foram remontadas sem mudar o texto.
- **Enriquecimentos:**
  - **Pesquisa e desenvolvimento:** em 2007, os gastos de pesquisa eram ativo diferido. Hoje, pelo CPC 04, pesquisa é sempre despesa, e desenvolvimento só é ativado se cumprir os requisitos.
  - **Dividendos de investidas pela equivalência:** não são receita.
  - **Participação de empregados:** fica depois do IR pela Lei e é despesa pelo CPC 33.
- **Total:** 39 das 945 questões com resolução.
- **Site:** a lista "Ficaram de fora" não mostra mais o "—" quando a conta não tem valor.

## 07/11/2026 — Fixação em detalhes: mapa agrupado, Questões-modelo e onda 4 (v019)

- **Mapa de contas agrupado** (pedido do dia):
  - cada conta virou um bloco com os seus nomes;
  - variantes que só mudam plural, preposição ou maiúscula viraram um chip só ("+N");
  - contas com muitos nomes juntam os chips pelo núcleo.
  
  O painel do grupo usa o mesmo agrupamento.
- **Aba Questões-modelo (dre/guia.md):** as 30 questões que mais ensinam, em seis partes, em ordem de curso. Cada uma tem enunciado, gabarito escondido e as seções Lendo o enunciado · O plano · Os cálculos, na ordem · O raciocínio · Pegadinhas · Checklist para reproduzir.
- **Onda 4 de resoluções** (feita por um agente em paralelo):
  - 26 questões, entre elas balancetes de dois anos, LALUR, JCP, lucro por ação, IPI, serviços, indústria e equivalência;
  - enunciados de F0289, F0314, F0311, F0346, F0493 a F0495, F0524 e F0605 remontados; as imagens de F0605 transcritas;
  - os esquemas de aula soltos no enunciado da F0869 foram retirados.
- **Total:** 65 das 945 questões com resolução.

## 07/11/2026 — Diagrama do quadro-resumo de anterioridade e noventena (v020)

- **Sem conteúdo novo de estudo.**
- **Diagrama de conjuntos** (pedido do dia, feito a partir do quadro-resumo de `Direito Tributário/04 - Limitações ao Poder de Tributar/anterioridade-e-noventena.md`): quatro círculos em losango (legalidade à esquerda, anterioridade anual em cima, noventena embaixo, lei complementar à direita), com cada tributo na sua interseção. Entrou logo abaixo do quadro, como `anterioridade-e-noventena - imagem 1.png`.
- **Site:** imagem com largura escolhida (`{largura=N%}`) pode passar dos 640 px e ocupar a coluna inteira.

## 09/11/2026 — Resumos de cinco disciplinas e parte nova do sintético (v021)

- **Resumo sintético:** o arquivo novo repetia quase toda a versão de 30/10. Entrou só o que era inédito, sem mudar o texto: Tributário, parte 05 (competência tributária); Língua Portuguesa, parte 02 (hífen, emprego das letras e expressões). Constitucional, Administrativo e Contabilidade não traziam texto novo.

### Direito Tributário
- Imunidades em espécie (recíproca, religiosa, partidos, sindicatos, educação e assistência, cultural, musical, outras, entidades beneficentes, ITCMD e IPVA) e competência tributária (tema e pasta novos).
- **Principais enriquecimentos:** art. 155, §3º, na redação da EC 132/2023 (inclui o IBS e o Imposto Seletivo); art. 149-B, parágrafo único; EC 116/2022 (templos locatários); Temas 342, 685 e 1.140; SV 52 e 57; LC 187/2021.

### Contabilidade Geral e Avançada
- DRE: composição, CMV, participações, estrutura do CPC 26, Lei x CPC, natureza x função e ARE (tema novo).
- **Principais enriquecimentos:** item que faltava no CPC 26 (despesas e receitas financeiras); limites legais das participações (arts. 46 e 152); divergência do JCP; CPC 51 à vista.

### Direito Constitucional
- Art. 5º, caput e incisos I a XXXI, em cinco temas novos.
- **Principais enriquecimentos:** Tema 977 (celular), Tema 998 (revista íntima), Tema 855 (aviso prévio de reunião), RE 1.492.256 (fuga e ingresso em domicílio), Tema 225 (Fisco e sigilo bancário).

### Direito Administrativo
- Entidades, centralização, descentralização e desconcentração; órgãos públicos (integrados ao tema existente); autarquias; conselhos e OAB; agências reguladoras e executivas.
- **Principais enriquecimentos:** ANPD e Lei 15.352/2026; ADI 2.135 (regime jurídico único); ADI 6.775 (aprovação legislativa de dirigentes); SV 27; Temas 877 e 1.054; Lei 14.133/2021, art. 75, §2º.

### Língua Portuguesa
- Primeiros temas da disciplina: fonologia; acentuação gráfica; hífen; emprego das letras; maiúsculas, siglas e abreviações; expressões problemáticas.
- **Principais enriquecimentos:** exceção de "mal" antes de l; origem de "exceção"; acento de "mantém" pela regra das oxítonas.

## 10/11/2026 — Fixação em detalhes: Balanço Patrimonial (v022)

- **Pedido:** fazer para o Balanço Patrimonial o que foi feito para a DRE, com a estrutura da Lei original e as das alterações posteriores (e do CPC), explicando o que mudou em cada uma, e 30 questões resolvidas passo a passo, principalmente de classificação de contas e de lançamentos.
- **Fontes:**
  - aula de BP do Igor Cintra (140 questões com resolução);
  - aula de BP do Gilmar Possati (117 questões comentadas);
  - caderno TecConcursos "Contabilidade" (pasta `QUESTOES/`, 20 PDFs, 3.999 questões de toda a Contabilidade Geral).
- **Recorte (decidido por você):** do caderno, só os assuntos de balanço, patrimônio líquido e lançamentos (escrituração, atos e fatos, balancete, plano de contas, equação patrimonial). O número da questão é o do caderno (F0001 a F4000); as 134 questões que só estão nas aulas vão de F4001 em diante.
- **Questões sem repetição:** 993 (859 do caderno + 134 só das aulas), todas com gabarito. As 117 das aulas que estão no caderno levam o nome do professor em "Fontes".
- **Estruturas (bp/estrutura.md):** linha do tempo em quatro versões — Lei 6.404/76 original, Lei 11.638/2007, Lei 11.941/2009 e CPC 26 (R1) —, cada uma com o balanço em T, o que entrou, mudou e saiu, e o texto "O que mudou"; uma seção por grupo (base legal, o que entra, pegadinhas); regras de classificação, outras alterações da Lei (arts. 176, 177, 183, 184, 299-A e 299-B), diferenças Lei × CPC e mudanças à vista.
- **Catálogo de contas (bp/contas.md):** 80 contas e 449 nomes colhidos nos balancetes e listas dos enunciados, cada um ligado ao grupo do balanço.
- **Questões-modelo (bp/guia.md):** 30 questões em sete partes (estrutura e evolução; classificar pelo prazo; exceções ao prazo; do balancete ao balanço; patrimônio líquido; lançamentos fato a fato; fatos do mês até o balanço final). As de lançamento têm um quadro novo: o diário e o balanço em T se montam lançamento a lançamento, com a conferência A = P + PL.
- **Site:** a Fixação passou a aceitar estruturas com várias versões (linha do tempo) e o quadro de lançamentos; a página da questão que está no guia leva à explicação completa.
- **Gerador:** o aviso "duas alternativas iguais" deixou de ignorar maiúsculas (as três questões de maiúsculas de Língua Portuguesa eram falso positivo).

## 10/11/2026 — Questões pendentes da v021 (v023)

- **Sem conteúdo novo de estudo:** nenhum tema foi alterado; a sessão só fechou as questões que ficaram por fazer na v021.
- **Certo ou Errado (Língua Portuguesa):** os seis temas já tinham questões em todas as seções (246 no total); a cobertura foi gravada.
- **Múltipla escolha:**
  - Língua Portuguesa: as 99 questões já cobriam todas as seções; cobertura gravada.
  - Direito Tributário: 12 questões novas (imunidades tributárias 1, imunidades em espécie 8, competência tributária 3); as antigas foram conferidas e continuam certas.
  - Direito Constitucional: 77 questões novas (princípios fundamentais 3, características dos direitos fundamentais 3 e os cinco temas do art. 5º, com arquivo novo: vida, igualdade e legalidade 15; liberdades de expressão e crença 14; intimidade, domicílio e comunicações 16; profissão, locomoção, reunião e associação 14; direito de propriedade 12). Pontos com ⚠️ ou "segundo o material" ficaram fora das questões.
- **Pontos dos temas para você decidir:** quatro trechos apontados pelos agentes de questões (ver `pendencias.md`); as questões não cobram esses pontos.

## 11/11/2026 — Bis in idem, bitributação e quadro geral de competências (v024)

- **Origem:** arquivos "Tributário - Resumos - Auditor Fiscal (2).docx" e "Sintético (3).docx".
- **Resumo sintético:** o "Sintético (3).docx" foi separado pelos títulos de disciplina e salvo, sem alteração de texto, como a **parte 06** de Direito Tributário (bis in idem, bitributação e divisão de competências) e a **parte 05** de Contabilidade Geral e Avançada (reservas de lucros, reserva legal, dividendos e DLPA), ambas `2026-11-11`. Os títulos "Direito Constitucional", "Direito Administrativo" e "Português" vieram sem conteúdo.

### Direito Tributário
- Competência tributária: bis in idem e bitributação (conceitos, exemplos e exceções); quadro geral da competência por espécie, montado a partir de seis tabelas em imagem (impostos, taxas, contribuição de melhoria, empréstimos compulsórios e contribuições especiais), logo abaixo do resumo.
- **Principais enriquecimentos:** limite da competência residual reescrito (imposto novo × contribuição residual, STF, RE 228.321); destinação do PIS/PASEP (art. 239) separada da COFINS; CBS, residuais de seguridade e "iminência" da guerra externa (art. 148, I) acrescentadas ao quadro; notas sobre DF e Território Federal (art. 147) e sobre a transição da Reforma (ICMS e ISS até 2032; IPI a zero a partir de 2027, salvo Zona Franca); seis pegadinhas novas.
- **Questões:** Certo ou Errado, 22 novas em competência tributária (Q058 a Q079); múltipla escolha, 12 novas (M033 a M044, 6 CEBRASPE e 6 FGV).

## 13 e 14/11/2026 — Fixação em detalhes: Classificação de contas (v025)

- **Pedido:** um mini-game na Fixação de Contabilidade, ao lado de BP e DRE, para classificar contas (só o nome ou nome + história) em todas as dimensões, com registro de evolução e adaptação ao que se erra e ao que se acerta.
- **Decisões suas (13/11):** perguntar também o subgrupo do PL e a linha da DRE; tudo numa tela só; contas antigas e controversas pela regra atual, com o histórico explicado e as duas respostas aceitas quando a doutrina diverge. **Em 14/11:** fonte reduzida a uma amostra de 10% das questões dos cadernos (504 de 5.081), em partes iguais pelos seis tipos de conta (84 questões cada: ativo circulante, ativo não circulante, passivo, PL, receitas e deduções, custos e despesas), escolhidas entre as mais ricas em contas de cada tipo.
- **Banco (classificacao/jogo.md, na Feature Fixação):** 178 contas, 851 cartas (550 nomes, em todas as grafias da amostra, e 301 histórias reescritas a partir das questões, com a referência F / DRE:F).
- **Jogo no site:** abas Jogar, Progresso e Contas; fileiras de botões que aparecem conforme as escolhas (tipo, grupo, natureza, retificadora, prazo e subgrupo), conferência fileira a fileira com o porquê e os links para a estrutura e para a questão; atalhos de teclado.
- **Adaptação:** repetição espaçada por carta (20 min, 1, 3, 7, 16 e 35 dias); o erro faz a carta recuar e voltar na mesma partida, puxando outra grafia da mesma conta; peso extra para as contas e fileiras em que mais se erra; reforço das dominadas. Progresso na chave `classif`, sincronizada com a conta (migração no fim de `sistema/neon.sql`).
- **Decisão sua (14/11):** Compras e seus ajustes (conta de custo, inventário periódico) e o dividendo adicional proposto (em reservas de lucros, por falta de subgrupo próprio no jogo) ficam no jogo, com a outra leitura explicada no porquê.

## 15/11/2026 — Métodos próprios de interpretação constitucional (v026)

- **Origem:** tabela dos sete métodos colada no chat, com o pedido de reescrevê-la para distinguir os métodos numa questão; a versão nova foi aprovada por você antes de ser gravada.
- **Entram neste commit, como estão:** a sua edição pelo site em Língua Portuguesa (exemplos PM e BRB na tabela de siglas) e a troca do hash da senha de administrador em `gerar.py`.
- **Questões de Língua Portuguesa (pela sua edição):** uma nova de Certo ou Errado (Q031) e uma de múltipla escolha (M013, CEBRASPE) em siglas de até três letras.

### Direito Constitucional (estudo de 14/11/2026)
- Interpretação constitucional: métodos próprios (jurídico clássico, tópico-problemático, hermenêutico-concretizador, científico-espiritual e normativo-estruturante) e outros métodos (originalismo e lógica do razoável).
- **Principais enriquecimentos:** tabela nova com o autor, o ponto de partida / o que prevalece, como funciona e as palavras que denunciam cada método; quadro "Como não confundir" (cinco pares que a banca troca, entre eles método integrativo × princípio do efeito integrador); topoi e casuísmo (tópica), "ponta do iceberg" e programa + âmbito normativo (Müller), Constituição viva (originalismo); elementos do método clássico com a divergência lógico × sistemático (um elemento só em Canotilho, dois em Lenza) e os quatro de Savigny; comparação constitucional (Häberle) acrescentada aos outros métodos; quatro pegadinhas novas; mapa mental com o traço de cada método.
- **Questões:** Certo ou Errado, 23 novas (Q029 a Q051), com ajustes na Q012 e na Q015; múltipla escolha, 15 novas (M016 a M030, 7 CEBRASPE e 8 FGV), com ajustes na M006 e na M009.

## 24/11/2026 — Resumos de cinco disciplinas e parte nova do sintético (v027)

- **Origem:** os seis arquivos de 24/11 (um por disciplina, mais o "Sintético (4)").
- **Resumo sintético:** o arquivo era inédito em todas as disciplinas. Foi separado pelos títulos, sem alterar o texto, e salvo como a **parte 05** de Direito Constitucional, a **07** de Direito Tributário, a **04** de Direito Administrativo, a **06** de Contabilidade Geral e Avançada e a **03** de Língua Portuguesa (todas `2026-11-24`). A parte de Tributário começa com um bloco sobre estatais (1.8 a 1.14) que repete o que está na parte de Administrativo (ver `pendencias.md`).
- **Agentes de questões parados:** os quatro que tinham sido interrompidos por limite (Português, Tributário ME, Constitucional ME e um C/E) já tinham sido concluídos na v023; não havia o que retomar. Nesta sessão as questões saíram com **teto de menos da metade** do usual.
- **Questões novas (teto reduzido):** Certo ou Errado, 203 (Constitucional 80, Tributário 31, Administrativo 26, Contabilidade 48, Português 18); múltipla escolha, 89 (Constitucional 35, Tributário 13, Administrativo 11, Contabilidade 22, Português 8).

### Direito Constitucional (estudo de 24/11/2026)
- Art. 5º, incisos XXXII a LVIII, em cinco temas novos: consumidor, informação, petição e acesso à Justiça; segurança jurídica, juiz natural e júri; garantias penais e penas; extradição, asilo e refúgio; devido processo legal e garantias processuais.
- **Principais enriquecimentos:** Tema 1.068 (execução imediata da pena do júri); SV 11, 14, 21, 28, 45 e 56; Súmulas 2, 297, 421, 544 e 603; Temas 22, 210, 237, 350, 365 e 483; Lei 13.445/2017, art. 82 (vedações à extradição); Lei 14.532/2023 (injúria racial); quadro dos crimes imprescritíveis, inafiançáveis e insuscetíveis de graça.

### Direito Tributário (estudo de 24/11/2026)
- Legislação tributária: fontes (CTN, art. 96), lei complementar, lei ordinária, MP, lei delegada, resoluções do Senado, tratados, decretos e normas complementares (tema novo); vigência temporal (tema novo). Entram também duas frases suas em competência tributária (SEBRAE e OAB).
- **Principais enriquecimentos:** art. 195, §11 (remissão e anistia de contribuições sociais por LC); art. 62, §§2º e 10, e art. 68 da CF; Súmulas 575 do STF e 20 do STJ; LINDB, art. 1º; LC 95/1998, art. 8º; CTN, arts. 99, 100, 103 e 144.

### Direito Administrativo (estudo de 24/11/2026)
- Empresas estatais (tema novo): empresas públicas e sociedades de economia mista, criação e extinção, subsidiárias, regime, responsabilidade, privilégios, pessoal, dirigentes e licitações.
- **Principais enriquecimentos:** ADI 7.331 (vedações do art. 17 da Lei 13.303/2016 são constitucionais, 2024); ADI 5.624 e ADI 6.241; Súmulas 517 e 556 do STF; Temas 130, 131 e 532; extinção da EIRELI (Lei 14.195/2021); tabela de empresa pública do tema de administração direta e indireta atualizada (capital integralmente público, com participação de outras entidades públicas, art. 3º).

### Contabilidade Geral e Avançada (estudo de 24/11/2026)
- Reservas de lucros e dividendos (pasta nova "07 - Destinação do Resultado"); DLPA; DMPL (com o modelo em imagem).
- **Principais enriquecimentos:** limites e lançamentos de cada reserva (arts. 193 a 199); art. 202 (dividendo obrigatório e piso de 25%); art. 204 (limite dos dividendos intermediários por reservas de capital); CPC 23 (política, estimativa e erro); CPC 08, item 18, para a reserva de prêmio de debêntures, que a Lei 6.404/1976 não cita.

### Língua Portuguesa (estudo de 24/11/2026)
- Substantivos (tema novo, pasta "04 - Morfologia"): classes variáveis e invariáveis, classificações, gênero, formação, número, grau e sintagma.

## 24/11/2026 — Ajustes do site e nova aba Por aula (v028)

- **Sem conteúdo novo de estudo.**
- **Respostas às pendências:** mantidos com ⚠️ os temas de asilo × extradição e de prêmio de debêntures; posto ⚠️ também na reserva especial de ágio na incorporação (você vai verificar as três fontes); bloco de estatais (itens 1.8 a 1.14) retirado do sintético de Tributário, parte 07, porque é idêntico ao de Administrativo, parte 04; título "DIREITO ADMINISTRATIVO" retirado da parte 04 do sintético de Constitucional (o texto abaixo dele ficou).
- **Site:** o menu lateral leva ao tópico no resumo geral; as seções "Pegadinhas" e "Base legal" não aparecem mais nos resumos (geral e por tópico) e "Relações com outros assuntos" não aparece no resumo geral (os arquivos não mudaram; a página de Pegadinhas e as questões continuam lendo o texto completo).
- **Nova aba Por aula** (Resumos ▾ → Por aula): reorganiza os temas e o resumo sintético pelas aulas do Estratégia. A lista de aulas (arquivo "Matérias.txt") e a atribuição ficam em `aulas-estrategia.md`; 27 aulas já têm conteúdo, 122 ficam em branco por ora. Nenhuma questão nova.
- **Auditoria de repetições e adições indevidas:** feita em leitura, sem alterar nada; achados em `pendencias.md`.

## 27/11/2026 — Jogo de Fluxo de caixa (DFC) na Fixação (v029)

- **Sessão de sistema e material de fixação** (sem resumo de estudo).
- **Novo jogo** em Contabilidade → Fixação → Fluxo de caixa (DFC): 114 fatos e 267 cartas (37 com história), a partir do caderno TecConcursos "DFC - 702" (702 questões), das aulas de DFC e do CPC 03 (R2). Cada carta pede a atividade, o efeito no caixa e o ajuste no método indireto.
- Juros e dividendos pela regra atual (alternativas do CPC 03 aceitas), com aviso do CPC 51 (01/01/2027).
- Ficaram fora, à espera da sua resposta: desconto de duplicatas, indenização de seguro e juros capitalizados (ver `pendencias.md`).

## 27/11/2026 — Jogo de DFC: toda carta pede o ajuste (v030)

- **Sessão de material de fixação** (sem resumo de estudo).
- As cartas que não contavam o ajuste no método indireto foram reescritas com o fato que o decide (período, saldo no fim do ano, ganho ou perda, política de juros e dividendos). São 115 fatos e 259 cartas, todas com as três respostas.

## 06/12/2026 — Editor Escrever e importação do Guruja (v031)

- **Sessão de sistema** (sem resumo próprio de estudo).
- **Escrever:** página nova do site (link do topo, só como administrador e com `--servir`) para escrever os resumos próprios num editor parecido com o Docs; cada resumo vira um `.html` em `ENTRADA/`, lido no "processe a entrada".
- **Guruja:** comando `--importar-html` no gerador, que salva o bizu como a próxima parte do resumo sintético (com a formatação, sem perder palavra) e registra a origem em `guruja.md`. Importados os bizus de Teoria das metas 12 e 13: Constitucional parte 06 (remédios constitucionais); Português parte 04 (artigo, numeral, interjeição, palavras especiais); Tributário partes 08 a 11 (obrigação tributária, fato gerador, sujeitos, solidariedade e domicílio); Administrativo parte 05 (terceiro setor, Sistema S e OS); Contabilidade parte 07 (DVA).
- Cada parte nova foi atribuída à sua aula em `aulas-estrategia.md`.
- **Tecnologia da Informação:** matéria nova no site (sigla TI), com os dois bizus de "[TI I] Conceitos Básicos de Banco de Dados" da meta 13 (partes 01 e 02). Lista das 54 aulas do Estratégia (00 a 53) acrescentada a `aulas-estrategia.md`; as duas partes ficaram na aula 02 (Conceitos Básicos de Bancos de Dados).
- **Skill `guruja-bizus`:** o passo a passo da importação dos bizus (navegação, captura com hash e importação) ficou em `.claude/skills/guruja-bizus/`. Os bizus entram na literalidade, com as imagens.

## 08/12/2026 — Resumos de cinco disciplinas (v032)

- **Origem:** cinco arquivos .docx (Administrativo, Português, Contabilidade, Constitucional e Tributário), os últimos nesse formato; os próximos serão escritos na página Escrever.

### Direito Tributário
- Vigência: nuances do art. 103, art. 104 e vigência espacial. Temas novos: aplicação da legislação (arts. 105 e 106) e interpretação e integração (arts. 107 a 112).
- **Principais enriquecimentos:** STF, Tema 1.383 (anterioridade na redução de benefício fiscal) e Tema 4; art. 120; § 1º a 3º do art. 107 (LC 236/2026).

### Contabilidade Geral e Avançada
- Tema novo: demonstração dos fluxos de caixa, com as cinco imagens do resumo.
- **Principais enriquecimentos:** transações sem caixa; conciliação exigida no método direto; quadro de ajustes do método indireto; aviso do CPC 51.

### Direito Constitucional
- Art. 5º, LIX a LXXIX e §§ 1º a 4º, em sete temas novos: ação penal, publicidade e prisão; habeas corpus; mandado de segurança; mandado de injunção; habeas data; ação popular e ação civil pública; garantias finais e parágrafos.
- **Principais enriquecimentos:** Súmulas e Temas ligados a cada remédio; status do quarto tratado de direitos humanos; quadro comparativo dos remédios.

### Direito Administrativo
- Tema novo: fundações públicas. Em empresas estatais, a nota sobre empresas supranacionais.
- **Principais enriquecimentos:** STF, Tema 545 e RE 101.126; situação atual do regime jurídico único (ADI 2.135).

### Língua Portuguesa
- Temas novos: adjetivos; advérbios e palavras denotativas; artigo, numeral e interjeição; palavras com mais de uma classificação.
- **Principais enriquecimentos:** adjetivo restritivo ao lado do explicativo; exceção surdos-mudos; adjunto adnominal quando o sentido é ativo.

## 12/12/2026 — Verificação ortográfica no Escrever (v033)

- **Sessão de sistema** (sem resumo próprio de estudo).
- **Ortografia no Escrever:** como no Google Docs, a palavra com grafia errada ganha um sublinhado vermelho ondulado; com o cursor de volta nela abre o cartão de sugestões (Tab escolhe, Enter aplica, Esc fecha), com "Ignorar" e "Adicionar ao dicionário". Dicionário VERO do LibreOffice (`sistema/dicionario/`), mais os termos que aparecem nos temas da base e o dicionário pessoal.
- **Edições feitas pelo site** depois da v032 (quatro temas de Constitucional e dois de Português) entraram no commit como estavam, com questões novas do texto alterado. Duas ficaram para você confirmar em `pendencias.md` (a linha do Tema 350, que parece inverter a regra, e a grafia "extender").

## 13/12/2026 — Resumos do Escrever: Tributário, Contabilidade e TI (v034)

- **Origem:** cinco resumos escritos na página Escrever (07, 09, 10 e 12/12/2026). O de Direito Administrativo de 12/12/2026 (terceiro setor) ficou em `ENTRADA/`, a seu pedido, por estar inacabado.

### Direito Tributário (estudos de 07 e 09/12/2026)
- Pasta nova `07 - Obrigação Tributária`, com três temas: obrigação tributária (conceito, elementos, principal e acessória, limites das penalidades do art. 113-A); fato gerador (hipótese de incidência, sinônimos, tipos, aspectos, arts. 114 a 118, *pecunia non olet*, presunções e ficções); elisão, evasão e elusão (norma geral antielisão e propósito negocial).
- **Principais enriquecimentos:** STF, ADI 2446 (constitucionalidade do art. 116, parágrafo único, e seus limites); STJ, REsp 984.607 (perdimento afasta o II) e REsp 1.189.924 (ICMS na clonagem); Lei 10.865/2004, art. 2º, III; STF, Tema 1.124 (ITBI no registro) e Tema 201; Súmula 436 do STJ; sujeito passivo (arts. 121 e 122); simulação × dissimulação.

### Contabilidade Geral e Avançada (estudo de 12/12/2026)
- Tema novo: demonstração do valor adicionado, com as duas imagens do modelo.
- **Principais enriquecimentos:** atualização pelo CPC 09 (R1), vigente desde 2024 (três nomes novos no modelo; ajustes a valor justo em outras receitas; aluguéis conforme o CPC 06 R2; remuneração de capitais próprios igual ao lucro líquido); quadro de cálculo do valor adicionado; tratamento na DVA da substituição tributária, da construção de ativos próprios e dos juros capitalizados.

### Tecnologia da Informação (estudos de 07 e 10/12/2026)
- Primeiros temas próprios da matéria, na pasta `01 - Conceitos Básicos de Bancos de Dados`: conceitos básicos; transações e ACID; papéis e usuários; arquitetura ANSI/SPARC; modelos de dados e projeto; classificação dos SGBD.
- **Principais enriquecimentos:** grupos de comandos SQL; atores do ambiente de banco de dados; divergência entre autores sobre os responsáveis do ACID; níveis de isolamento; exemplos de independência lógica e física; submodelos NoSQL e BASE; OLTP × OLAP.
- **Sistema:** pastas de questões, agentes e guias da banca (Certo ou Errado e múltipla escolha) para TI.

### Questões
- Certo ou Errado: 84 (Tributário), 71 (Contabilidade, DVA) e 106 (TI). Múltipla escolha: 48 (Tributário), 28 (Contabilidade) e 72 (TI).
- Na revisão das questões, corrigidos nos temas: o detalhamento mínimo da DVA é o da **distribuição** da riqueza; o DBA **zela** pelo ACID (quem garante são os subsistemas do SGBD); o fundamento do REsp 984.607 e a ressalva do PIS/COFINS-Importação; a "interpretação econômica" no art. 116, parágrafo único, limitada pela ADI 2446; divergência sobre a elusão como simulação.

## 23/12/2026 — Resumos de cinco disciplinas (v035)

- **Origem:** cinco resumos da página Escrever.

### Direito Administrativo (estudo de 12/12/2026)
- Entidades paraestatais e terceiro setor: três setores, publicização, serviços sociais autônomos, OS, OSCIP, entidades de apoio e parcerias com OSC (Lei 13.019/2014, até o art. 8º).
- **Principais enriquecimentos:** quadro OS x OSCIP em texto; ADI 1.923; Tema 569 e Súmula 516 do STF; Sistema S tradicional x novo modelo.

### Direito Tributário (estudo de 14/12/2026)
- Sujeitos ativo e passivo, capacidade tributária passiva, solidariedade, responsabilidade de terceiros (art. 134) e domicílio tributário.
- **Principais enriquecimentos:** DTE (art. 127-A); quadro das situações de domicílio; solidariedade x subsidiariedade no art. 134.

### Língua Portuguesa (estudo de 15/12/2026)
- Preposições e conjunções (coordenativas, integrantes e condicionais).
- **Principais enriquecimentos:** combinação x contração; quadros de "pois" e "senão"; adversativa x concessiva; "se" integrante x condicional.

### Direito Constitucional (estudo de 18/12/2026)
- Direitos sociais (arts. 6º a 11): efetivação, direitos dos trabalhadores, domésticos, sindicato e greve.
- **Principais enriquecimentos:** EC 141/2026 (transição, regime excepcional e julgamento do STF); Lei 15.371/2026; repercussão geral dos incisos do art. 7º.

### Contabilidade Geral e Avançada (estudo de 22/12/2026)
- CPC 26: objetivo, conjunto completo, considerações gerais, estrutura do balanço, circulante x não circulante e ciclo operacional.
- **Principais enriquecimentos:** *covenants* e direito de diferir na data do balanço; passivos operacionais; número de balanços; novo teto do MEI (LC 238/2026) no tema de escrituração.

### Questões
- Certo ou Errado: 600 (152 de Administrativo, 81 de Tributário, 132 de Português, 164 de Constitucional e 71 de Contabilidade). Múltipla escolha: 261 (71, 46, 46, 62 e 36, na mesma ordem).
- A revisão feita junto com as questões levou a ressalvas nos temas: goodwill, imóvel para renda e ARLP (Contabilidade); embargos do Tema 935 e Tema 1.234 (Constitucional); contrato de desempenho da Lei 13.934/2019 (Administrativo); Súmula 396 do STJ (Tributário).
- **Atenção do sistema:** o gerador não lista como pendente a seção cujo título começa com "Relac" (para pular as referências cruzadas); evite títulos de conteúdo com esse começo.
