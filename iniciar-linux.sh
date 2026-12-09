#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

APPIMAGE="$SCRIPT_DIR/Lonely-Switch-Save-Bridge-x86_64.AppImage"
if [[ -f "$APPIMAGE" ]]; then
  chmod +x "$APPIMAGE"
  exec "$APPIMAGE" "$@"
fi

BUNDLED="$SCRIPT_DIR/LonelySwitchSaveBridge/LonelySwitchSaveBridge"
if [[ -x "$BUNDLED" ]]; then
  exec "$BUNDLED" "$@"
fi

if ! command -v python3 >/dev/null 2>&1; then
  echo "Baixe a versão AppImage pronta. Ela não exige Python:"
  echo "https://github.com/L0nker/Lonely-Switch-Save-Bridge/releases"
  exit 1
fi

if ! python3 -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)' >/dev/null 2>&1; then
  echo "A execução pelo código-fonte exige Python 3.10+."
  echo "Para usuários finais, baixe a versão AppImage pronta:"
  echo "https://github.com/L0nker/Lonely-Switch-Save-Bridge/releases"
  exit 1
fi

if ! python3 -c 'import tkinter' >/dev/null 2>&1; then
  echo "A execução pelo código-fonte exige Tkinter."
  echo "Para usuários finais, baixe a versão AppImage pronta:"
  echo "https://github.com/L0nker/Lonely-Switch-Save-Bridge/releases"
  exit 1
fi

cd "$SCRIPT_DIR"
exec python3 lonely_switch_save_bridge.py "$@"
