"""Testes de integridade do repositório e do script de validação."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "scripts"))

import validar_repo  # noqa: E402


class TestesValidacaoRepositorio(unittest.TestCase):
    def test_script_de_validacao_passa(self) -> None:
        rel = validar_repo.executar()
        self.assertTrue(rel.ok(), msg="\n".join(rel.erros))

    def test_cli_validar_repo_retorna_zero(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(RAIZ / "scripts" / "validar_repo.py")],
            cwd=RAIZ,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        self.assertIn("íntegro", proc.stdout)

    def test_settings_example_e_json_valido(self) -> None:
        caminho = RAIZ / ".claude" / "settings.example.json"
        dados = json.loads(caminho.read_text(encoding="utf-8"))
        comando = dados["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
        self.assertIn("verificar-segredos.sh", comando)

    def test_comandos_slash_existem(self) -> None:
        pasta = RAIZ / ".claude" / "commands"
        nomes = {p.name for p in pasta.glob("*.md")}
        esperados = {
            "analisar-macro.md",
            "auditar-solidity.md",
            "revisar-compliance-ia.md",
            "gerar-memo-investimento.md",
        }
        self.assertTrue(esperados.issubset(nomes))

    def test_templates_de_dominio_existem(self) -> None:
        for relativo in (
            "templates/investimentos-macro/CLAUDE.md",
            "templates/web3-auditoria/CLAUDE.md",
            "templates/governanca-ia-financas/CLAUDE.md",
        ):
            self.assertTrue((RAIZ / relativo).is_file(), relativo)

    def test_licenca_mit_preservada(self) -> None:
        texto = (RAIZ / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("MIT License", texto)
        self.assertIn("patriciotavares", texto)

    def test_dataset_sintetico_sem_cpf(self) -> None:
        texto = (RAIZ / "examples/credito-explicavel/dados_sinteticos.csv").read_text(encoding="utf-8")
        self.assertIn("CLI-0001", texto)
        self.assertNotIn("cpf", texto.lower())


if __name__ == "__main__":
    unittest.main()
