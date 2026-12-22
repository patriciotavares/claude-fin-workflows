# Changelog

Todas as mudanças relevantes deste projeto serão registradas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o versionamento segue [SemVer](https://semver.org/lang/pt-BR/).

## [Não publicado]

- Nenhuma mudança além da v0.1.

## [0.1.0] - 2026-12-22

### Adicionado

- README em português com badges, arquitetura, guia rápido, exemplos e roadmap.
- `CLAUDE.md` da raiz com regras de compliance e uso do Claude Code.
- Templates de domínio para investimentos/macro, auditoria Web3 e governança de IA em finanças.
- Comandos `/analisar-macro`, `/auditar-solidity`, `/revisar-compliance-ia` e `/gerar-memo-investimento`.
- Hook de segurança `verificar_segredos` com wrapper shell e `settings.example.json`.
- Exemplos com séries públicas do SGS/BCB, contrato Solidity didático e dataset sintético de crédito.
- Script `scripts/validar_repo.py`, suíte `unittest` e workflow de CI no GitHub Actions.
- `CONTRIBUTING.md` e este changelog.

### Segurança

- Bloqueio de chave privada EVM, frase-semente, API key, arquivo `.env` e CPF/CNPJ não sintético.
