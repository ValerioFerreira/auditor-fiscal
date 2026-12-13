# Questões turbo — Transações e Propriedades ACID
<!-- cobertura
Conceito = 089e5db2b9
ACID = 79144fb929
Pegadinhas = e14a250512
Referência = e5d02f97e9
-->

## Q001 · fácil · Conceito
Transação de banco de dados é unidade lógica de trabalho que pode englobar uma única operação ou várias operações de acesso e de modificação de dados, executadas de modo a preservar a consistência e a integridade das informações.
- Gabarito: CERTO
- Comentário: Transações são unidades lógicas de trabalho com uma ou mais operações de acesso e modificação de dados, executadas de forma que o sistema mantenha a consistência e a integridade das informações.

## Q002 · médio · Conceito
Em uma transação que debitaria R$ 500,00 da conta A e creditaria o mesmo valor na conta B, ocorreu falha logo após o débito. Nessa situação, a transação será encerrada por ROLLBACK, e o banco de dados retornará ao estado anterior ao início da transação, desfazendo-se o débito.
- Gabarito: CERTO
- Comentário: Havendo falha, a transação termina em ROLLBACK, e o banco volta ao estado anterior ao seu início. É a aplicação prática do "tudo ou nada" da atomicidade.

## Q003 · fácil · Conceito
Concluída com êxito, a transação tem suas alterações efetivadas pelo comando ROLLBACK, reservando-se o COMMIT às hipóteses de falha.
- Gabarito: ERRADO
- Comentário: É o inverso: o COMMIT indica que a transação foi concluída com sucesso e confirma suas alterações; o ROLLBACK é usado quando há falha e faz o banco voltar ao estado anterior ao início da transação.

## Q004 · médio · ACID
Em um sistema de emissão de guias de recolhimento, a garantia de que a guia nunca seja gravada sem o respectivo lançamento a que se refere, ocorrendo ambas as gravações ou nenhuma delas, decorre da propriedade de isolamento.
- Gabarito: ERRADO
- Comentário: "Ambas ou nenhuma" é a lógica do "tudo ou nada", própria da atomicidade. O isolamento garante que transações executadas simultaneamente não colidam nem interfiram umas nas outras.

## Q005 · médio · ACID
De acordo com a propriedade da consistência, ao término da transação o banco de dados deve encontrar-se em estado válido e coerente; caso isso não se verifique, a operação é cancelada.
- Gabarito: CERTO
- Comentário: A consistência garante que, após a transação, o banco continue em um estado válido e coerente, cancelando-se a operação se isso não ocorrer.

## Q006 · fácil · ACID
Uma transação de pagamento foi confirmada e, instantes depois, o servidor sofreu queda de energia; após o reinício, o pagamento continuava registrado no banco de dados. Esse comportamento decorre da propriedade de durabilidade.
- Gabarito: CERTO
- Comentário: Pela durabilidade, uma vez concluída com sucesso, a transação não se perde mais, nem diante de falhas posteriores.

## Q007 · fácil · ACID
O acrônimo ACID designa as propriedades de atomicidade, consistência, integridade e durabilidade das transações.
- Gabarito: ERRADO
- Comentário: A letra I corresponde ao isolamento, e não à integridade. As propriedades são atomicidade, consistência, isolamento e durabilidade.

## Q008 · médio · ACID
Atribui-se ao subsistema de controle de concorrência a garantia do isolamento, e ao subsistema de recuperação, a garantia da durabilidade das transações.
- Gabarito: CERTO
- Comentário: Isolamento (controle de concorrência) e durabilidade (recuperação) são atribuições pacíficas entre os autores. A divergência doutrinária recai sobre os responsáveis pela atomicidade e pela consistência.

## Q009 · difícil · Como cada propriedade é obtida
Duas transações, T1 e T2, foram executadas concorrentemente, com suas operações intercaladas. Ainda que o estado final do banco seja idêntico ao que se obteria executando T1 por inteiro e, depois, T2, houve violação do isolamento, pois as transações não foram processadas em sequência.
- Gabarito: ERRADO
- Comentário: O isolamento não exige execução em fila. As transações podem rodar ao mesmo tempo; basta que o efeito final seja igual ao de uma execução serial (serialização lógica).

## Q010 · médio · Como cada propriedade é obtida
Bloqueios, controle de concorrência otimista e controle por múltiplas versões dos dados (MVCC) são técnicas empregadas para assegurar o isolamento entre transações.
- Gabarito: CERTO
- Comentário: Essas técnicas fazem com que o efeito final de transações concorrentes seja igual ao de uma execução serial, o que caracteriza o isolamento.

## Q011 · médio · Como cada propriedade é obtida
Logs e checkpoints são mecanismos voltados precipuamente à garantia do isolamento, ao passo que a replicação de dados em cópias sincronizadas se presta a assegurar a atomicidade das transações.
- Gabarito: ERRADO
- Comentário: Logs, checkpoints, backups automáticos e replicação de dados são meios de garantir a durabilidade. O isolamento se obtém com bloqueios, controle otimista e MVCC.

## Q012 · difícil · Como cada propriedade é obtida
O padrão SQL admite níveis de isolamento menos rigorosos que a serialização, como read uncommitted e read committed, de modo que nem toda configuração de isolamento assegura que o resultado de transações concorrentes equivalha ao de uma execução serial.
- Gabarito: CERTO
- Comentário: Além do serializable, o padrão SQL prevê níveis mais fracos que a serialização (read uncommitted, read committed e repeatable read). Neles, a equivalência a uma execução serial não é garantida.

## Q013 · difícil · Conceito
Uma transação pode encerrar-se com êxito parcial, hipótese em que o COMMIT confirma apenas as operações bem-sucedidas, e o ROLLBACK desfaz somente as que falharam.
- Gabarito: ERRADO
- Comentário: A transação termina de dois modos: COMMIT, quando concluída com sucesso, ou ROLLBACK, quando há falha, com o retorno do banco ao estado anterior ao início da transação. Não existe êxito parcial: pela atomicidade, ou tudo é executado, ou nada.
