---
name: guruja-bizus
description: Baixa os bizus (resumos sintéticos) das atividades de Teoria de uma meta do Guruja (portal.guruja.com.br) e os junta, na literalidade, ao resumo sintético da matéria no site Missão Fiscal. Use quando o usuário pedir "puxe o Guruja", "baixe os bizus da meta N" ou algo equivalente.
---

# Bizus do Guruja → resumo sintético

Os bizus vão **na literalidade**: não se modificam, não se corrigem, não se comentam e não se confere o conteúdo. Só se garante que a cópia é idêntica à página (hash). As imagens vêm junto (embutidas como `data:` no HTML), sem perguntar. Regras completas no `CLAUDE.md` (item **Guruja**).

## Antes de começar
1. Veja em `ESTUDOS/_CONTROLE/guruja.md` o que já veio (a coluna de origem tem a meta e o id da atividade). Atividade listada não se importa de novo.
2. Abra o Guruja no navegador do app (`mcp__Claude_Browser__*`). O usuário entra na conta; **nunca digite a senha**. Se aparecer a tela de login, peça para ele entrar.
3. Importe **todos** os bizus de Teoria da meta, concluída ou não (uma meta não ganha bizus depois; os novos vêm na meta seguinte).

## Navegação
Menu lateral **Arquivo** → a meta → lista de atividades. Interessam só as de **Teoria**. Clicar no título abre um modal (a URL ganha `targetActivityId=<id>&activityIndex=<n>`); nele, a aba **Bizu**. O texto é o `body` do **último `<iframe>`** do modal.

## Para cada atividade de Teoria
1. `Escape` fecha o modal anterior; `find` com o título da atividade; clique.
2. `find "Bizu"` e clique no primeiro resultado (o `generic "Bizu"`, que é a aba); espere ~2 s.
3. Rode o conteúdo de `capturar.js` (nesta pasta) em `javascript_tool`. O retorno é grande de propósito: a ferramenta o grava num arquivo em `tool-results/` e diz o caminho. Não leia nem redigite o HTML.
4. Na raiz do projeto:
   ```
   python -I .claude/skills/guruja-bizus/importar.py "<caminho do tool-result>" "<Matéria>" "Meta N · Teoria · <título> (atividade <id>) · Bizu"
   ```
   O script confere o hash (sai sem gravar se não bater), salva a próxima parte com `gerar.py --importar-html` (que também recusa gravar se alguma palavra se perder) e registra a origem em `guruja.md`.

## Disciplinas (sigla do Guruja → matéria do site)
DCON → Direito Constitucional · DADM → Direito Administrativo · DTRIB → Direito Tributário · PORT → Língua Portuguesa · CTBGA → Contabilidade Geral e Avançada · TINFO → Tecnologia da Informação. Sigla nova: pergunte ao usuário. Matéria nova: pasta `ESTUDOS/<Matéria>/Resumo Sintético/` com o `LEIA-ME.txt` (copie o de outra matéria e troque o nome) e sigla e cor em `MATERIAS`, no início de `gerar.py`.

## Depois
- Atribua cada parte nova à aula certa em `ESTUDOS/_CONTROLE/aulas-estrategia.md` (`- Sintético: <Matéria>, parte NN`). Só as matérias com lista de aulas no arquivo; dúvida: pergunte.
- **Tecnologia da Informação:** o ciclo atual do Guruja cobre só as aulas 02 (Conceitos Básicos de Bancos de Dados), 03 (Modelagem Conceitual), 04 (Modelagem Lógica), 05 (Normalização), 06 (Noções de SQL), 07 (DW e BI), 08 (Modelagem Multidimensional), 11 (Noções de Big Data), 12 (Soluções de Big Data), 13 (NoSQL) e 36 (Computação em Nuvem). Atribua os bizus de TI a uma delas de preferência; aula fora desse rol só se nenhuma delas couber.
- `python sistema/gerar.py` sem avisos, `_CONTROLE` com versão nova, página privada republicada e commit, como no fechamento de sessão do `CLAUDE.md`.
