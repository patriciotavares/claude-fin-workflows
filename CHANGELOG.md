# Changelog

Todas as mudanças relevantes deste projeto serão registradas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o versionamento segue [SemVer](https://semver.org/lang/pt-BR/).

## [Não publicado]

### Segurança

- O hook `verificar_segredos` passa a inspecionar também a ferramenta `PowerShell`.
- Bloqueio de leitura e escrita de `.env` por cmdlets e aliases do PowerShell, como `gc`, `Select-String`, `Set-Content`, `Out-File` e `Copy-Item`.

### Corrigido

- No Windows, o hook deixava de funcionar quando `python3` era apenas o atalho da Microsoft Store. O wrapper agora testa `python3` e `python` e usa o primeiro que executa Python 3.10 ou superior, com entrada e saída em UTF-8.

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
