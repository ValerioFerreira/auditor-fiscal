# Questões de múltipla escolha — Transações e Propriedades ACID
<!-- cobertura
Conceito = 089e5db2b9
ACID = 79144fb929
Pegadinhas = e14a250512
Referência = e5d02f97e9
-->

## M001 · fácil · CEBRASPE · Conceito
Acerca do conceito de transação em bancos de dados, assinale a opção correta.

- A) Transação corresponde a um único comando SQL, não podendo reunir mais de uma operação sobre os dados.
- B) Transação é unidade lógica de trabalho que pode envolver uma ou mais operações de acesso e modificação de dados.
- C) Transação é o conjunto de permissões concedidas a um usuário para acessar e modificar os dados do banco.
- D) Transação abrange apenas operações de consulta, ficando as modificações de dados fora de seu alcance.
- E) Transação é a cópia de segurança periódica do banco, usada para restaurar os dados após falhas.
- Gabarito: B
- Comentário: Transações são unidades lógicas de trabalho que envolvem uma ou mais operações de acesso e modificação de dados, executadas de modo que o sistema mantenha a consistência e a integridade. Podem reunir várias operações (A) e incluem modificações (D); conjunto de permissões é o papel, ou role (C); e cópia de segurança é backup, técnica ligada à durabilidade (E).

## M002 · médio · FGV · Conceito
Em um sistema de arrecadação, a baixa de uma guia de recolhimento exige duas operações em uma mesma transação: registrar o pagamento na conta do contribuinte e quitar o débito correspondente. Após a primeira operação, ocorre uma falha que impede a segunda.

Considerando o modo de término das transações e as propriedades ACID, assinale a afirmativa correta.

- A) A transação termina com COMMIT, que confirma o pagamento registrado e deixa a quitação pendente.
- B) A transação termina com COMMIT parcial, que mantém gravada apenas a operação concluída com êxito.
- C) A transação termina com ROLLBACK, mas o pagamento permanece registrado, em razão da durabilidade.
- D) A transação permanece aberta até que o isolamento conclua a quitação em nova execução simultânea.
- E) A transação termina com ROLLBACK, e o banco volta ao estado anterior, conforme a atomicidade.
- Gabarito: E
- Comentário: Havendo falha, a transação termina com ROLLBACK e o banco volta ao estado anterior ao início da transação; pela atomicidade ("tudo ou nada"), não podem ficar gravadas só as operações já executadas. O COMMIT confirma transação concluída com sucesso (A e B); a durabilidade protege apenas transação confirmada (C); e o isolamento trata da não interferência entre transações simultâneas (D).

## M003 · médio · FGV · ACID
Relacione cada propriedade das transações à garantia que ela oferece.

1. Atomicidade

2. Consistência

3. Isolamento

4. Durabilidade

( ) Transações executadas simultaneamente não colidem nem interferem umas nas outras.

( ) Uma vez concluída com sucesso, a transação não se perde mais.

( ) A transação é executada por completo ou não é executada.

( ) Após a transação, o banco permanece em estado válido e coerente.

Assinale a opção que apresenta a sequência correta, de cima para baixo.

- A) 3 – 4 – 1 – 2.
- B) 1 – 4 – 3 – 2.
- C) 3 – 2 – 1 – 4.
- D) 2 – 4 – 1 – 3.
- E) 3 – 4 – 2 – 1.
- Gabarito: A
- Comentário: A não interferência entre transações simultâneas é o isolamento (3); a permanência da transação concluída é a durabilidade (4); o "tudo ou nada" é a atomicidade (1); e o estado válido e coerente ao fim da transação é a consistência (2). A sequência é 3 – 4 – 1 – 2.

## M004 · fácil · CEBRASPE · ACID
Assinale a opção que apresenta corretamente as propriedades representadas pelo acrônimo ACID.

- A) atomicidade, consistência, integridade e disponibilidade
- B) atomicidade, concorrência, isolamento e durabilidade
- C) atomicidade, consistência, isolamento e durabilidade
- D) autonomia, consistência, isolamento e disponibilidade
- E) atomicidade, consistência, integridade e durabilidade
- Gabarito: C
- Comentário: ACID reúne atomicidade, consistência, isolamento e durabilidade. Integridade (A e E) e concorrência (B) dão nome a subsistemas do SGBD (controle de integridade, controle de concorrência), não a propriedades do acrônimo; disponibilidade e autonomia (A e D) também não o integram.

## M005 · médio · CEBRASPE · Como cada propriedade é obtida
Com relação ao isolamento das transações, assinale a opção correta.

- A) O isolamento exige que as transações sejam executadas uma de cada vez, em fila, sem nenhuma simultaneidade.
- B) O isolamento é obtido por meio de logs e checkpoints, que registram as alterações para refazê-las após falhas.
- C) O isolamento garante que a transação seja executada por completo ou não seja executada.
- D) O isolamento faz o efeito final de transações concorrentes equivaler ao de uma execução serial.
- E) O isolamento é assegurado pelo subsistema de recuperação, o mesmo responsável pela durabilidade.
- Gabarito: D
- Comentário: Pelo isolamento, o efeito final de transações concorrentes é igual ao de uma execução serial (serialização lógica): as transações rodam ao mesmo tempo, e só o resultado equivale ao de uma após a outra, por isso A está errada. Logs e checkpoints servem à durabilidade (B); o "tudo ou nada" é a atomicidade (C); e o isolamento cabe ao subsistema de controle de concorrência (E).

## M006 · difícil · FGV · Como cada propriedade é obtida
Um SGBD adotado pela Secretaria de Fazenda do Estado Delta emprega diversos mecanismos para assegurar as propriedades das transações.

Analise as afirmativas a seguir.

I. O uso de bloqueios, de controle de concorrência otimista e de versão múltipla de dados (MVCC) está associado ao isolamento.

II. Logs, checkpoints, backups automáticos e replicação de dados são técnicas associadas à durabilidade.

III. O padrão SQL admite apenas a execução serializável, vedando níveis de isolamento mais fracos que a serialização.

Está correto o que se afirma em

- A) I, apenas.
- B) II, apenas.
- C) III, apenas.
- D) I e II, apenas.
- E) I, II e III.
- Gabarito: D
- Comentário: I está correta: bloqueios, controle otimista e MVCC são técnicas de isolamento. II está correta: logs, checkpoints, backups automáticos e replicação de dados servem à durabilidade. III está errada: o padrão SQL admite níveis de isolamento mais fracos que a serialização, como read uncommitted, read committed e repeatable read, além do serializable.

## M007 · médio · FGV · ACID
Às 17h, a transação que registrou a quitação de um parcelamento na Secretaria de Fazenda do Estado Ômega foi confirmada com COMMIT. Minutos depois, uma queda de energia desligou o servidor do banco de dados. Ao ser reiniciado, o sistema exibia a quitação devidamente registrada.

Assinale a opção que indica a propriedade das transações ilustrada por essa situação.

- A) Atomicidade, pois a transação foi executada por completo antes da queda de energia.
- B) Consistência, pois o banco voltou a um estado válido após a reinicialização do servidor.
- C) Isolamento, pois a falha não interferiu nas demais transações executadas ao mesmo tempo.
- D) Serialização, pois o efeito final equivale ao de uma execução das transações em fila.
- E) Durabilidade, pois a transação confirmada não se perde, mesmo diante de falha posterior.
- Gabarito: E
- Comentário: A durabilidade garante que, uma vez concluída com sucesso, a transação não se perca mais, ainda que o sistema falhe depois. A situação não trata do "tudo ou nada" (A), da validade do estado do banco (B) nem da interferência entre transações simultâneas (C); e serialização não é propriedade do acrônimo ACID, mas o efeito buscado pelo isolamento (D).

## M008 · difícil · CEBRASPE · ACID
Em um banco de dados, uma regra de integridade impede que o saldo de parcelamento de um contribuinte fique negativo. Uma transação composta de duas operações seria executada por completo, mas o resultado final deixaria o saldo negativo, razão pela qual foi cancelada pelo SGBD. A propriedade que fundamenta o cancelamento é a

- A) atomicidade, porque a transação seria executada apenas parcialmente.
- B) durabilidade, porque o resultado não poderia ser recuperado após falha.
- C) consistência, porque o banco deve permanecer em estado válido após a transação.
- D) isolamento, porque a transação interferiria em outras executadas simultaneamente.
- E) serialização, porque as duas operações deveriam ser executadas em fila.
- Gabarito: C
- Comentário: A consistência garante que, após a transação, o banco continue em estado válido e coerente, com o cancelamento da operação caso isso não se verifique. A transação seria executada por completo, o que afasta a justificativa de A; não houve falha nem confirmação (B) nem concorrência com outras transações (D); e serialização não é propriedade ACID (E).

## M009 · fácil · FGV · ACID
Os subsistemas do SGBD responsáveis pelo isolamento e pela durabilidade das transações são, respectivamente, o de

- A) recuperação e o de controle de concorrência.
- B) controle de concorrência e o de recuperação.
- C) controle de integridade e o de recuperação.
- D) controle de transações e o de controle de integridade.
- E) controle de concorrência e o de controle de integridade.
- Gabarito: B
- Comentário: O isolamento cabe ao subsistema de controle de concorrência, e a durabilidade, ao subsistema de recuperação, atribuições pacíficas entre os autores. A alternativa A inverte os subsistemas; o controle de integridade (C, D e E) é associado à consistência, e não ao isolamento nem à durabilidade.

## M010 · difícil · CEBRASPE · Como cada propriedade é obtida
Assinale a opção que apresenta somente níveis de isolamento previstos no padrão SQL.

- A) read uncommitted, read committed, repeatable read e serializable
- B) read uncommitted, read committed, checkpoint e serializable
- C) read committed, repeatable read, rollback e serializable
- D) read uncommitted, optimistic read, repeatable read e serializable
- E) read committed, repeatable read, multiversion read e serializable
- Gabarito: A
- Comentário: O padrão SQL prevê os níveis read uncommitted, read committed, repeatable read e serializable. Checkpoint é técnica de durabilidade (B); rollback é o término de transação que falhou (C); e controle otimista e versão múltipla de dados (MVCC) são técnicas de obtenção do isolamento, e não níveis do padrão (D e E).

## M011 · fácil · CEBRASPE · Conceito
Com relação ao término das transações, assinale a opção correta.

- A) O COMMIT indica que a transação foi concluída com sucesso e confirma as suas alterações.
- B) O COMMIT indica falha na transação e devolve o banco ao estado anterior ao seu início.
- C) O ROLLBACK mantém gravadas as operações já concluídas e descarta apenas a que falhou.
- D) O ROLLBACK confirma as alterações da transação concluída com sucesso, tornando-as definitivas.
- E) O COMMIT e o ROLLBACK equivalem-se, pois ambos tornam definitivas as alterações efetuadas.
- Gabarito: A
- Comentário: A transação termina com COMMIT, quando foi concluída com sucesso e suas alterações são confirmadas, ou com ROLLBACK, quando houve falha e o banco volta ao estado anterior ao início da transação. B e D invertem os comandos; o ROLLBACK desfaz toda a transação, e não só a operação que falhou (C); e os dois comandos têm efeitos opostos (E).
