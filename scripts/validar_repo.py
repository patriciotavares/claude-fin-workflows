#!/usr/bin/env python3
"""Valida a integridade do repositório claude-fin-workflows.

Confere arquivos obrigatórios, JSON, frontmatter dos comandos, presença de
seções mínimas e ausência de segredos bloqueantes nos arquivos versionados.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / ".claude" / "hooks"))

import verificar_segredos as vs  # noqa: E402

ARQUIVOS_OBRIGATORIOS = [
    "README.md",
    "CLAUDE.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "LICENSE",
    ".gitignore",
    ".env.example",
    "templates/investimentos-macro/CLAUDE.md",
    "templates/web3-auditoria/CLAUDE.md",
    "templates/governanca-ia-financas/CLAUDE.md",
    ".claude/commands/analisar-macro.md",
    ".claude/commands/auditar-solidity.md",
    ".claude/commands/revisar-compliance-ia.md",
    ".claude/commands/gerar-memo-investimento.md",
    ".claude/hooks/verificar_segredos.py",
    ".claude/hooks/verificar-segredos.sh",
    ".claude/hooks/bip39_english.txt",
    ".claude/settings.example.json",
    ".claude/settings.json",
    "examples/analise-selic-ipca/dados_publicos_sgs.json",
    "examples/analise-selic-ipca/prompt.md",
    "examples/analise-selic-ipca/saida_esperada.md",
    "examples/analise-selic-ipca/README.md",
    "examples/auditoria-contrato-erc20/CofreExemplo.sol",
    "examples/auditoria-contrato-erc20/relatorio_exemplo.md",
    "examples/auditoria-contrato-erc20/README.md",
    "examples/auditoria-contrato-erc20/prompt.md",
    "examples/credito-explicavel/dados_sinteticos.csv",
    "examples/credito-explicavel/DICIONARIO.md",
    "examples/credito-explicavel/revisao_exemplo.md",
    "examples/credito-explicavel/README.md",
    "examples/credito-explicavel/prompt.md",
    "scripts/validar_repo.py",
    "tests/test_verificar_segredos.py",
    "tests/test_repositorio.py",
    ".github/workflows/ci.yml",
]

JSONS = [
    ".claude/settings.example.json",
    ".claude/settings.json",
    "examples/analise-selic-ipca/dados_publicos_sgs.json",
]

COMANDOS = {
    ".claude/commands/analisar-macro.md": ["Selic", "IPCA", "resumo executivo", "Disclaimer"],
    ".claude/commands/auditar-solidity.md": ["Reentrância", "tx.origin", "Crítica", "Disclaimer"],
    ".claude/commands/revisar-compliance-ia.md": ["LGPD", "Explicabilidade", "Vazamento", "Disclaimer"],
    ".claude/commands/gerar-memo-investimento.md": ["Tese", "Catalisadores", "Riscos", "Cenários", "Disclaimer"],
}

TEMPLATES = {
    "templates/investimentos-macro/CLAUDE.md": ["SGS", "Selic", "IPCA", "CVM"],
    "templates/web3-auditoria/CLAUDE.md": ["Reentrância", "RWA", "tx.origin", "severidade"],
    "templates/governanca-ia-financas/CLAUDE.md": ["LGPD", "XAI", "viés", "auditoria"],
}

MARCAS_PT = ("ção", "não", "para", "dados", "comando")

ARQUIVOS_TEXTO_PT = [
    "README.md",
    "CLAUDE.md",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "templates/investimentos-macro/CLAUDE.md",
    "templates/web3-auditoria/CLAUDE.md",
    "templates/governanca-ia-financas/CLAUDE.md",
    ".claude/commands/analisar-macro.md",
    ".claude/commands/auditar-solidity.md",
    ".claude/commands/revisar-compliance-ia.md",
    ".claude/commands/gerar-memo-investimento.md",
]

EXTENSOES_VARREDURA = {".md", ".py", ".json", ".yml", ".yaml", ".sol", ".csv", ".txt", ".sh"}
PULAR_VARREDURA = {
    ".claude/hooks/bip39_english.txt",
    "LICENSE",
}


class Relatorio:
    def __init__(self) -> None:
        self.erros: list[str] = []

    def erro(self, mensagem: str) -> None:
        self.erros.append(mensagem)

    def ok(self) -> bool:
        return not self.erros


def _ler(caminho: Path) -> str:
    return caminho.read_text(encoding="utf-8")


def validar_existencia(rel: Relatorio) -> None:
    for relativo in ARQUIVOS_OBRIGATORIOS:
        if not (RAIZ / relativo).is_file():
            rel.erro(f"Arquivo obrigatório ausente: {relativo}")


def validar_jsons(rel: Relatorio) -> None:
    for relativo in JSONS:
        caminho = RAIZ / relativo
        if not caminho.is_file():
            continue
        try:
            dados = json.loads(_ler(caminho))
        except json.JSONDecodeError as exc:
            rel.erro(f"JSON inválido em {relativo}: {exc}")
            continue
        if relativo.endswith("settings.example.json") or relativo.endswith("settings.json"):
            if "hooks" not in dados:
                rel.erro(f"{relativo} precisa da chave 'hooks'.")
            else:
                hooks = dados["hooks"]
                if "PreToolUse" not in hooks or "UserPromptSubmit" not in hooks:
                    rel.erro(f"{relativo} precisa dos hooks PreToolUse e UserPromptSubmit.")
        if relativo.endswith("dados_publicos_sgs.json"):
            series = dados.get("series", {})
            for codigo in ("432", "433", "13522", "1"):
                if codigo not in series:
                    rel.erro(f"Série SGS {codigo} ausente no JSON de exemplo.")


def validar_comandos(rel: Relatorio) -> None:
    for relativo, trechos in COMANDOS.items():
        caminho = RAIZ / relativo
        if not caminho.is_file():
            continue
        texto = _ler(caminho)
        if not texto.startswith("---"):
            rel.erro(f"{relativo} precisa de frontmatter YAML.")
        if "description:" not in texto.split("---", 2)[1]:
            rel.erro(f"{relativo} precisa de 'description' no frontmatter.")
        for trecho in trechos:
            if trecho.lower() not in texto.lower():
                rel.erro(f"{relativo} não contém o trecho obrigatório: {trecho}")


def validar_templates(rel: Relatorio) -> None:
    for relativo, trechos in TEMPLATES.items():
        caminho = RAIZ / relativo
        if not caminho.is_file():
            continue
        texto = _ler(caminho)
        for trecho in trechos:
            if trecho.lower() not in texto.lower():
                rel.erro(f"{relativo} não contém o trecho obrigatório: {trecho}")


def validar_portugues(rel: Relatorio) -> None:
    for relativo in ARQUIVOS_TEXTO_PT:
        caminho = RAIZ / relativo
        if not caminho.is_file():
            continue
        texto = _ler(caminho).lower()
        if not any(marca in texto for marca in MARCAS_PT):
            rel.erro(f"{relativo} não parece estar em português brasileiro.")


def validar_exemplos(rel: Relatorio) -> None:
    sol = RAIZ / "examples/auditoria-contrato-erc20/CofreExemplo.sol"
    if sol.is_file():
        texto = _ler(sol)
        if "VULNERABILIDADE DIDATICA" not in texto:
            rel.erro("CofreExemplo.sol precisa marcar as vulnerabilidades didáticas.")
        if "NAO implantar" not in texto and "NÃO implantar" not in texto:
            rel.erro("CofreExemplo.sol precisa do aviso para não implantar.")

    csv_path = RAIZ / "examples/credito-explicavel/dados_sinteticos.csv"
    if csv_path.is_file():
        linhas = _ler(csv_path).strip().splitlines()
        if len(linhas) < 10:
            rel.erro("O dataset sintético de crédito precisa de cabeçalho e várias linhas.")
        cabecalho = linhas[0]
        if "id_sintetico" not in cabecalho:
            rel.erro("O CSV sintético precisa da coluna id_sintetico.")
        if "cpf" in cabecalho.lower():
            rel.erro("O CSV sintético não deve ter coluna de CPF.")

    readme = RAIZ / "README.md"
    if readme.is_file():
        texto = _ler(readme)
        for badge in ("Licença", "CI", "Claude Code"):
            if badge not in texto:
                rel.erro(f"README.md precisa do badge ou menção: {badge}")


def validar_segredos_versionados(rel: Relatorio) -> None:
    for caminho in RAIZ.rglob("*"):
        if not caminho.is_file():
            continue
        relativo = caminho.relative_to(RAIZ).as_posix()
        if relativo.startswith(".git/"):
            continue
        if relativo in PULAR_VARREDURA:
            continue
        if caminho.suffix.lower() not in EXTENSOES_VARREDURA and caminho.name not in {".env.example"}:
            continue
        # Os testes constroem segredos sintéticos em tempo de execução; o fonte
        # não deve conter valores reais. Ainda assim varremos o arquivo.
        try:
            texto = caminho.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            rel.erro(f"Arquivo não está em UTF-8: {relativo}")
            continue
        achados = vs.varrer_texto(texto, caminho=relativo)
        # Documentação e o próprio hook mencionam categorias; só bloqueamos
        # achados concretos de segredo ou documento.
        graves = [
            a
            for a in achados
            if a.categoria in {"chave_privada_evm", "frase_semente", "api_key", "cpf", "cnpj", "arquivo_env"}
        ]
        if graves:
            categorias = ", ".join(sorted({a.categoria for a in graves}))
            rel.erro(f"Possível segredo em {relativo}: {categorias}")


def validar_hook_executavel(rel: Relatorio) -> None:
    wrapper = RAIZ / ".claude/hooks/verificar-segredos.sh"
    if wrapper.is_file():
        conteudo = _ler(wrapper)
        if "verificar_segredos.py" not in conteudo:
            rel.erro("O wrapper do hook precisa chamar verificar_segredos.py.")
        if "python3" not in conteudo:
            rel.erro("O wrapper do hook precisa invocar python3.")


def executar() -> Relatorio:
    rel = Relatorio()
    validar_existencia(rel)
    validar_jsons(rel)
    validar_comandos(rel)
    validar_templates(rel)
    validar_portugues(rel)
    validar_exemplos(rel)
    validar_hook_executavel(rel)
    validar_segredos_versionados(rel)
    return rel


def main() -> int:
    rel = executar()
    if rel.ok():
        print("Validação concluída: repositório íntegro.")
        return 0
    print("Validação encontrou problemas:", file=sys.stderr)
    for erro in rel.erros:
        print(f"- {erro}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
