# Saída esperada — análise Selic e IPCA

Exemplo de resposta aceitável para o prompt desta pasta. Números conferidos no recorte público extraído em 22/12/2026. O texto é educacional.

## Resumo executivo

Em 22/12/2026 a Selic meta estava em 13,75% a.a., após um ciclo de cortes que partiu de 15,00% no início do ano (série SGS 432). O IPCA acumulado em 12 meses até novembro de 2026 estava em 4,82% (série 13522), acima do teto de 4,50% do intervalo da meta contínua de 3,00%. O câmbio de venda encerrou 22/12/2026 em R$ 5,6635 (série 1), depois de oscilar perto de R$ 5,79 no meio de dezembro. O juro real aproximado, com esses dois insumos, fica em torno de 8,5% a.a. A política monetária segue restritiva em termos reais, mas a inflação em 12 meses ainda não convergiu para o intervalo da meta. O ponto de monitoramento imediato é se o IPCA de dezembro e as próximas reuniões do Copom confirmam desinflação ou reaceleração.

## Quadro de indicadores

| Indicador | Valor | Data | Fonte |
| --- | --- | --- | --- |
| Selic meta | 13,75% a.a. | 22/12/2026 | BCB/SGS 432 |
| IPCA mensal | 0,36% a.m. | nov/2026 | BCB/SGS 433 |
| IPCA 12 meses | 4,82% a.a. | nov/2026 | BCB/SGS 13522 |
| Câmbio USD venda | 5,6635 | 22/12/2026 | BCB/SGS 1 |
| Selic acumulada no mês | 0,82% a.m. | dez/2026 | BCB/SGS 4390 |
| Meta de inflação | 3,00% (banda 1,50%–4,50%) | vigente | CMN 5.141/2024 |

## Juro real aproximado

Insumos: Selic = 13,75% a.a.; IPCA 12 meses = 4,82% a.a.

`(1,1375 / 1,0482) - 1 ≈ 0,0852` → cerca de **8,52% a.a.**

O cálculo é uma aproximação ex post. Não substitui juro real ex ante com expectativa de inflação.

## Leitura

**Selic.** O ciclo de 2026 reduziu a meta em 125 pontos-base entre março e setembro, e a taxa permaneceu em 13,75% até 22/12/2026. O nível ainda é alto em termos nominais e reais.

**IPCA.** Depois de leituras mensais baixas no meio do ano, inclusive deflação de 0,32% em agosto, o IPCA em 12 meses voltou a subir e fechou novembro em 4,82%. Esse valor está 1,82 ponto percentual acima da meta e 0,32 ponto acima do teto da banda.

**Câmbio.** A alta do dólar na primeira quinzena de dezembro (até 5,7868 em 15/12) e o recuo para 5,6635 em 22/12 mostram volatilidade relevante para preços administrados e bens comercializáveis.

**Classes de ativo (condicional, não recomendação).** Pós-fixado continua carregando juro nominal elevado enquanto a Selic permanecer nesse patamar. Prefixado depende da trajetória esperada de cortes versus o risco de a inflação em 12 meses permanecer fora da banda. Títulos atrelados à inflação dependem do IPCA realizado e do juro real negociado, que este recorte não observa diretamente.

## Cenários

- **Base:** Selic estável no curto prazo e IPCA em 12 meses oscilando perto do teto da banda.
- **Adverso:** câmbio volta a depreciar e o IPCA em 12 meses permanece acima de 4,50% por vários meses.
- **Benigno:** inflação mensal baixa e convergência gradual do acumulado em 12 meses para dentro do intervalo.

## Disclaimer

Este exemplo não é recomendação de investimento, oferta ou análise de valores mobiliários. Serve apenas para demonstrar o formato do comando `/analisar-macro` com dados públicos do Banco Central.
