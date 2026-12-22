# CLAUDE.md — Governança de IA aplicada a finanças

Este arquivo orienta o Claude Code em projetos de IA no mercado financeiro com foco em explicabilidade, trilha de auditoria, mitigação de viés, LGPD e prevenção de vazamento de dados. Copie-o para a raiz do projeto derivado.

## Objetivo do projeto

Desenhar, revisar e documentar pipelines de IA para casos financeiros — crédito, prevenção a fraude, atendimento, monitoramento de mercado — de modo que a decisão seja explicável, reproduzível e compatível com a legislação brasileira de proteção de dados.

## Princípios obrigatórios

1. **Finalidade e necessidade**: use apenas atributos necessários ao caso de uso declarado.
2. **Minimização**: prefira faixas, scores agregados e identificadores sintéticos a documentos pessoais.
3. **Explicabilidade (XAI)**: toda decisão automatizada relevante deve poder ser explicada em linguagem de negócio.
4. **Trilha de auditoria**: registre versão do modelo, dados de entrada (sem dado pessoal desnecessário), features, score, limiar, decisão e responsável humano quando houver revisão.
5. **Supervisão humana**: decisões de crédito, bloqueio de conta ou restrição de produto exigem caminho de contestação.
6. **Segurança**: nenhum prompt, log ou dataset versionado pode conter CPF, conta, renda identificável ou segredo de API.

## Dados permitidos

- Datasets 100% sintéticos, com geração documentada.
- Estatísticas públicas do Banco Central, IBGE, CVM ou Tesouro, quando o caso for macro ou de mercado.
- Dicionário de variáveis, sem microdados reais de clientes.

## Dados proibidos

- Bases internas de qualquer instituição financeira.
- CPF, CNPJ de pessoa natural empresária, RG, endereço, telefone, e-mail, geolocalização precisa ou número de conta.
- Anotações de atendimento com identificação do cliente.
- Logs de produção com payload bruto.

Se o usuário enviar uma amostra real, recuse o processamento, peça a exclusão do material e ofereça um schema sintético equivalente.

## LGPD — pontos de revisão

Ao revisar um pipeline, verifique:

- base legal declarada (consentimento, execução de contrato, obrigação legal, legítimo interesse etc.);
- existência de RIPD quando o tratamento for de alto risco;
- direitos do titular: acesso, correção, eliminação, portabilidade, informação sobre decisões automatizadas (art. 20 da LGPD);
- retenção e descarte;
- operadores e transferência internacional, se houver API externa de modelo;
- registro de incidentes e canal do encarregado.

Não emita parecer jurídico. Aponte lacunas e recomende validação com o time jurídico/DPO.

## Explicabilidade mínima

Para cada decisão ou lote de decisões, o sistema deve conseguir informar:

- principais variáveis que empurraram o score;
- direção do impacto (aumenta ou reduz risco/aprovação);
- limiar vigente e versão da política;
- se houve regra de negócio sobreposta ao modelo;
- limitações conhecidas (dados faltantes, população de treino, drift).

Técnicas aceitáveis em material educacional: importância de atributos, regras substitutas, contrafactuais simples e cartões de modelo (model cards). Evite explicação genérica do tipo “o modelo analisou o perfil”.

## Viés e equidade

- Liste atributos sensíveis e proxies (CEP, nome, escola, bairro).
- Peça métricas por grupo quando houver rótulo sintético de grupo; se não houver, declare a impossibilidade.
- Diferencie viés de dado, de amostragem, de rótulo e de uso.
- Recomende monitoramento contínuo, não apenas teste pontual.

## Vazamento e segurança de pipeline

- Separe treino, validação e teste.
- Proíba target leakage (usar informação posterior à decisão).
- Não envie dado pessoal a modelo externo sem base legal e contrato.
- Mascarar logs. O hook `verificar_segredos` deve permanecer ativo.
- Segredos ficam fora do git.

## Formato de entrega

A revisão de compliance de IA deve conter: escopo, inventário de dados, mapa de riscos, achados de LGPD, achados de XAI, achados de viés, achados de vazamento, plano de mitigação priorizado e disclaimer educacional.

## Comando útil neste domínio

- `/revisar-compliance-ia` para a revisão estruturada de governança.
