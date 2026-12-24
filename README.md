# claude-fin-workflows

[![Licença: MIT](https://img.shields.io/badge/Licen%C3%A7a-MIT-yellow.svg)](LICENSE)
[![CI](https://github.com/patriciotavares/claude-fin-workflows/actions/workflows/ci.yml/badge.svg)](https://github.com/patriciotavares/claude-fin-workflows/actions/workflows/ci.yml)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-fluxos%20prontos-6B4FBB)](https://code.claude.com/docs)

Fluxos de trabalho, templates de `CLAUDE.md`, comandos slash e hooks de segurança para usar o **Claude Code** em Finanças, Investimentos, Governança de IA e Web3/Blockchain — com dados públicos ou sintéticos e documentação em português brasileiro.

Este é um projeto de portfólio de Patrício Tavares, profissional do mercado financeiro com MBA em Inteligência Artificial, Investimentos e Blockchain. O objetivo é mostrar uso prático, auditável e responsável do Claude Code nesses quatro domínios.

> **Aviso.** O material é educacional. Não constitui recomendação de investimento, auditoria profissional, parecer jurídico nem oferta de produto financeiro.

## Proposta de valor

Times e profissionais que já usam o Claude Code em contexto financeiro costumam improvisar prompts soltos. Este repositório entrega um kit inicial com:

- contexto persistente por domínio (`CLAUDE.md`);
- comandos repetíveis para análise macro, auditoria Solidity, compliance de IA e memorando de investimento;
- um hook que bloqueia vazamento acidental de chave privada EVM, seed phrase, API key, arquivo `.env` e CPF/CNPJ não sintético;
- exemplos completos com séries públicas do Banco Central, contrato didático e dataset sintético de crédito;
- validação automatizada e CI.

Tudo opera **somente** com dado público ou sintético. Não há, e não deve haver, base interna de instituição financeira.

## Arquitetura do repositório

```text
claude-fin-workflows/
├── README.md
├── CLAUDE.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE
├── templates/
│   ├── investimentos-macro/CLAUDE.md
│   ├── web3-auditoria/CLAUDE.md
│   └── governanca-ia-financas/CLAUDE.md
├── .claude/
│   ├── commands/
│   │   ├── analisar-macro.md
│   │   ├── auditar-solidity.md
│   │   ├── revisar-compliance-ia.md
│   │   └── gerar-memo-investimento.md
│   ├── hooks/
│   │   ├── verificar-segredos.sh
│   │   ├── verificar_segredos.py
│   │   └── bip39_english.txt
│   ├── settings.json
│   └── settings.example.json
├── examples/
│   ├── analise-selic-ipca/
│   ├── auditoria-contrato-erc20/
│   └── credito-explicavel/
├── scripts/validar_repo.py
├── tests/
└── .github/workflows/ci.yml
```

## Guia rápido

### Pré-requisitos

- [Claude Code](https://code.claude.com/docs) instalado
- Python 3.10 ou superior
- Git

### Instalação

```bash
git clone https://github.com/patriciotavares/claude-fin-workflows.git
cd claude-fin-workflows
python3 scripts/validar_repo.py
python3 -m unittest discover -s tests -v
```

Abra o Claude Code na raiz do repositório. Os comandos em `.claude/commands/` e o `CLAUDE.md` da raiz passam a valer na sessão.

### Ativar os hooks

O arquivo `.claude/settings.json` já aponta para o hook deste repositório. Em outro projeto, copie o exemplo:

```bash
cp .claude/settings.example.json .claude/settings.json
chmod +x .claude/hooks/verificar-segredos.sh
```

Na primeira abertura, aceite o diálogo de confiança do workspace para que o Claude Code execute hooks de projeto. Confira o registro com `/hooks`.

### Usar um template de domínio

```bash
cp templates/investimentos-macro/CLAUDE.md ./CLAUDE.md
```

Troque o caminho conforme o domínio: `web3-auditoria` ou `governanca-ia-financas`.

## Comandos slash

| Comando | Função |
| --- | --- |
| `/analisar-macro` | Roteiro de Selic, IPCA, câmbio e juros, com resumo executivo. |
| `/auditar-solidity` | Checklist de segurança de smart contract e severidade. |
| `/revisar-compliance-ia` | Governança, XAI, LGPD e risco de vazamento. |
| `/gerar-memo-investimento` | Memorando com tese, catalisadores, riscos, cenários e disclaimer. |

Exemplos de invocação:

```text
/analisar-macro Recorte: Brasil, dezembro de 2026, com foco em juro real.
/auditar-solidity examples/auditoria-contrato-erc20/CofreExemplo.sol
/revisar-compliance-ia examples/credito-explicavel
/gerar-memo-investimento Tese educacional sobre duration em juros prefixados, sem recomendação.
```

## Hook de segurança

O script `verificar_segredos.py`, chamado por `verificar-segredos.sh`, inspeciona prompts e ferramentas `Bash`, `PowerShell`, `Read`, `Write` e `Edit`. Ele bloqueia:

- chave privada EVM (`0x` + 64 hexadecimais, ou valor rotulado);
- frase-semente BIP39 de 12 a 24 palavras;
- padrões comuns de API key e token;
- leitura ou escrita de `.env` (exceto `.env.example`);
- CPF/CNPJ com dígitos verificadores válidos sem marcação de dado sintético.

Teste manual:

```bash
python3 .claude/hooks/verificar_segredos.py --texto "Selic meta em 13,75% a.a."
```

Mensagens de bloqueio saem em português e o processo retorna código 2, padrão do Claude Code para interromper a operação.

## Exemplos práticos

### 1. Selic e IPCA com dados públicos

Pasta: [`examples/analise-selic-ipca/`](examples/analise-selic-ipca/)

O JSON reproduz séries públicas do SGS/BCB extraídas em 22/12/2026: Selic meta (432), IPCA mensal (433), IPCA em 12 meses (13522), câmbio (1) e Selic acumulada no mês (4390). Use o prompt da pasta e compare com a saída esperada.

### 2. Auditoria de contrato educacional

Pasta: [`examples/auditoria-contrato-erc20/`](examples/auditoria-contrato-erc20/)

`CofreExemplo.sol` contém vulnerabilidades didáticas marcadas (reentrância, mint irrestrito, `tx.origin`, `unchecked`, taxas sem dono e preço de lastro constante). **Não implante o contrato.**

### 3. Crédito explicável com dados sintéticos

Pasta: [`examples/credito-explicavel/`](examples/credito-explicavel/)

O CSV usa identificadores `CLI-XXXX`, faixas agregadas e motivos de modelo. Serve para exercitar `/revisar-compliance-ia` sem dado pessoal.

## Validação e CI

```bash
python3 scripts/validar_repo.py
python3 -m unittest discover -s tests -v
```

O workflow `.github/workflows/ci.yml` executa os dois passos em cada push e pull request.

## Roadmap

| Versão | Entrega |
| --- | --- |
| **v0.1** | Templates, quatro comandos, hook de segredos, três exemplos, validação e CI. |
| **v0.2** | Novos comandos (`/ler-fato-relevante`, `/mapear-risco-rwa`), consulta assistida à API SGS e cartões de modelo para os exemplos de IA. |
| **v0.3** | Empacotamento como plugin do Claude Code, suíte de avaliação dos comandos e mais datasets sintéticos setoriais. |

## Contribuição

Leia [CONTRIBUTING.md](CONTRIBUTING.md). Toda contribuição deve permanecer em português brasileiro, usar dado público ou sintético e manter os testes verdes.

## Licença

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE).
