"""Testes do hook verificar_segredos com casos sintéticos positivos e negativos."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / ".claude" / "hooks"))

import verificar_segredos as vs  # noqa: E402


def _cpf_sintetico_valido() -> str:
    """Gera um CPF com dígitos verificadores válidos, apenas para teste local."""
    base = [3, 9, 0, 5, 3, 3, 4, 4, 7]
    soma1 = sum(n * p for n, p in zip(base, range(10, 1, -1)))
    d1 = (soma1 * 10) % 11
    d1 = 0 if d1 == 10 else d1
    dez = base + [d1]
    soma2 = sum(n * p for n, p in zip(dez, range(11, 1, -1)))
    d2 = (soma2 * 10) % 11
    d2 = 0 if d2 == 10 else d2
    return "".join(str(n) for n in base + [d1, d2])


def _cnpj_sintetico_valido() -> str:
    base = [1, 2, 3, 4, 5, 6, 7, 8, 0, 0, 0, 1]
    pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    pesos2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
    soma1 = sum(n * p for n, p in zip(base, pesos1))
    d1 = 11 - (soma1 % 11)
    d1 = 0 if d1 >= 10 else d1
    treze = base + [d1]
    soma2 = sum(n * p for n, p in zip(treze, pesos2))
    d2 = 11 - (soma2 % 11)
    d2 = 0 if d2 >= 10 else d2
    return "".join(str(n) for n in treze + [d2])


def _chave_evm_sintetica() -> str:
    return "0x" + ("ab" * 32)


def _api_key_sintetica() -> str:
    return "sk-ant-" + ("A1b2C3d4E5f6G7h8")


def _frase_semente_sintetica() -> str:
    # Vetor público de teste BIP39; não corresponde a carteira com fundos neste projeto.
    return "abandon " * 11 + "about"


class TestesDigitosVerificadores(unittest.TestCase):
    def test_cpf_invalido_repetido(self) -> None:
        self.assertFalse(vs.cpf_tem_digitos_validos("11111111111"))

    def test_cpf_sintetico_gerado_e_valido(self) -> None:
        self.assertTrue(vs.cpf_tem_digitos_validos(_cpf_sintetico_valido()))

    def test_cnpj_sintetico_gerado_e_valido(self) -> None:
        self.assertTrue(vs.cnpj_tem_digitos_validos(_cnpj_sintetico_valido()))


class TestesDeteccaoPositiva(unittest.TestCase):
    def test_bloqueia_chave_privada_rotulada(self) -> None:
        texto = "PRIVATE_KEY=" + _chave_evm_sintetica()
        achados = vs.varrer_texto(texto)
        self.assertTrue(any(a.categoria == "chave_privada_evm" for a in achados))

    def test_bloqueia_chave_privada_0x(self) -> None:
        achados = vs.varrer_texto("usar " + _chave_evm_sintetica() + " na carteira")
        self.assertTrue(any(a.categoria == "chave_privada_evm" for a in achados))

    def test_bloqueia_frase_semente(self) -> None:
        achados = vs.varrer_texto("minha seed: " + _frase_semente_sintetica())
        self.assertTrue(any(a.categoria == "frase_semente" for a in achados))

    def test_bloqueia_api_key(self) -> None:
        achados = vs.varrer_texto("token " + _api_key_sintetica())
        self.assertTrue(any(a.categoria == "api_key" for a in achados))

    def test_bloqueia_arquivo_env(self) -> None:
        achados = vs.varrer_texto("conteudo", caminho="/tmp/projeto/.env")
        self.assertTrue(any(a.categoria == "arquivo_env" for a in achados))

    def test_bloqueia_comando_cat_env(self) -> None:
        achados = vs.varrer_texto("", comando="cat .env")
        self.assertTrue(any(a.categoria == "arquivo_env" for a in achados))

    def test_bloqueia_cpf_nao_sintetico(self) -> None:
        cpf = _cpf_sintetico_valido()
        achados = vs.varrer_texto(f"cliente {cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}")
        self.assertTrue(any(a.categoria == "cpf" for a in achados))

    def test_bloqueia_cnpj_nao_sintetico(self) -> None:
        cnpj = _cnpj_sintetico_valido()
        formatado = f"{cnpj[:2]}.{cnpj[2:5]}.{cnpj[5:8]}/{cnpj[8:12]}-{cnpj[12:]}"
        achados = vs.varrer_texto(f"empresa {formatado}")
        self.assertTrue(any(a.categoria == "cnpj" for a in achados))


class TestesDeteccaoNegativa(unittest.TestCase):
    def test_permite_texto_macro_publico(self) -> None:
        texto = "Selic meta em 13,75% a.a. e IPCA acumulado em 12 meses de 4,82%."
        self.assertEqual(vs.varrer_texto(texto), [])

    def test_permite_hash_de_transacao_rotulado(self) -> None:
        texto = "hash da transação: " + _chave_evm_sintetica()
        achados = vs.varrer_texto(texto)
        self.assertFalse(any(a.categoria == "chave_privada_evm" for a in achados))

    def test_permite_env_example(self) -> None:
        achados = vs.varrer_texto("BCB_SGS_BASE_URL=https://api.bcb.gov.br", caminho=".env.example")
        self.assertEqual(achados, [])

    def test_permite_cpf_com_marcador_sintetico(self) -> None:
        cpf = _cpf_sintetico_valido()
        texto = f"CPF sintético de teste: {cpf}"
        achados = vs.varrer_texto(texto)
        self.assertFalse(any(a.categoria == "cpf" for a in achados))

    def test_permite_cpf_checksum_invalido(self) -> None:
        achados = vs.varrer_texto("documento 123.456.789-00")
        self.assertFalse(any(a.categoria == "cpf" for a in achados))

    def test_permite_placeholder_de_api(self) -> None:
        achados = vs.varrer_texto("PROVEDOR_API_KEY=sua_chave_aqui")
        self.assertFalse(any(a.categoria == "api_key" for a in achados))

    def test_lista_bip39_nao_e_tratada_como_seed(self) -> None:
        caminho = RAIZ / ".claude" / "hooks" / "bip39_english.txt"
        conteudo = caminho.read_text(encoding="utf-8")
        achados = vs.varrer_texto(conteudo, caminho=str(caminho))
        self.assertFalse(any(a.categoria == "frase_semente" for a in achados))


class TestesEventoHook(unittest.TestCase):
    def test_pretooluse_bloqueia_write_com_segredo(self) -> None:
        evento = {
            "hook_event_name": "PreToolUse",
            "tool_name": "Write",
            "tool_input": {
                "file_path": "vazamento.txt",
                "content": "PRIVATE_KEY=" + _chave_evm_sintetica(),
            },
        }
        achados = vs.analisar_evento(evento)
        self.assertTrue(achados)

    def test_userpromptsubmit_bloqueia_seed(self) -> None:
        evento = {
            "hook_event_name": "UserPromptSubmit",
            "prompt": "guarde esta frase: " + _frase_semente_sintetica(),
        }
        achados = vs.analisar_evento(evento)
        self.assertTrue(any(a.categoria == "frase_semente" for a in achados))

    def test_cli_hook_retorna_codigo_2(self) -> None:
        evento = {
            "hook_event_name": "PreToolUse",
            "tool_name": "Bash",
            "tool_input": {"command": "echo " + _api_key_sintetica()},
        }
        proc = subprocess.run(
            [sys.executable, str(RAIZ / ".claude" / "hooks" / "verificar_segredos.py"), "--hook"],
            input=json.dumps(evento),
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 2)
        self.assertIn("Bloqueio de segurança", proc.stderr)

    def test_cli_hook_libera_comando_limpo(self) -> None:
        evento = {
            "hook_event_name": "PreToolUse",
            "tool_name": "Bash",
            "tool_input": {"command": "python3 scripts/validar_repo.py"},
        }
        proc = subprocess.run(
            [sys.executable, str(RAIZ / ".claude" / "hooks" / "verificar_segredos.py"), "--hook"],
            input=json.dumps(evento),
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0)


class TestesPowerShell(unittest.TestCase):
    @staticmethod
    def _analisar(comando: str) -> list[vs.Achado]:
        return vs.analisar_evento(
            {
                "hook_event_name": "PreToolUse",
                "tool_name": "PowerShell",
                "tool_input": {"command": comando},
            }
        )

    def test_matcher_cobre_ferramentas_esperadas(self) -> None:
        esperadas = {"Bash", "PowerShell", "Read", "Write", "Edit"}
        for nome in ("settings.json", "settings.example.json"):
            with self.subTest(arquivo=nome):
                dados = json.loads((RAIZ / ".claude" / nome).read_text(encoding="utf-8"))
                matcher = dados["hooks"]["PreToolUse"][0]["matcher"]
                self.assertTrue(esperadas.issubset(matcher.split("|")), matcher)

    def test_bloqueia_leitura_de_env(self) -> None:
        for comando in (
            "Get-Content .env",
            "get-content -Path '.\\.env' -Raw",
            "gc .env",
            "$x = (gc .env.local)",
            "Select-String -Pattern TOKEN -Path .env",
        ):
            with self.subTest(comando=comando):
                achados = self._analisar(comando)
                self.assertTrue(any(a.categoria == "arquivo_env" for a in achados))

    def test_bloqueia_escrita_em_env(self) -> None:
        for comando in (
            "Set-Content .env 'A=1'",
            "'A=1' | Set-Content -Path .env",
            "'A=1' | Out-File .env -Encoding utf8",
            "Add-Content .env 'A=1'",
            "Copy-Item .env copia.txt",
        ):
            with self.subTest(comando=comando):
                achados = self._analisar(comando)
                self.assertTrue(any(a.categoria == "arquivo_env" for a in achados))

    def test_permite_comandos_sem_env_sensivel(self) -> None:
        for comando in (
            "Get-Content README.md",
            "gc .env.example",
            "Set-Content notas.txt 'Selic'",
            "Get-ChildItem env:PATH",
        ):
            with self.subTest(comando=comando):
                self.assertEqual(self._analisar(comando), [])


if __name__ == "__main__":
    unittest.main()
