# Relatório de exemplo — `/auditar-solidity CofreExemplo.sol`

Auditoria assistida educacional. O contrato é deliberadamente vulnerável e não deve ser implantado.

## 1. Sumário executivo

`CofreExemplo.sol` combina funções de token estilo ERC-20 com um cofre em ether. A revisão estática encontrou falhas críticas de reentrância e de mint irrestrito, além de autenticação por `tx.origin`, retirada de taxas sem dono, aritmética em `unchecked` e preço de lastro constante. Qualquer uso fora de sala de aula é inadequado.

## 2. Escopo e limitações

- Arquivo: `examples/auditoria-contrato-erc20/CofreExemplo.sol`
- Método: leitura estática assistida, sem fuzzing, sem execução simbólica e sem prova formal
- Rede: nenhuma implantação foi feita
- O relatório não substitui auditoria profissional independente

## 3. Visão do contrato

O contrato declara nome, símbolo e decimais, controla `dono` e `pausado`, e mantém `saldos`. Há depósito e saque em ether, mint, transferência e uma função de “lastro” que devolve constante `1`.

## 4. Tabela de achados

| ID | Severidade | Título |
| --- | --- | --- |
| ACH-01 | Crítica | Reentrância em `sacar` |
| ACH-02 | Crítica | `emitir` sem controle de acesso |
| ACH-03 | Alta | `sacarTaxas` sem restrição ao dono |
| ACH-04 | Alta | Autenticação de `pausar` com `tx.origin` |
| ACH-05 | Alta | Overflow em `creditarSemChecagem` |
| ACH-06 | Média | Preço de lastro constante, inadequado para RWA |
| ACH-07 | Baixa | `aprovar` sem evento e padrão approve race |
| ACH-08 | Informativa | Funções de token não seguem a interface ERC-20 completa |

## 5. Detalhamento

### ACH-01 — Crítica — Reentrância em `sacar`

- **Trecho:** envio `msg.sender.call{value: valor}` ocorre antes de `saldos[msg.sender] -= valor`.
- **Impacto:** o destinatário pode reentrar e sacar repetidamente enquanto o saldo antigo ainda vale.
- **Pré-condição:** atacante controla contrato com `receive`/`fallback` e possui saldo.
- **Recomendação:** aplicar checks-effects-interactions, zerar ou reduzir o saldo antes da chamada externa e considerar `ReentrancyGuard`.

### ACH-02 — Crítica — Mint irrestrito

- **Trecho:** `emitir` é `external` e não verifica `msg.sender`.
- **Impacto:** qualquer conta infla o próprio saldo e o suprimento.
- **Recomendação:** restringir a papel de emissor, emitir evento e documentar a política de lastro se o token for RWA.

### ACH-03 — Alta — Taxas sacáveis por qualquer conta

- **Trecho:** `sacarTaxas` não compara `msg.sender` com `dono`.
- **Impacto:** o ether acumulado em `receive` pode ser drenado.
- **Recomendação:** `require(msg.sender == dono)` ou controle de papéis; validar `destino != address(0)`.

### ACH-04 — Alta — `tx.origin`

- **Trecho:** `pausar` usa `tx.origin == dono`.
- **Impacto:** phishing de transação via contrato intermediário.
- **Recomendação:** autenticar com `msg.sender` e, se houver governança, usar papéis explícitos.

### ACH-05 — Alta — `unchecked`

- **Trecho:** `creditarSemChecagem` soma saldo e suprimento dentro de `unchecked`.
- **Impacto:** overflow silencioso distorce saldos.
- **Recomendação:** remover `unchecked` ou provar matematicamente o limite e cobrir com testes.

### ACH-06 — Média — Oráculo ausente

- **Trecho:** `valorLastroEmReais` devolve `1`.
- **Impacto:** qualquer fluxo de RWA que confie nesse valor fica desancorado do mundo real.
- **Recomendação:** oráculo com heartbeat, decimals explícitos e pausa se o preço estiver stale. Fora de RWA, remover a função.

### ACH-07 — Baixa — Aprovação

- **Trecho:** `aprovar` grava allowance sem evento.
- **Impacto:** menor transparência e risco clássico de corrida em alteração de allowance.
- **Recomendação:** emitir evento e documentar o padrão de zerar antes de redefinir.

### ACH-08 — Informativa — Interface incompleta

Faltam `transferFrom`, `allowance` pública no formato ERC-20 e eventos `Approval`. Aceitável em cofre didático, inadequado se o objetivo for interoperar como ERC-20.

## 6. Checklist

| Item | Resultado |
| --- | --- |
| Reentrância | achado |
| Controle de acesso / `tx.origin` | achado |
| Funções privilegiadas | achado |
| Oráculos | achado |
| Overflow / `unchecked` | achado |
| Chamadas externas | achado (retorno tratado, ordem incorreta) |
| Aleatoriedade | não aplicável |
| Eventos e pausa | parcial (`pausar` existe, mas autenticado de forma insegura) |
| DoS / loops | não aplicável |
| Superfície RWA | achado |

## 7. Invariantes desejadas

- `sum(saldos)` coerente com ether depositado e com o suprimento do token, conforme a regra de negócio escolhida.
- Somente o emissor altera `suprimentoTotal` por mint legítimo.
- `sacar` nunca reduz ether do contrato sem reduzir o saldo correspondente, uma única vez.

## 8. Testes recomendados em ambiente local

- Reentrada em `sacar` com contrato atacante de laboratório.
- Chamada de `emitir` por conta que não é o dono.
- Chamada de `sacarTaxas` por terceiro.
- Tentativa de `pausar` via contrato intermediário.
- Soma que estoura `uint256` em `creditarSemChecagem`.

## 9. Disclaimer

Material educacional. Não implantar o contrato. Não usar este texto como laudo de auditoria para produção.
