# Agentes construtores de questões por banca — planejamento (revisado por 3 revisores)

## Contexto

Projeto **paralelo ao site**, feito aqui no Claude Code (a integração ao site vem depois). Objetivo final: um agente por banca que recebe um **edital** (conteúdo programático + quadro de provas) e monta a prova objetiva com a quantidade de questões pedida, no padrão aprendido da banca. Para calibrar, o agente monta a prova de concursos **já realizados**; um avaliador mede a semelhança com a prova real em **conteúdo** e **nível de cobrança** (não em texto igual), e os achados recalibram o agente.

Agora só se define o método e os dados. O treino espera o resto das questões e as outras bancas, para não enviesar.

**Revisão:** três revisores (método de ML; engenharia de dados; banca e geração) leram o plano, fizeram 36 propostas e votaram nas dos outros em três rodadas. Só entrou o que os três aprovaram:
- 35 propostas aprovadas, a maioria com ajuste; a R2-09 foi incorporada à R1-08;
- 4 conciliações;
- 7 pontos novos.

Os códigos [R1-01] etc. indicam a origem. Um detalhe ficou sem consenso (ver "Decisões abertas").

## Decisões do estudante (29/11/2026)

- Projeto separado: não usa `gerar.py`, os temas da base, as questões turbo nem o `_CONTROLE`, e não muda a versão da base. O conteúdo vem do conhecimento do modelo + legislação conferida, com verificação.
- Só **cargos fiscais** (auditor, fiscal, analista e técnico de fazenda/tributos; SEFAZ, prefeituras, Receita, MTE). Só **provas objetivas**.
- Nota de semelhança: conteúdo 50% · nível de cobrança 30% · estilo 20%; validade é porta.
- O estudante faz ~30 conferências e um teste cego por rodada.
- Saída: plano de alocação, caderno em Markdown, gabarito comentado e caderno para imprimir.
- Dados brutos em `BANCAS/`, fora do git; método, perfis, ferramentas e agentes no git (`.claude/bancas/`, `.claude/agents/`).

## O que "treinar" significa aqui

Não há ajuste de pesos do modelo. O "modelo" de cada banca é um conjunto de artefatos versionados que o agente lê:
1. **Modelo de alocação** (Python): por tópico do edital, a probabilidade de cair, quantos itens e quais pontos.
2. **Perfis de nível e de estilo por formato** [R3-01]: CEBRASPE-C/E e CEBRASPE-ME (este a partir de 2024). O formato vem do edital.
3. **Esqueletos de itens** [R3-07]: molde, estrutura, operação de erro, extensão e onde fica o ponto decisivo, em vez de itens reais inteiros.
4. **Ficha de formato da banca** [R3-09], em JSON: tipos de item, moldes de comando, número de alternativas, combinações ("I e II, apenas"; "Apenas os itens…"; "Está correto o que se afirma APENAS em"), V/F, associação, lacunas, convenção de texto-base e regra de pontuação.

O pipeline é o mesmo para todas as bancas; o que muda é a ficha e os perfis. O rigor de ML está na divisão dos dados, na métrica, nas linhas de base e no aceite das mudanças.

## Dados: o que temos (números conferidos pelos revisores)

- Caderno TecConcursos "CEBRASPE - FISCAL - 4401": **2.000 de 4.401** itens (10 PDFs × 200, gabarito no fim de cada um), **1.149 C/E e 851 ME**, 51 cabeçalhos de prova.
- **Truncamento alfabético:** a impressão parou no começo de Direito Tributário. Faltam o resto de Tributário, Português, RLM, Estatística, Economia, TI e Legislação estadual/municipal.
  - **Atualização de 30/11/2026:** chegaram os PDFs 11 a 20, com os itens 2001 a 4000 na mesma ordenação (de Direito Tributário até o começo de TI: Economia, Estatística, Legislação Tributária Estadual/Municipal/Federal, Português, Matemática, Matemática Financeira e Raciocínio Lógico, entre outras). Faltam só os itens 4001 a 4401. Os números deste plano (formato, anos, cabeçalhos) valem para os 2.000 primeiros e serão refeitos na fase 1.
- **Mudança de formato:** 2020–2024 ≈ 1.149 C/E e 307 ME; 2025–2026 = 0 C/E e 544 ME. A ME também mudou:

  | ME | Até 2024 | 2025–2026 |
  |---|---|---|
  | Enunciado mediano | 159 caracteres | 273 caracteres |
  | Alternativa mediana | 54 caracteres | 128 caracteres |
  | Com contexto | 12% | 32% |
  | Correta é a mais longa | 20% | 35% |

  O C/E continua (o edital SEFAZ AL 2026 é C/E).
- **SEFAZ SE 2022:** 54 itens da objetiva + 137 do curso de preparação (salto de ids). Há também cargos não fiscais (médico, odontologia, psicologia...).
- Não há nenhuma anulada: o filtro do caderno as tirou, e provavelmente também as desatualizadas [R2-06].
- Há itens idênticos com ids diferentes entre cargos de um mesmo concurso; os cadernos de conhecimentos gerais são comuns [R1-03, R2-04].
- **Contaminação já existente:** os guias atuais (`.claude/questoes/guias*/`) leram provas de 2025–2026 (RJ, SE, RN, Porto Velho). O estudante já resolveu itens deste corpus: `bp/questoes.md` tem itens da SEFAZ RN 2026 [R1-02, N1].
- Já na base: caderno "Contabilidade" (4.000 itens: CEBRASPE 1.768, FGV 1.632, FCC 548), base para os perfis de Contabilidade de FGV e FCC.
- O CEBRASPE mantém, por concurso, edital, cadernos, gabarito definitivo e justificativas. O gabarito preliminar nem sempre fica no site.
- O PyMuPDF 1.27 já está instalado; numpy, scipy e sklearn não. Tudo cabe em Python puro.

## Dados: o que falta

- **Por concurso:** edital + retificações; caderno oficial de cada cargo; gabarito definitivo; justificativas. Cada item real é mapeado ao tópico do edital pelo anotador, com conferência.
- **Do estudante:**
  - o resto do caderno 4401 na **mesma ordenação** (Por Matéria e Assunto, itens 2001–4401), conferindo 4.401 ids únicos; se a impressão tiver de ser parcial, por prova ou por recência [R2-04];
  - os filtros usados no TecConcursos;
  - o % de acerto por questão, se a impressão permitir;
  - cadernos de outras bancas com os mesmos filtros.

## Processamento dos dados

- **Extração** [R2-01, R2-12]:
  - PyMuPDF `get_text("dict")`, separando os trechos pela fonte:

    | Fonte | Trecho |
    |---|---|
    | Tahoma-Bold 6,6 | URL da questão |
    | Tahoma 8,8 | Prova/matéria |
    | Tahoma 7,2 | Corpo |
    | Tahoma-Bold 7,2 | Rótulo |
    | ArialMT 8 | Rodapé |
    | Tahoma 6,1 | Fonte do texto-base |

  - A extração falha se alguma regra não valer: nº de URLs = nº de rótulos = nº de entradas do gabarito; rótulos contínuos entre os PDFs ordenados pelo primeiro rótulo; C/E ⇔ gabarito Certo/Errado; ME ⇔ a)–e) em ordem.
  - O pypdf fica só como conferência cruzada.
  - Teste de regressão: rodar nos 20 PDFs de `QUESTOES/` contra os ~1.700 itens já curados em `bp/` e `dre/`.
  - Imagens só por `extract_image`. Rodapé descartado; o id do caderno fica só no manifesto.
- **`provas.csv` curado** [R2-02], no git, sem texto de questão. Uma linha por cabeçalho e faixa de ids: slug, cargo, especialidade, etapa (objetiva ou curso de formação), código de aplicação, data de aplicação, fiscal s/n (decide o estudante) e divisão, **atribuída por concurso**. O script só aponta saltos de id e cabeçalhos novos; o estudante confirma.
- **Ids e esquema** [R2-04]:
  - id oficial `cebraspe:<slug>:<aplicação>:<caderno>:<nº>`, com `tec:<id>` como apelido;
  - `ocorrencias.jsonl` para itens comuns a vários cargos;
  - `textos_base.jsonl` com o rótulo oficial;
  - `bloco_id`;
  - hash do esqueleto do texto para deduplicar e para o cache;
  - anotações em formato longo (item, campo, valor, anotador, versão do codebook);
  - JSONL por etapa como fonte de verdade, SQLite só como índice.
- **Ligação TecConcursos ↔ caderno oficial** [R2-05]: alinhamento em ordem por programação dinâmica, com Jaccard de 5-gramas de caracteres do esqueleto. Acima de 0,90 aceita sozinho; entre 0,6 e 0,9 vai ao estudante; abaixo fica sem par. Compara também gabarito TecConcursos × definitivo.
- **Anuladas e alteradas** [R2-06] só da fonte oficial: gabarito definitivo + tabela das justificativas. A cobertura do TecConcursos × prova oficial, por prova e disciplina, serve de indicador de viés.
- **Leitor de edital** [R2-07, R3-03]:
  - Parser em Python, com regra de sequência da numeração para não confundir com "Lei nº 8.112/1990" ou "art. 5º".
  - Cada tópico é um trecho literal, com página e hash do PDF.
  - O quadro tem de bater com a soma dos itens oficiais.
  - Retificações entram como remendos versionados.
  - Extrai também a cláusula de corte normativo (lei e jurisprudência), a regra de pontuação e as normas citadas por tópico.
  - Um agente entra só no que sobrar. O estudante confere o JSON.
- **Campos em Python** [R2-08] (`features.py`): formato, letra, texto-base compartilhado, correta/incorreta/exceto, "hipotétic", R$, Lei nº, súmula/STF/STJ.
- **Anotador LLM** (modelo barato) só no semântico: tópico, ponto, fonte, tarefa, tipo de erro, dificuldade, `dependencia_do_caso` e o ponto de cada alternativa da ME [R3-02].
  - Lotes de 40 a 80 itens por prova × disciplina, só com a subárvore do edital.
  - A segunda passada usa lotes de outra composição.
  - Validação por esquema e cache.
- **Medidas de estilo** no caderno oficial, ou descontando o comando do bloco, porque o TecConcursos repete o comando e o passa ao singular [N2].
- **`inventario.py`** [R2-10] gera `inventario.md` com uma linha por prova: completude da tripla, pares, cobertura e status com motivo. Só prova completa entra no treino; a prontidão sai dessa tabela.
- **Reprodutibilidade** [R2-11]: `brutos/` imutável com `manifesto.jsonl` (sha256, URL, data de coleta, filtros); `derivados/` só escrito por script e refazível; `build.json`. Decisões humanas vão para `curadoria/`, no git, só com ids e hashes.
- **Privacidade** [R2-12]: `privacidade.py` a cada build e antes de cada commit (regex de CPF + tokens do nome com hash e sal). O nome nunca é gravado.

## Modelo de alocação

- **Camada canônica de tópicos** [R1-08 com R2-09], por matéria, semeada pelos assuntos do TecConcursos e comum entre bancas. Os tópicos de edital ligam-se a ela n:m, com pesos. A disciplina vem da posição no caderno oficial, nunca da matéria do TecConcursos.
- **Encolhimento Dirichlet hierárquico** (cargo → matéria → banca) no lugar do recuo por limiar. Os κ e a meia-vida da recência são escolhidos por verossimilhança em origem móvel. Cada prova tem peso total 1.
- **Tópico sem histórico** [R3-06]: covariáveis (norma nova ou recém-obrigatória até 24 meses antes do edital, legislação local, extensão do tópico, nº de itens da disciplina). Mais itens na disciplina significam mais profundidade, não mais amplitude.
- **Saída por tópico:** P(≥ 1 item), nº esperado com IC80, pontos mais prováveis e selo de confiança. O planejamento desce por disciplina → nº e tamanho dos blocos → pontos [R3-02]. A métrica conta itens.
- Medir a aderência do gerador ao plano.

## Geração (uso real e calibração)

1. **Edital → JSON** (árvore, quadro, cláusulas). O estudante confere.
2. **Dossiê normativo** [R3-03, N3, N4] em `BANCAS/normas/<norma>@<data>`, comum às bancas:
   - texto oficial na versão da data de corte, com, por dispositivo, as datas de publicação, entrada em vigor e produção de efeitos (ex.: LC 214/2025);
   - normas listadas expressamente no edital valem acima da regra de corte;
   - item de legislação só sai com âncora (artigo e trecho);
   - norma ou julgado posterior ao corte reprova o item;
   - se uma norma mudar depois, os itens ancorados nela ficam marcados para revisão.
3. **Previsão de alocação.** O estudante aprova antes da redação [R3-08].
4. **Fichas em Python** [R3-05], uma por item ou bloco: gabarito-alvo, letra, tipo de erro, molde, caso/cálculo, dificuldade e tamanho, sorteados do perfil do formato, sem repetir ponto. Um registro de pontos usados faz o segundo simulado do mesmo edital não repetir o primeiro.
5. **Redação** por disciplina, em subagentes paralelos, com 2–3 esqueletos e no máximo 1 item real de outra matéria [R3-07]. Os textos-base nascem de uma ficha de fatos, com rótulo no padrão da banca e a fonte "texto elaborado para este simulado", nunca uma URL. Os números vêm de um gerador Python consistente (débito = crédito, totais, datas) [R3-10].
6. **Verificação** (porta de validade, abaixo) + vazamento entre itens.
7. **Montagem** na ordem do quadro, com os blocos juntos: plano, Markdown, gabarito comentado e caderno para imprimir. Também: folha de respostas e correção em Python pela regra do edital (C/E desconta erro), desempenho por tópico ponderado pela previsão, JSON lateral por item e versão do perfil gravada [R3-08]. Cada etapa grava em disco (`plano.json`, `fichas.jsonl`, `itens.jsonl`), para regenerar só um bloco.

- **Casos-limite:** disciplina sem histórico; quadro só com totais (prever a divisão); banca indefinida (mistura de perfis, com aviso).
- **Banca nova:** ficha de formato + 50 itens anotados pelo melhor modelo e conferidos pelo estudante, na cota do anotador [R3-09].
- **Orçamento** [R3-11]: web só para item sem âncora; tokens, tempo e chamadas registrados, com teto por rodada.

## Métrica de semelhança

| Bloco (peso) | Como se mede |
|---|---|
| **Conteúdo (50%)** | **Alocação** [R1-01]: log-verossimilhança Dirichlet-multinomial das contagens reais, condicionada ao quadro, em bits por item ganhos sobre B0 e B2. Brier de P(≥ 1) e cobertura do IC80 como diagnóstico (mostrados ao estudante como confiança). JSD só descritivo. **Prova redigida:** Wasserstein em árvore (matéria > tópico > subtópico) na prova inteira. **Pontos** [R1-05, R3-02]: candidatos = mesmo tópico ∪ top-5 por TF-IDF de caracteres (recall ≥ 95% no ouro); juiz 0/1/2 de outra família ou configuração, com ordem sorteada; atribuição 1:1 (húngaro); recall e precisão de "mesmo ponto"; cada alternativa da ME pesa 1/k. |
| **Nível (30%)** | Distribuições de fonte, tarefa, caso, cálculo e dificuldade, por **anotação cega** de reais e gerados misturados, nunca pela ficha [R1-06, R3-05]. Dificuldade em escala contínua [R1-10, N6]: % de acerto ajustado pelo ano > teste de desempenho humano > pares do LLM por Bradley-Terry, calibrados por regressão isotônica; Wasserstein-1. Sem % de acerto, marcada "não calibrada". |
| **Estilo (20%)** | Por formato, no caderno oficial [N2]: % CERTO, tipos de erro, absolutos, texto-base compartilhado, tamanho, comando da ME. |
| **Validade (porta)** | [R3-04, R1-07]: (a) resolvedor cego 2×, com configurações diferentes; na ME julga cada alternativa como C/E e exige exatamente uma verdadeira. (b) "Advogado do recurso" com as causas de anulação tiradas das justificativas. (c) Contas refeitas em Python. (d) Cópia por n-gramas de caracteres do esqueleto contra o corpus de todas as bancas e contra os exemplos do prompt, com limiar calibrado por real × real descontando a letra de lei. As taxas também se medem nos reais anulados e alterados, para calibrar a porta. |

- **Normalização** [R1-01, N7]: piso = uniforme dentro do quadro. Teto de conteúdo = teto de ruído (reamostra multinomial do p ajustado), calculado **por formato**. Teto de nível e estilo = real × real da mesma banca e tipo de cargo. Bloco com teto − piso < 0,1 é "não informativo". A nota normalizada fica truncada em [−0,5; 1,5].
- **Validar a métrica antes de usar** [R1-07]: testes metamórficos em provas reais (trocar 0, 10, 25, 50 e 100% dos itens por outro tópico, outra dificuldade, % CERTO invertido ou outra banca; cada bloco cai monotonicamente só com a sua perturbação, Spearman ≥ 0,9). Duas linhas de base adversariais devem ser barradas: "acerta as marginais com conteúdo trivial" e "paráfrase da prova anterior". O revisor é medido pelo recall nos anulados oficiais.
- **Guardas fora do composto** [R1-09]: teste cego e de desempenho, nota do estudante, reprovação na porta, canários. Se o composto sobe e uma guarda cai mais que o seu δ_AA, a mudança é rejeitada.

## Conferências humanas

- **~30 por rodada** [C4]:
  - anotador: 15 (8 estratificados por formato × matéria + 4 de discordância entre duas configurações + 3 de teste-reteste) [R1-06, N5];
  - ouro do juiz: 15 pares, acumulando até ~150 [R1-05].
- Nas rodadas de banca nova, os 50 itens dela ocupam a cota do anotador.
- Ouro dividido em dev e congelado. Juiz só vale com κ ponderado ≥ 0,6. Campo com κ < 0,6 sai da métrica até ser consertado. Codebook congelado antes de anotar validação e teste.
- **Canários** em toda rodada (paráfrase = 2; outro ponto do mesmo tópico = 1; outro tópico = 0). Mais de 10% de canários errados descarta a rodada.
- **Teste-reteste:** se a concordância do estudante consigo mesmo cair, os rótulos e o teste cego daquela rodada perdem peso [N5].
- **Teste cego + desempenho na mesma sessão** [C1, R1-11, R3-12]:
  - pares real × gerado sobre o mesmo ponto, no mesmo leiaute, com a ordem sorteada;
  - só itens reais que o estudante não resolveu, excluindo pelo id os de `bp/`, `dre/` e `dfc/questoes.md` [N1];
  - o estudante resolve os dois itens com tempo, aponta o real e o motivo em código fechado (artificial, fácil demais, ambíguo, fora do edital);
  - ~20 pares por rodada, somando rodadas enquanto o detector estilométrico não acusar mudança de estilo;
  - meta ≥ 65 pares e ≥ 60 itens de cada lado, com IC; desempenho comparado de forma pareada;
  - detector estilométrico (regressão logística em Python puro), com meta AUC ≤ 0,60.

## Protocolo de validação

- **O concurso é a unidade** (todas as especialidades e etapas) na divisão, no bootstrap, no teto e no isolamento [R1-03].
- **Alocação:** origem móvel 2021–2025 (cada concurso previsto só com os anteriores); 2026 intocado.
- **ME** [C3]: análise de erro em SEFAZ RJ 2025; aceite em SEFAZ SE 2025 + as provas ME de 2022–2024 em origem móvel (nunca um concurso só); MTE reportado à parte (partida a frio); teste em 2026 (RN, PR, Porto Velho).
- **C/E:** origem móvel 2021–2024, com a redação nas dobras 2023 e 2024, e teste prospectivo na próxima prova C/E (ex.: SEFAZ AL 2026). Leave-one-out só como diagnóstico.
- As séries por formato são recalculadas sem o curso de preparação e sem os cargos não fiscais.
- **Linhas de base:**
  - B0: uniforme dentro do quadro;
  - B1: guias atuais, contaminados; refeitos "na data", só com fontes anteriores a 2025, ou excluídos das comparações de 2025–2026 [R1-02];
  - B2: prova anterior (a barra mínima de conteúdo);
  - as duas adversariais.
- **Aceite de mudanças** [R1-04, C2]:
  - Teste A/A no início de cada fase. Cada versão tem 1 geração completa + 2 parciais (~30% dos blocos, os mesmos blocos nas versões comparadas), que servem de A/A.
  - Se δ_AA > MDE, o número de gerações sobe até o teto do orçamento; bloco que ainda assim não chega fica só como diagnóstico.
  - Aceita se: Δ pareado > max(δ_AA, MDE); IC90 de bootstrap em dois estágios (concursos, gerações) > 0; mesmo sinal em todos os concursos com histórico.
  - Regra Ladder, réplica com gerações novas e orçamento de ~15 olhadas na validação por fase.
- **Anti-Goodhart** [R1-09]: análise de erro só nas dobras de treino (e em RJ 2025 para a ME); toda regra nova cita evidência em ≥ 2 concursos de treino; o gerador não lê `metrica.md`, os prompts do juiz nem `avaliacoes/`.
- **Vazamento e contaminação** [R2-03, R1-02, R3-07]:
  - `treino/` montado por dobra, só com concursos anteriores ao alvo; `reservado/` por concurso;
  - bloqueio de leitura (deny) na sessão de geração; gerar e avaliar em sessões separadas;
  - saídas congeladas por hash antes de abrir o reservado; transcript auditado;
  - web por lista de permissão (Planalto, Receita, STF/STJ, CPC/CFC, Diários Oficiais), com log auditado;
  - sonda de memorização por concurso: concurso que o modelo "lembra" sai do teste;
  - o concurso-alvo inteiro fica fora dos exemplos e das estatísticas.
- **Aceite para produção:** teste prospectivo com prova posterior ao corte do modelo, congelada por sha256 num commit datado antes da aplicação.
- **Registro** [R1-12, R2-11]: `runs.jsonl`, só com ids. Cada linha traz:
  - commit e sha256 dos artefatos e prompts;
  - modelo e esforço de cada agente;
  - dobra, concursos e número de gerações;
  - notas por concurso × bloco × geração;
  - tokens;
  - hipótese escrita antes de rodar e decisão;
  - o hash do `build.json`.

  `experimentos.md` é gerado a partir dele. O teste fica numa lista com hash e um contador de aberturas que deve terminar em 1. Trocar o modelo de um agente cria nova linha de base.

## Viés e controle

| Viés | Controle |
|---|---|
| Truncamento alfabético | Só caderno completo |
| Curso de formação e cargos não fiscais | `provas.csv` |
| Prova sobrerrepresentada | Peso 1 por prova |
| Mudança de formato | Perfis por formato; validação por formato |
| Recência | Meia-vida estimada |
| Nível do cargo | Estrato hierárquico |
| Anotador e juiz | Ouro, κ, canários, dupla passada com lotes diferentes |
| Estudante que aprende | Teste-reteste |
| % de acerto pela idade do item | Ajuste por ano |

## Fases e prontidão

0. Planejamento (agora).
1. Coleta e inventário.
2. Estruturação (extração, `provas.csv`, ligação, editais, dossiê) e validação da métrica (testes metamórficos).
3. Anotação + codebook.
4. Análise exploratória (só descritiva).
5. Treino (perfis v1).
6. Calibração.
7. Teste final.
8. Produção + aprendizado contínuo: cada prova nova entra primeiro como teste prospectivo, depois como treino.

**Prontidão por banca** (proposta), decidida pelo `inventario.md`: ≥ 10 provas fiscais completas com edital (2–3 reservadas ao teste); caderno completo; perfil próprio de banca × matéria só quando o encolhimento indicar dados suficientes.

## Estrutura de pastas

```
BANCAS/                                fora do git
  LEIA-ME.txt
  normas/<norma>@<data>/               dossiê normativo comum às bancas
  CEBRASPE/
    brutos/                            imutável; manifesto.jsonl
      cadernos/                        PDFs TecConcursos (o 4401 vem para cá na fase 1)
      concursos/<slug>/                edital, retificações, cadernos oficiais, gabarito definitivo, justificativas
    derivados/                         só scripts escrevem; build.json
      itens, ocorrencias, textos_base, features, anotacoes (.jsonl), editais/<slug>.json
      treino/<dobra>/                  visão por dobra
      reservado/<slug>/                validação e teste
    geradas/<rodada>/<slug>/           plano.json, fichas.jsonl, itens.jsonl, prova.md, gabarito.md, caderno.html
    avaliacoes/                        runs.jsonl, relatórios
.claude/bancas/                        no git
  plano.md
  codebook.md, metrica.md, protocolo.md
  topicos/<materia>.jsonl              camada canônica
  ferramentas/*.py                     extrair_caderno, extrair_prova, ler_edital, features, alinhar, montar_treino, alocacao, perfil, fichas, metricas, inventario, privacidade
  cebraspe/
    provas.csv, ficha-formato.json, inventario.md
    curadoria/                         decisões humanas (só ids, decisões e hashes)
    perfil-ce.md, perfil-me.md, alocacao.json, esqueletos.md, experimentos.md
.claude/agents/                        leitor-de-edital, anotador-bancas, gerador-cebraspe, resolvedor-bancas, advogado-do-recurso, avaliador-bancas
```

As pastas são criadas **conforme o uso**, não antes [R2-11].

## Decisões abertas

- **Teste-reteste do ouro do juiz** (2 a 1): os Revisores 1 e 3 querem 5 itens fixos (3 do anotador + 2 pares do ouro); o Revisor 2, só os 3 do anotador. Os três concordam com os 3 do anotador. Falta o estudante decidir se 2 dos 15 pares do ouro também viram teste-reteste.
- **Pesos internos de cada bloco** (ex.: alocação × pontos dentro de "conteúdo"): fixar na fase 2, com os testes metamórficos.

## Execução após a aprovação (só isto)

1. Salvar este plano em `.claude/bancas/plano.md`.
2. Criar `BANCAS/LEIA-ME.txt`, descrevendo a estrutura acima, sem criar as subpastas (elas nascem conforme o uso).
3. Acrescentar `BANCAS/` ao `.gitignore`.

Nada além: não mover os PDFs, não baixar, não extrair, não criar agentes nem scripts, não anotar, não treinar. Commit só se o estudante pedir (mensagem `Agentes de banca — ...`, sem mudar a versão da base).

## Verificação

- `git status` mostra só `.gitignore` e `.claude/bancas/plano.md`; `BANCAS/` não aparece.
- Os 10 PDFs continuam em `Feature Fixação/agentes-de-questoes/`, intactos.
- `BANCAS/` contém só o `LEIA-ME.txt`.
