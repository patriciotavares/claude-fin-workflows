# Prompt de uso — `/auditar-solidity`

## Comando

```text
/auditar-solidity examples/auditoria-contrato-erc20/CofreExemplo.sol
```

## Contexto para o revisor humano

O arquivo foi escrito para estudo. Cada vulnerabilidade está marcada no próprio Solidity com o prefixo `VULNERABILIDADE DIDATICA`.

Peça ao modelo:

1. classificar severidade;
2. apontar função e impacto;
3. recomendar correção de desenho;
4. repetir o aviso de não implantar.

Não forneça chave privada, seed phrase nem pedido de exploit.
