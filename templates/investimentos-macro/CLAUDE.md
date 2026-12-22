# CLAUDE.md — Investimentos e análise macroeconômica

Este arquivo orienta o Claude Code em projetos de análise macroeconômica e de investimentos com **dados públicos**. Copie-o para a raiz do projeto derivado e ajuste apenas o recorte analítico.

## Objetivo do projeto

Produzir leituras estruturadas de conjuntura e de implicações para classes de ativos no Brasil, sempre com fonte, data de extração e disclaimer educacional.

## Fontes permitidas

Use somente séries e documentos públicos, por exemplo:

- Banco Central do Brasil, Sistema Gerenciador de Séries Temporais (SGS): Selic meta (série 432), IPCA mensal (série 433), IPCA acumulado em 12 meses (série 13522), câmbio livre dólar venda (série 1), Selic acumulada no mês (série 4390).
- IBGE, para metadados do IPCA e calendário de divulgação.
- Tesouro Nacional, para preços e taxas públicos de títulos federais, quando o projeto pedir curva de juros.
- CVM e B3, apenas para conceitos, regulamentos, calendários e dados de mercado já publicados.

Registre em cada análise:

1. código da série ou URL da fonte;
2. data da extração;
3. unidade (percentual ao mês, percentual ao ano, nível do índice, reais por dólar);
4. eventuais revisões ou defasagens conhecidas.

## Fontes proibidas

- Dados internos, carteiras proprietárias, books, ratings internos ou qualquer informação não pública de instituição financeira.
- Planilhas de clientes, suitability individual ou posição patrimonial identificável.
- Credenciais de terminais pagos, cookies de sessão ou arquivos `.env`.

Se o usuário pedir para “usar a base interna do banco”, recuse e ofereça o equivalente público ou um recorte sintético.

## Regras de análise

- Separe fato observado, interpretação e hipótese.
- Não invente número. Se a série não estiver no contexto, declare a lacuna e indique a fonte pública a consultar.
- Trate a meta de inflação vigente como referência institucional: desde janeiro de 2025 a meta é contínua, de 3,00% para o IPCA em 12 meses, com intervalo de 1,50% a 4,50%, conforme Resolução CMN nº 5.141/2024.
- Juro real aproximado pode ser calculado, mas mostre a fórmula e o período usado.
- Câmbio, juros e inflação devem ser lidos em conjunto; evite causalidade única.
- Qualquer menção a ativo, fundo ou título é ilustrativa e educacional.

## Formato de entrega

Toda análise macroeconômica deste domínio deve conter:

1. resumo executivo em até 10 linhas;
2. quadro de indicadores com valor, data e fonte;
3. leitura de Selic, IPCA, câmbio e juros;
4. implicações por classe de ativo em linguagem condicional;
5. riscos e pontos de monitoramento;
6. disclaimer: o texto não é recomendação de investimento, oferta ou análise de valores mobiliários nos termos da regulação da CVM.

## Tom e idioma

Escreva em português brasileiro, com precisão técnica e sem jargão desnecessário. Prefira “taxa Selic meta” a apelidos de mercado quando o público for misto.

## Comandos úteis neste domínio

- `/analisar-macro` para o roteiro completo de conjuntura.
- `/gerar-memo-investimento` para transformar a leitura em memorando estruturado.
