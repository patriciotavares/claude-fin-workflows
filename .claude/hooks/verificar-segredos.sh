#!/usr/bin/env bash
# Encaminha o evento do Claude Code para o verificador em Python.
# Mantém mensagens em PT-BR e o código de saída 2 quando houver bloqueio.

set -euo pipefail

RAIZ_PROJETO="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}"
SCRIPT_PYTHON="${RAIZ_PROJETO}/.claude/hooks/verificar_segredos.py"

if [[ ! -f "${SCRIPT_PYTHON}" ]]; then
  echo "Hook de segurança não encontrado em ${SCRIPT_PYTHON}." >&2
  exit 1
fi

# No Windows, python3 pode ser só o atalho da Microsoft Store: existe no PATH,
# mas não executa. Por isso cada candidato é testado antes do uso.
PYTHON=""
for candidato in python3 python; do
  if "${candidato}" -c 'import sys; sys.exit(sys.version_info < (3, 10))' </dev/null >/dev/null 2>&1; then
    PYTHON="${candidato}"
    break
  fi
done

if [[ -z "${PYTHON}" ]]; then
  echo "Python 3.10 ou superior é necessário para executar o hook verificar_segredos." >&2
  exit 1
fi

export PYTHONUTF8=1
exec "${PYTHON}" "${SCRIPT_PYTHON}" --hook
