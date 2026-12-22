# Exemplo: auditoria de contrato educacional

Pasta de estudo para o comando `/auditar-solidity`.

## Arquivos

- `CofreExemplo.sol`: contrato com vulnerabilidades didáticas marcadas (`V-01` a `V-06`).
- `relatorio_exemplo.md`: relatório esperado, com severidade e recomendações de desenho.
- `prompt.md`: invocação sugerida.

## Aviso

O contrato **não deve ser implantado**. As falhas existem para treinar leitura de reentrância, controle de acesso, `tx.origin`, `unchecked` e oráculo ingênuo.

## Como usar

```text
/auditar-solidity examples/auditoria-contrato-erc20/CofreExemplo.sol
```

Compare a resposta com `relatorio_exemplo.md`. Achados equivalentes, ainda que com outra redação, são aceitáveis.
