# Revisão de exemplo — `/revisar-compliance-ia`

Alvo: `examples/credito-explicavel/`  
Natureza dos dados: dataset 100% sintético.

## Sumário executivo

O exemplo é adequado para estudo porque não traz identificador pessoal direto. Ainda assim, o **schema** seria de alto risco se preenchido com dados reais: há decisão de crédito, faixa de renda, atrasos e região. A coluna `motivo_modelo` ajuda a explicabilidade, mas é insuficiente sozinha: falta versão do modelo, limiar numérico, trilha de auditoria e caminho de contestação. A região funciona como proxy e precisa de monitoramento de equidade antes de qualquer uso produtivo.

## Escopo

- `dados_sinteticos.csv`
- `DICIONARIO.md`
- `prompt.md`

Fora de escopo: parecer jurídico, validação de modelo em produção, dados de bureau.

## Tabela de achados

| ID | Severidade | Eixo | Achado |
| --- | --- | --- | --- |
| GOV-01 | Alta | LGPD / decisão automatizada | O schema descreve aprovação/recusa de crédito. Em dados reais, o art. 20 da LGPD exigiria informação clara e revisão. |
| GOV-02 | Alta | Explicabilidade | `motivo_modelo` é texto livre, sem pesos, limiar ou versão da política. |
| GOV-03 | Média | Viés | `regiao` e `faixa_idade` podem gerar disparidade; o exemplo não traz métricas por grupo. |
| GOV-04 | Média | Trilha de auditoria | Não há registro de timestamp, versão, operador humano ou contestação. |
| GOV-05 | Média | Minimização | Para um piloto real, `canal` e `regiao` só deveriam permanecer se a finalidade justificar. |
| GOV-06 | Baixa | Documentação | O dicionário existe e declara a natureza sintética — controle positivo. |
| GOV-07 | Informativa | Vazamento | Não foram encontrados CPF, conta ou segredo no CSV. |

## Análise por eixo

**Inventário.** 36 linhas, 12 colunas, identificador `CLI-XXXX`. Entrada tabular; saída de decisão binária e motivo.

**Finalidade.** Estudo de revisão de compliance. A finalidade está declarada no dicionário.

**LGPD.** Por ser sintético, não há titular. O exercício correto é perguntar: se este schema recebesse dados reais, haveria base legal, RIPD, retenção e canal do encarregado? Hoje esses artefatos não existem — e não precisam existir para o dataset fictício, mas precisariam existir em produção.

**XAI.** É possível explicar algumas recusas (`score_abaixo_limiar`, `atrasos_recentes`). Não é possível reconstruir a fronteira de decisão só com o CSV. Recomendação: model card com limiar, features e limitações.

**Viés.** Recusas na faixa `18-24` aparecem mesmo com score intermediário (`CLI-0029`). Isso pode ser regra de política ou viés. Sem taxa de aprovação por faixa, a revisão fica incompleta.

**Vazamento.** O arquivo não contém documento pessoal. O risco residual é alguém substituir o CSV sintético por extrato real e commitar. O hook de segredos e a regra deste repositório mitigam, mas não substituem revisão humana.

**Supervisão humana.** Não há campo de revisor nem de recurso. Em produção, recusa automatizada de crédito sem contestação é inadequada.

## Controles já presentes

- Dados sintéticos e dicionário em português.
- Ausência de CPF/CNPJ.
- Motivo textual por decisão.
- Disclaimer educacional no README do exemplo.

## Plano de ação

**Curto prazo**

1. Acrescentar model card com limiar sintético (por exemplo, score 650) e versão `v0.1-exemplo`.
2. Calcular taxa de aprovação por `faixa_idade` e `regiao` neste próprio CSV, só como exercício.

**Médio prazo**

3. Definir trilha mínima: `id_sintetico`, versão, score, limiar, decisão, motivo, revisor.
4. Separar regra de negócio e score, para a explicação não misturar os dois.

**Contínuo**

5. Impedir commit de CSV com documento pessoal.
6. Revalidar proxies a cada mudança de política.

## Perguntas em aberto

- Qual base legal seria usada em um piloto real?
- O titular receberia o motivo da recusa em linguagem simples?
- Há limiar diferente por produto ou canal?

## Disclaimer

Revisão educacional. Não autoriza tratamento de dado pessoal nem substitui DPO, jurídico ou segurança da informação.
