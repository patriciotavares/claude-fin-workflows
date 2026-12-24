#!/usr/bin/env python3
"""Hook de segurança do Claude Code: bloqueia vazamento acidental de segredos.

Lê o JSON do evento em stdin (PreToolUse ou UserPromptSubmit) e inspeciona
comandos, conteúdos de arquivo e o texto do prompt. Também pode ser usado
pela linha de comando para varrer arquivos ou texto avulso.

Códigos de saída:
- 0: nenhum achado bloqueante
- 2: operação bloqueada (padrão do Claude Code para hooks)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

CODIGO_BLOQUEIO = 2
CODIGO_OK = 0

# Documentos de teste amplamente publicados em material didático brasileiro.
# Continuam sendo tratados como sintéticos mesmo com dígitos verificadores válidos.
CPFS_SINTETICOS_PERMITIDOS = {
    "52998224725",
    "11144477735",
}
CNPJS_SINTETICOS_PERMITIDOS = {
    "11222333000181",
    "04252011000110",
}

MARCADORES_SINTETICOS = (
    "sintetico",
    "sintético",
    "sintética",
    "sintetica",
    "ficticio",
    "fictício",
    "ficticia",
    "fictícia",
    "exemplo didatico",
    "exemplo didático",
    "dados sinteticos",
    "dados sintéticos",
    "cpf de teste",
    "cnpj de teste",
    "documento de teste",
)

NOMES_ENV_PERMITIDOS = {".env.example", ".env.sample", ".env.modelo"}

PADRAO_CHAVE_PRIVADA_ROTULADA = re.compile(
    r"(?i)(private[_-]?key|chave[_-]?privada|privkey|secret[_-]?key)"
    r"""['"]?\s*[:=]\s*['"]?(?:0x)?([0-9a-fA-F]{64})\b"""
)
PADRAO_CHAVE_PRIVADA_0X = re.compile(r"\b0x([0-9a-fA-F]{64})\b")
PADRAO_HASH_PUBLICO = re.compile(
    r"(?i)(tx[_-]?hash|transaction[_-]?hash|hash da transa[cç][aã]o|"
    r"block[_-]?hash|hash do bloco|storage[_-]?hash)"
)

PADROES_API_KEY = (
    re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{16,}\b"),
    re.compile(r"\bsk-(?:proj-|live-|test-)?[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    re.compile(r"\bAIza[0-9A-Za-z_\-]{20,}\b"),
    re.compile(
        r"(?i)(api[_-]?key|chave[_-]?de[_-]?api|access[_-]?token|secret[_-]?token)"
        r"""['"]?\s*[:=]\s*['"]?[A-Za-z0-9_\-\.]{16,}"""
    ),
    re.compile(r"(?i)\bBearer\s+[A-Za-z0-9_\-\.]{20,}\b"),
)

PADRAO_CPF = re.compile(r"\b(\d{3}\.?\d{3}\.?\d{3}-?\d{2})\b")
PADRAO_CNPJ = re.compile(r"\b(\d{2}\.?\d{3}\.?\d{3}/?\d{4}-?\d{2})\b")
PADRAO_ENV_COMANDO = re.compile(
    r"(?i)\b(?:cat|less|more|head|tail|nl|bat|type|Get-Content|gc|Select-String|sls)\b"
    r"[^\n]*?(?<![A-Za-z0-9_])(\.env(?:\.[A-Za-z0-9_-]+)?)\b"
)
PADRAO_ENV_REDIRECT = re.compile(
    r"(?i)(?:^|[\s;|&({])(?:echo|printf|tee|cp|mv|install|"
    r"Set-Content|sc|Add-Content|ac|Out-File|Tee-Object|New-Item|ni|"
    r"Copy-Item|copy|cpi|Move-Item|move|mi)\b[^\n]*\.env(?:\.[A-Za-z0-9_-]+)?\b"
)

CAMINHO_LISTA_BIP39 = Path(__file__).resolve().parent / "bip39_english.txt"


@dataclass(frozen=True)
class Achado:
    """Representa um padrão sensível encontrado no texto inspecionado."""

    categoria: str
    mensagem: str
    trecho: str


def _somente_digitos(valor: str) -> str:
    return "".join(ch for ch in valor if ch.isdigit())


def cpf_tem_digitos_validos(cpf: str) -> bool:
    """Valida dígitos verificadores de CPF. Não consulta bases externas."""
    digitos = _somente_digitos(cpf)
    if len(digitos) != 11 or len(set(digitos)) == 1:
        return False
    nums = [int(d) for d in digitos]
    soma1 = sum(n * p for n, p in zip(nums[:9], range(10, 1, -1)))
    d1 = (soma1 * 10) % 11
    d1 = 0 if d1 == 10 else d1
    soma2 = sum(n * p for n, p in zip(nums[:10], range(11, 1, -1)))
    d2 = (soma2 * 10) % 11
    d2 = 0 if d2 == 10 else d2
    return nums[9] == d1 and nums[10] == d2


def cnpj_tem_digitos_validos(cnpj: str) -> bool:
    """Valida dígitos verificadores de CNPJ numérico."""
    digitos = _somente_digitos(cnpj)
    if len(digitos) != 14 or len(set(digitos)) == 1:
        return False
    nums = [int(d) for d in digitos]
    pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    pesos2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    soma1 = sum(n * p for n, p in zip(nums[:12], pesos1))
    d1 = 11 - (soma1 % 11)
    d1 = 0 if d1 >= 10 else d1
    soma2 = sum(n * p for n, p in zip(nums[:13], pesos2))
    d2 = 11 - (soma2 % 11)
    d2 = 0 if d2 >= 10 else d2
    return nums[12] == d1 and nums[13] == d2


def _texto_tem_marcador_sintetico(texto: str) -> bool:
    baixo = texto.lower()
    return any(marcador in baixo for marcador in MARCADORES_SINTETICOS)


def _carregar_lista_bip39() -> set[str]:
    if not CAMINHO_LISTA_BIP39.is_file():
        return set()
    palavras = {
        linha.strip().lower()
        for linha in CAMINHO_LISTA_BIP39.read_text(encoding="utf-8").splitlines()
        if linha.strip()
    }
    return palavras


LISTA_BIP39 = _carregar_lista_bip39()


def _mascarar(trecho: str) -> str:
    limpo = trecho.strip().replace("\n", " ")
    if len(limpo) <= 8:
        return "***"
    return f"{limpo[:4]}…{limpo[-2:]} (mascarado)"


def _nome_arquivo_env_bloqueado(caminho: str) -> bool:
    nome = Path(caminho).name
    if nome in NOMES_ENV_PERMITIDOS:
        return False
    return nome == ".env" or nome.startswith(".env.")


def detectar_frases_semente(texto: str) -> list[Achado]:
    """Detecta sequências de 12/15/18/21/24 palavras da lista BIP39 em inglês."""
    if not LISTA_BIP39:
        return []
    tokens = re.findall(r"[A-Za-z]+", texto.lower())
    achados: list[Achado] = []
    tamanhos = (24, 21, 18, 15, 12)
    i = 0
    while i < len(tokens):
        if tokens[i] not in LISTA_BIP39:
            i += 1
            continue
        j = i
        while j < len(tokens) and tokens[j] in LISTA_BIP39:
            j += 1
        comprimento = j - i
        for tamanho in tamanhos:
            if comprimento >= tamanho:
                frase = " ".join(tokens[i : i + tamanho])
                achados.append(
                    Achado(
                        categoria="frase_semente",
                        mensagem=(
                            "Frase-semente (seed phrase) BIP39 detectada. "
                            "Nunca cole, grave ou versione palavras de recuperação "
                            "de carteira."
                        ),
                        trecho=_mascarar(frase),
                    )
                )
                break
        i = j if j > i else i + 1
    return achados


def detectar_chaves_privadas(texto: str) -> list[Achado]:
    achados: list[Achado] = []
    for match in PADRAO_CHAVE_PRIVADA_ROTULADA.finditer(texto):
        achados.append(
            Achado(
                categoria="chave_privada_evm",
                mensagem=(
                    "Chave privada EVM rotulada detectada. Remova o valor e use "
                    "um cofre de segredos ou variável de ambiente local."
                ),
                trecho=_mascarar(match.group(0)),
            )
        )

    for match in PADRAO_CHAVE_PRIVADA_0X.finditer(texto):
        inicio = max(0, match.start() - 80)
        contexto = texto[inicio : match.end() + 40]
        if PADRAO_HASH_PUBLICO.search(contexto):
            continue
        # Evita duplicar o mesmo valor já capturado pelo padrão rotulado.
        if any(match.group(0)[2:] in achado.trecho for achado in achados):
            continue
        achados.append(
            Achado(
                categoria="chave_privada_evm",
                mensagem=(
                    "Possível chave privada EVM no formato 0x + 64 hexadecimais. "
                    "Se for hash público de transação, rotule explicitamente como "
                    "'hash da transação'."
                ),
                trecho=_mascarar(match.group(0)),
            )
        )
    return achados


def detectar_api_keys(texto: str) -> list[Achado]:
    achados: list[Achado] = []
    vistos: set[str] = set()
    for padrao in PADROES_API_KEY:
        for match in padrao.finditer(texto):
            bruto = match.group(0)
            if bruto in vistos:
                continue
            # Placeholders didáticos não são bloqueados.
            if re.search(r"(?i)(sua[_-]?chave|your[_-]?api|exemplo|placeholder|<.*>|changeme|troque)", bruto):
                continue
            vistos.add(bruto)
            achados.append(
                Achado(
                    categoria="api_key",
                    mensagem=(
                        "Possível chave de API ou token de acesso detectado. "
                        "Não registre credenciais em prompts, commits ou arquivos "
                        "do repositório."
                    ),
                    trecho=_mascarar(bruto),
                )
            )
    return achados


def detectar_documentos(texto: str) -> list[Achado]:
    achados: list[Achado] = []
    sintetico = _texto_tem_marcador_sintetico(texto)

    for match in PADRAO_CPF.finditer(texto):
        bruto = match.group(1)
        digitos = _somente_digitos(bruto)
        if len(digitos) != 11:
            continue
        if not cpf_tem_digitos_validos(digitos):
            continue
        if digitos in CPFS_SINTETICOS_PERMITIDOS or sintetico:
            continue
        achados.append(
            Achado(
                categoria="cpf",
                mensagem=(
                    "CPF com dígitos verificadores válidos detectado sem marcação "
                    "de dado sintético. Use identificadores fictícios ou declare "
                    "explicitamente que o conjunto é sintético."
                ),
                trecho=_mascarar(bruto),
            )
        )

    for match in PADRAO_CNPJ.finditer(texto):
        bruto = match.group(1)
        digitos = _somente_digitos(bruto)
        if len(digitos) != 14:
            continue
        if not cnpj_tem_digitos_validos(digitos):
            continue
        if digitos in CNPJS_SINTETICOS_PERMITIDOS or sintetico:
            continue
        achados.append(
            Achado(
                categoria="cnpj",
                mensagem=(
                    "CNPJ com dígitos verificadores válidos detectado sem marcação "
                    "de dado sintético. Prefira identificadores de exemplo ou "
                    "marque o material como sintético."
                ),
                trecho=_mascarar(bruto),
            )
        )
    return achados


def detectar_arquivo_env(caminho: str | None, comando: str | None = None) -> list[Achado]:
    achados: list[Achado] = []
    if caminho and _nome_arquivo_env_bloqueado(caminho):
        achados.append(
            Achado(
                categoria="arquivo_env",
                mensagem=(
                    f"Operação bloqueada sobre arquivo de ambiente '{Path(caminho).name}'. "
                    "Arquivos .env podem conter segredos e não devem ser lidos, "
                    "escritos nem commitados pelo agente. Use .env.example com "
                    "placeholders."
                ),
                trecho=Path(caminho).name,
            )
        )
    if comando:
        if PADRAO_ENV_COMANDO.search(comando) or (
            ".env" in comando and PADRAO_ENV_REDIRECT.search(comando)
        ):
            # Permite menção explícita a arquivos de exemplo.
            if not any(permitido in comando for permitido in NOMES_ENV_PERMITIDOS):
                achados.append(
                    Achado(
                        categoria="arquivo_env",
                        mensagem=(
                            "Comando tenta ler ou gravar arquivo .env. Essa operação "
                            "foi bloqueada para evitar vazamento de credenciais."
                        ),
                        trecho=_mascarar(comando),
                    )
                )
    return achados


def _eh_lista_bip39(caminho: str | None) -> bool:
    if not caminho:
        return False
    return Path(caminho).name == "bip39_english.txt"


def varrer_texto(texto: str, caminho: str | None = None, comando: str | None = None) -> list[Achado]:
    """Executa todas as regras de detecção sobre um texto."""
    if not texto and not caminho and not comando:
        return []
    achados: list[Achado] = []
    achados.extend(detectar_arquivo_env(caminho, comando))
    if texto:
        achados.extend(detectar_chaves_privadas(texto))
        # A lista oficial BIP39 contém milhares de palavras válidas em sequência
        # alfabética; varrê-la como se fosse uma seed phrase geraria falso positivo.
        if not _eh_lista_bip39(caminho):
            achados.extend(detectar_frases_semente(texto))
        achados.extend(detectar_api_keys(texto))
        achados.extend(detectar_documentos(texto))
    return achados


def _coletar_textos(valor: object) -> Iterable[str]:
    if isinstance(valor, str):
        yield valor
    elif isinstance(valor, dict):
        for item in valor.values():
            yield from _coletar_textos(item)
    elif isinstance(valor, list):
        for item in valor:
            yield from _coletar_textos(item)


def _extrair_caminho(tool_input: dict) -> str | None:
    for chave in ("file_path", "path", "filePath", "notebook_path"):
        valor = tool_input.get(chave)
        if isinstance(valor, str) and valor.strip():
            return valor
    return None


def analisar_evento(evento: dict) -> list[Achado]:
    """Interpreta o payload de hook do Claude Code e devolve os achados."""
    nome_evento = evento.get("hook_event_name") or evento.get("hookEventName") or ""
    achados: list[Achado] = []

    if nome_evento == "UserPromptSubmit" or "prompt" in evento:
        prompt = evento.get("prompt") or ""
        if isinstance(prompt, str):
            achados.extend(varrer_texto(prompt))

    tool_input = evento.get("tool_input") or {}
    if isinstance(tool_input, dict):
        caminho = _extrair_caminho(tool_input)
        comando = tool_input.get("command") if isinstance(tool_input.get("command"), str) else None
        textos = list(_coletar_textos(tool_input))
        texto_unificado = "\n".join(textos)
        achados.extend(varrer_texto(texto_unificado, caminho=caminho, comando=comando))

        # Se o agente for ler um arquivo já existente, inspeciona o conteúdo em disco.
        nome_ferramenta = str(evento.get("tool_name") or "")
        if caminho and nome_ferramenta in {"Read", "Edit", "Write"}:
            caminho_abs = Path(caminho)
            if not caminho_abs.is_absolute():
                base = evento.get("cwd") or os.getcwd()
                caminho_abs = Path(base) / caminho_abs
            if caminho_abs.is_file() and caminho_abs.stat().st_size <= 1_000_000:
                try:
                    conteudo = caminho_abs.read_text(encoding="utf-8", errors="replace")
                except OSError:
                    conteudo = ""
                achados.extend(varrer_texto(conteudo, caminho=str(caminho_abs)))

    # Remove duplicatas preservando a ordem.
    unicos: list[Achado] = []
    vistos: set[tuple[str, str, str]] = set()
    for achado in achados:
        chave = (achado.categoria, achado.mensagem, achado.trecho)
        if chave in vistos:
            continue
        vistos.add(chave)
        unicos.append(achado)
    return unicos


def formatar_relatorio(achados: list[Achado]) -> str:
    linhas = [
        "Bloqueio de segurança: possível vazamento de dado sensível.",
        "O hook verificar_segredos interrompeu a operação. Revise os itens abaixo:",
    ]
    for indice, achado in enumerate(achados, start=1):
        linhas.append(f"{indice}. [{achado.categoria}] {achado.mensagem}")
        linhas.append(f"   Trecho: {achado.trecho}")
    linhas.append(
        "Ação recomendada: remova o segredo, use dado público ou sintético e tente novamente."
    )
    return "\n".join(linhas)


def _emitir_bloqueio(evento: dict, achados: list[Achado]) -> None:
    relatorio = formatar_relatorio(achados)
    print(relatorio, file=sys.stderr)
    nome_evento = evento.get("hook_event_name") or ""
    if nome_evento == "UserPromptSubmit":
        json.dump({"decision": "block", "reason": relatorio}, sys.stdout, ensure_ascii=False)
    else:
        json.dump(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": relatorio,
                }
            },
            sys.stdout,
            ensure_ascii=False,
        )
    sys.stdout.write("\n")


def _ler_stdin() -> str:
    if sys.stdin.isatty():
        return ""
    return sys.stdin.read()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verifica vazamento de segredos em texto, arquivos ou eventos do Claude Code."
    )
    parser.add_argument("--texto", help="Texto avulso a inspecionar.")
    parser.add_argument("--arquivo", action="append", default=[], help="Arquivo a inspecionar.")
    parser.add_argument(
        "--hook",
        action="store_true",
        help="Força o modo hook (lê JSON do Claude Code em stdin).",
    )
    args = parser.parse_args(argv)

    if args.texto or args.arquivo:
        achados: list[Achado] = []
        if args.texto:
            achados.extend(varrer_texto(args.texto))
        for caminho in args.arquivo:
            path = Path(caminho)
            if not path.is_file():
                print(f"Arquivo não encontrado: {caminho}", file=sys.stderr)
                return 1
            conteudo = path.read_text(encoding="utf-8", errors="replace")
            achados.extend(varrer_texto(conteudo, caminho=str(path)))
        if achados:
            print(formatar_relatorio(achados), file=sys.stderr)
            return CODIGO_BLOQUEIO
        print("Nenhum segredo bloqueante encontrado.")
        return CODIGO_OK

    bruto = _ler_stdin()
    if not bruto.strip():
        if args.hook:
            print("Hook sem payload JSON em stdin.", file=sys.stderr)
            return 1
        parser.print_help()
        return 1

    try:
        evento = json.loads(bruto)
    except json.JSONDecodeError as exc:
        print(f"JSON de hook inválido: {exc}", file=sys.stderr)
        return 1

    if not isinstance(evento, dict):
        print("O payload do hook precisa ser um objeto JSON.", file=sys.stderr)
        return 1

    achados = analisar_evento(evento)
    if achados:
        _emitir_bloqueio(evento, achados)
        return CODIGO_BLOQUEIO
    return CODIGO_OK


if __name__ == "__main__":
    sys.exit(main())
