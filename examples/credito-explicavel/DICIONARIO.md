# Dicionário do dataset sintético de crédito

Arquivo: `dados_sinteticos.csv`  
Natureza: **100% sintético**, gerado para estudo de governança de IA. Não descreve clientes reais, não contém CPF, conta ou renda individual identificável.

| Coluna | Tipo | Descrição |
| --- | --- | --- |
| `id_sintetico` | texto | Identificador fictício no formato `CLI-0000`. |
| `faixa_idade` | categoria | Faixa etária agregada. Não há data de nascimento. |
| `faixa_renda_sm` | categoria | Faixa de renda em salários mínimos sintéticos. |
| `score_sintetico` | inteiro | Score ilustrativo entre 0 e 1000. |
| `prazo_meses` | inteiro | Prazo pedido. |
| `valor_solicitado_brl` | número | Valor pedido, em reais, sem vínculo com pessoa real. |
| `atrasos_12m` | inteiro | Quantidade sintética de atrasos em 12 meses. |
| `regiao` | categoria | Macrorregião (`N`, `NE`, `CO`, `SE`, `S`). Proxy geográfico a monitorar. |
| `produto` | categoria | `pessoal` ou `veiculo`. |
| `canal` | categoria | `app`, `agencia` ou `parceiro`. |
| `aprovado` | 0/1 | Decisão sintética do exemplo. |
| `motivo_modelo` | texto | Motivo resumido, útil para exercício de explicabilidade. |

## Geração

As 36 linhas foram escritas manualmente para cobrir aprovações, recusas, faixas de score e regiões. Não houve amostragem de base interna.

## Uso permitido

Revisão com `/revisar-compliance-ia`, discussão de XAI, LGPD e proxies. Qualquer tentativa de reidentificar titulares é fora de escopo — e impossível de forma legítima, porque os titulares não existem.
