#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 não foi encontrado. Instale Python 3.10 ou superior."
  read -r -p "Pressione Enter para sair..."
  exit 1
fi

if ! python3 -c 'import sys; raise SystemExit(0 if sys.version_info >= (3, 10) else 1)' >/dev/null 2>&1; then
  echo "É necessário Python 3.10 ou superior."
  python3 --version
  read -r -p "Pressione Enter para sair..."
  exit 1
fi

if ! python3 -c 'import tkinter' >/dev/null 2>&1; then
  echo "O módulo Tkinter não está instalado."
  echo "Debian/Ubuntu: sudo apt install python3-tk"
  echo "Fedora: sudo dnf install python3-tkinter"
  echo "Arch Linux: sudo pacman -S tk"
  read -r -p "Pressione Enter para sair..."
  exit 1
fi

python3 lonely_switch_save_bridge.py
