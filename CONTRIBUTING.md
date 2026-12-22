# Como contribuir

Obrigado pelo interesse no `claude-fin-workflows`. Este guia descreve o fluxo mínimo para propor mudanças com segurança e consistência.

## Princípios

1. Escreva em português brasileiro: documentação, comentários, mensagens de erro, commits e exemplos.
2. Use somente dados públicos ou sintéticos.
3. Não envie dado interno, proprietário ou de cliente de qualquer instituição financeira.
4. Não versione segredo, `.env` real, chave privada ou seed phrase.
5. Preserve a licença MIT.

## Ambiente

```bash
git clone https://github.com/patriciotavares/claude-fin-workflows.git
cd claude-fin-workflows
python3 scripts/validar_repo.py
python3 -m unittest discover -s tests -v
```

Não há dependência Python fora da biblioteca padrão.

## Fluxo sugerido

1. Abra uma issue descrevendo o problema ou a melhoria.
2. Crie um branch a partir de `main`.
3. Faça a mudança no menor recorte possível.
4. Atualize README, `CLAUDE.md` ou exemplo se o comportamento visível mudar.
5. Rode a validação e os testes.
6. Abra um pull request com título e descrição em português.

## O que revisar antes do PR

- Templates continuam nos três domínios.
- Comandos slash mantêm frontmatter com `description`.
- O hook continua bloqueando os casos positivos e liberando os negativos.
- Exemplos novos trazem README, dado, prompt e saída esperada.
- `CHANGELOG.md` registra a mudança em `Não publicado` ou na versão correspondente.

## Estilo

- Prefira frases diretas e termos do mercado brasileiro (Selic, IPCA, CVM, LGPD).
- Em Solidity educacional, marque vulnerabilidade didática no próprio código.
- Em dataset, use identificador sintético; não use CPF mesmo “de exemplo” sem necessidade.

## Código de conduta resumido

Trate outras pessoas com respeito. Críticas devem ser técnicas e específicas. Conteúdo ofensivo, dado pessoal de terceiro ou material ilícito será recusado.
