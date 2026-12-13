# Transações e Propriedades ACID

## Conceito

- **Transações de BD** são **unidades lógicas de trabalho** que envolvem **uma ou mais operações de acesso e modificação de dados**, executadas de forma que o sistema **mantenha a consistência e a integridade** das informações.
- Terminam de dois modos: **COMMIT** (a transação foi **concluída com sucesso** e suas alterações são **confirmadas**) ou **ROLLBACK** (houve **falha** e o banco **volta ao estado anterior** ao início da transação).

## ACID

| Propriedade | O que garante | Responsável |
|---|---|---|
| **Atomicidade** | Que a operação seja **executada por completo, ou não executada** ("tudo ou nada"), mantendo os dados **precisos e em conformidade com as regras** (efeito do "tudo ou nada": nenhuma transação fica pela metade; a obediência às regras de integridade é, em si, a **consistência**) | **Subsistema de controle de transações** |
| **Consistência** | Que, **após a transação**, o banco continue em um **estado válido, coerente**, **cancelando a operação** caso isso não se verifique | **Subsistema de controle de integridade** |
| **Isolamento** | Que transações **não colidam nem interfiram** umas nas outras quando **executadas simultaneamente** | **Subsistema de controle de concorrência** |
| **Durabilidade** | Que, **uma vez concluída com sucesso**, a transação **não se perca mais** | **Subsistema de recuperação** |

### Como cada propriedade é obtida

- **Isolamento:** técnicas como **bloqueios**, **controle de concorrência otimista** e **versão múltipla de dados (MVCC)**, de forma que o **efeito final de transações concorrentes** (simultâneas) seja **igual ao de uma execução serial** (**serialização lógica**). As transações rodam ao mesmo tempo; só o **resultado** equivale ao de uma após a outra. O padrão SQL define quatro **níveis de isolamento**: três mais fracos que a serialização (*read uncommitted*, *read committed*, *repeatable read*) e o próprio *serializable*.
- **Durabilidade:** **logs**, **checkpoints**, **backups automáticos** e **replicação de dados** (redundância em cópias sincronizadas).

### Divergência entre autores sobre os responsáveis

- A atribuição acima segue uma das classificações usadas em concursos. **Elmasri e Navathe** atribuem a **atomicidade** ao **subsistema de recuperação** (o mesmo da durabilidade) e a **consistência** aos **programadores** ou ao **módulo do SGBD que impõe as restrições de integridade**; **Silberschatz** atribui a consistência ao **programador da aplicação** e a atomicidade ao **componente de gerenciamento de transações**. Isolamento (**controle de concorrência**) e durabilidade (**recuperação**) são pacíficos.

## Pegadinhas

- "A atomicidade garante que transações executadas ao mesmo tempo não interfiram umas nas outras" → **ERRADO** (isso é o isolamento).
- "Pelo isolamento, as transações devem ser executadas uma de cada vez, em fila" → **ERRADO** (rodam concorrentemente; o efeito final equivale ao de uma execução serial).
- "Pela durabilidade, as alterações de uma transação confirmada persistem mesmo diante de falhas posteriores do sistema" → **CERTO**.
- "O ROLLBACK confirma definitivamente as alterações da transação" → **ERRADO** (desfaz; quem confirma é o COMMIT).
- "Se uma das operações da transação falhar, as que já foram executadas permanecem gravadas" → **ERRADO** (atomicidade: tudo ou nada).
- "A durabilidade é garantida pelo subsistema de controle de concorrência" → **ERRADO** (subsistema de recuperação).

## Referência

- ELMASRI, R.; NAVATHE, S. *Sistemas de Banco de Dados*; SILBERSCHATZ, A.; KORTH, H.; SUDARSHAN, S. *Sistema de Banco de Dados*.

## Relações com outros assuntos

- Suporte a transações como vantagem da abordagem de BD → `conceitos-basicos-de-banco-de-dados.md`
- DBA e a garantia do ACID → `papeis-e-usuarios-do-banco-de-dados.md`
- Bancos NoSQL e a flexibilização do ACID → `classificacao-dos-sgbd.md`

## Mapa mental

- Transação
  - Unidade lógica de trabalho
  - COMMIT confirma; ROLLBACK desfaz
- Atomicidade
  - Tudo ou nada
  - Controle de transações
- Consistência
  - De um estado válido para outro
  - Controle de integridade
- Isolamento
  - Concorrentes sem interferência; efeito serial
  - Bloqueios, otimista, MVCC
- Durabilidade
  - Confirmada, não se perde
  - Logs, checkpoints, backups, replicação
