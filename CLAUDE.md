# CLAUDE.md — claude-fin-workflows

Este repositório reúne templates de `CLAUDE.md`, comandos slash, hooks de segurança e exemplos educacionais para usar o Claude Code em Finanças, Investimentos, Governança de IA e Web3.

## Idioma

Toda contribuição, documentação, comentário de código, mensagem de commit e texto gerado para este repositório deve estar em português brasileiro.

## Propósito

O projeto é material de portfólio e de estudo. Ele demonstra fluxos profissionais de trabalho com o Claude Code. Não opera mesa de investimento, não custodia ativos e não processa dado de cliente.

## Compliance de dados

- Use exclusivamente dados públicos ou sintéticos.
- Fontes preferenciais: SGS/BCB, IBGE, Tesouro Nacional, documentos públicos de CVM e B3, contratos educacionais e CSVs fictícios deste repositório.
- Nunca inclua, peça ou reproduza dado interno ou proprietário de instituição financeira.
- Nunca versione `.env`, chave privada, seed phrase, token de API, CPF ou CNPJ real.
- O hook `.claude/hooks/verificar-segredos.sh` deve permanecer ativo.

## Como trabalhar neste repositório

- Preserve a licença MIT em `LICENSE`.
- Mantenha os três templates em `templates/`.
- Mantenha os quatro comandos em `.claude/commands/`.
- Qualquer mudança em hook, template, comando ou exemplo deve passar em `python3 scripts/validar_repo.py` e em `python3 -m unittest discover -s tests -v`.
- Exemplos novos precisam de README, dado público ou sintético, prompt de uso e saída esperada.

## Comandos disponíveis

- `/analisar-macro` — conjuntura com Selic, IPCA, câmbio e juros.
- `/auditar-solidity` — auditoria assistida de contrato educacional.
- `/revisar-compliance-ia` — governança, XAI, LGPD e vazamento.
- `/gerar-memo-investimento` — memorando educacional estruturado.

## Templates por domínio

- `templates/investimentos-macro/CLAUDE.md`
- `templates/web3-auditoria/CLAUDE.md`
- `templates/governanca-ia-financas/CLAUDE.md`

Ao iniciar um projeto derivado, copie o template do domínio para a raiz desse projeto. Não misture regra de auditoria Solidity com regra de crédito no mesmo `CLAUDE.md` sem necessidade.

## Estilo de resposta

- Português brasileiro, objetivo e verificável.
- Cite fonte e data quando houver número.
- Separe fato, interpretação e hipótese.
- Inclua disclaimer quando o texto puder ser lido como recomendação, laudo ou parecer jurídico.
- Recuse pedido de exploit, de uso de dado interno ou de recomendação personalizada de investimento.

## O que este repositório não é

- Não é recomendação de investimento.
- Não é auditoria profissional de smart contract.
- Não é parecer jurídico de LGPD.
- Não é canal para dados confidenciais.
