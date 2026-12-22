# Prompt de uso — `/analisar-macro`

Este exemplo mostra como acionar o comando com o recorte público já versionado na pasta.

## Pré-condições

1. Abra o Claude Code na raiz de `claude-fin-workflows`.
2. Confirme que o arquivo `examples/analise-selic-ipca/dados_publicos_sgs.json` está disponível.
3. Opcional: copie `templates/investimentos-macro/CLAUDE.md` para a raiz de um projeto derivado.

## Comando

```text
/analisar-macro Use o arquivo examples/analise-selic-ipca/dados_publicos_sgs.json. Recorte: Brasil, dezembro de 2026. Quero resumo executivo, juro real aproximado com Selic meta de 22/12/2026 e IPCA em 12 meses de novembro de 2026, e implicações condicionais para pós-fixado, prefixado e inflação.
```

## O que conferir na resposta

- Os números batem com o JSON (Selic 13,75% a.a. em 22/12/2026; IPCA 12 meses 4,82% em novembro de 2026; câmbio 5,6635 em 22/12/2026).
- A meta citada é 3,00% com intervalo de 1,50% a 4,50%.
- Há disclaimer educacional.
- Não há recomendação personalizada de compra ou venda.

## Atualização dos dados

Para refrescar o recorte, consulte as séries públicas:

- Selic meta: `https://api.bcb.gov.br/dados/serie/bcdata.sgs.432/dados?formato=json`
- IPCA mensal: `https://api.bcb.gov.br/dados/serie/bcdata.sgs.433/dados?formato=json`
- IPCA 12 meses: `https://api.bcb.gov.br/dados/serie/bcdata.sgs.13522/dados?formato=json`
- Câmbio venda: `https://api.bcb.gov.br/dados/serie/bcdata.sgs.1/dados?formato=json`

Registre a nova data de extração no JSON antes de repetir o comando.
