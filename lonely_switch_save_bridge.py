#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lonely Switch Save Bridge: prepara backups Pokopia Fritchii para JKSV."""
from __future__ import annotations

import hashlib
import os
import re
import sys
import zipfile
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path, PurePosixPath

try:
    import tkinter as tk
    from tkinter import filedialog, messagebox, ttk
except ImportError:
    tk = None
    filedialog = messagebox = ttk = None

APP_NAME = "Lonely Switch Save Bridge"
APP_VERSION = "1.0.0"
SOURCE_TITLE_ID = "0400A3A01EE4C000"
TARGET_TITLE_ID = "0100289584648000"
GAME_NAME = "Pokopia"
REQUIRED_FILES = (
    "B00/CMNDAT.BIN", "B00/SCSHDAT.BIN", "B00/STGDAT01.BIN",
    "G00/CMNDAT.BIN", "G00/SCSHDAT.BIN", "G00/STGDAT01.BIN",
    "S00/SYDAT.BIN",
)
MAX_ENTRIES = 50000
MAX_UNCOMPRESSED = 2 * 1024 * 1024 * 1024


class ConversionError(Exception):
    """Erro esperado durante a validação ou conversão."""


@dataclass
class SaveSource:
    data: dict[str, bytes]
    origin: str
    hashes: dict[str, str]


@dataclass
class MetaSource:
    data: bytes
    origin: str


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _zip_names(archive: zipfile.ZipFile) -> list[str]:
    infos = archive.infolist()
    if len(infos) > MAX_ENTRIES:
        raise ConversionError("O ZIP contém entradas demais.")
    if sum(item.file_size for item in infos) > MAX_UNCOMPRESSED:
        raise ConversionError("O ZIP excede o limite descompactado de 2 GB.")
    corrupt = archive.testzip()
    if corrupt:
        raise ConversionError(f"ZIP corrompido: {corrupt}")
    result = []
    for item in infos:
        name = item.filename.replace("\\", "/").lstrip("/")
        if ".." not in PurePosixPath(name).parts:
            result.append(name.rstrip("/"))
    return result


def _load_root(archive: zipfile.ZipFile, names: list[str]) -> SaveSource:
    name_set = set(names)
    candidates = []
    suffix = "/B00/CMNDAT.BIN"
    for name in names:
        if name.endswith(suffix):
            root = name[:-len(suffix)]
            if all(f"{root}/{rel}" in name_set for rel in REQUIRED_FILES):
                exact = PurePosixPath(root).name.upper() == SOURCE_TITLE_ID
                candidates.append((root, exact))
    if all(rel in name_set for rel in REQUIRED_FILES):
        candidates.append(("", True))
    exact = [root for root, is_exact in candidates if is_exact]
    roots = exact or [root for root, _ in candidates]
    roots = list(dict.fromkeys(roots))
    if not roots:
        raise ConversionError(f"Save de Pokopia incompleto. Esperava os arquivos B00/G00/S00 e o Title ID {SOURCE_TITLE_ID}.")
    loaded = []
    for root in roots:
        loaded.append({rel: archive.read(f"{root}/{rel}" if root else rel) for rel in REQUIRED_FILES})
    first = loaded[0]
    if any(any(item[key] != first[key] for key in REQUIRED_FILES) for item in loaded[1:]):
        raise ConversionError("O ZIP contém mais de um perfil de Pokopia com dados diferentes. Exporte somente o usuário correto.")
    return SaveSource(first, f"{archive.filename} :: {roots[0] or '(raiz)'}", {k: sha256(v) for k, v in first.items()})


def read_fritchii_source(path: Path) -> SaveSource:
    path = Path(path)
    if path.is_file() and zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            _zip_names(archive)
            return _load_root(archive, _zip_names(archive))
    if path.is_dir():
        roots = []
        if all((path / rel).is_file() for rel in REQUIRED_FILES):
            roots = [path]
        else:
            for folder in path.rglob("*"):
                if folder.is_dir() and folder.name.upper() == SOURCE_TITLE_ID and all((folder / rel).is_file() for rel in REQUIRED_FILES):
                    roots.append(folder)
            if not roots:
                roots = [folder for folder in path.rglob("*") if folder.is_dir() and all((folder / rel).is_file() for rel in REQUIRED_FILES)]
        if not roots:
            raise ConversionError("Não encontrei os sete arquivos necessários na pasta selecionada.")
        data_sets = [{rel: (folder / rel).read_bytes() for rel in REQUIRED_FILES} for folder in roots]
        if any(any(data[key] != data_sets[0][key] for key in REQUIRED_FILES) for data in data_sets[1:]):
            raise ConversionError("A pasta contém mais de um save com dados diferentes.")
        data = data_sets[0]
        return SaveSource(data, str(roots[0]), {k: sha256(v) for k, v in data.items()})
    raise ConversionError("Selecione um ZIP do Fritchii ou uma pasta extraída.")


def read_jksv_template(path: Path) -> MetaSource:
    path = Path(path)
    if path.is_file() and zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            names = _zip_names(archive)
            candidates = []
            for name in names:
                if PurePosixPath(name).name == ".nx_save_meta.bin":
                    data = archive.read(name)
                    if data.startswith(b"JKSV"):
                        parent = str(PurePosixPath(name).parent)
                        sibling_set = set(names)
                        siblings = all(f"{parent}/{rel}" in sibling_set for rel in REQUIRED_FILES)
                        candidates.append((siblings, len(PurePosixPath(name).parts), name, data))
            if not candidates:
                raise ConversionError("Não encontrei .nx_save_meta.bin válido. Selecione um backup de referência criado pelo JKSV.")
            candidates.sort(reverse=True)
            _, _, name, data = candidates[0]
            return MetaSource(data, f"{path.name} :: {name}")
    if path.is_dir():
        candidates = [item for item in path.rglob(".nx_save_meta.bin") if item.is_file()]
        candidates = [item for item in candidates if item.read_bytes().startswith(b"JKSV")]
        if not candidates:
            raise ConversionError("Não encontrei .nx_save_meta.bin válido no backup selecionado.")
        candidates.sort(key=lambda item: len(item.parts), reverse=True)
        return MetaSource(candidates[0].read_bytes(), str(candidates[0]))
    raise ConversionError("Selecione um ZIP ou pasta de backup JKSV.")


def sanitize_name(value: str) -> str:
    name = re.sub(r"[^A-Za-z0-9._ -]", "", value).strip(" .")
    if not name:
        raise ConversionError("Informe um nome válido para o backup.")
    return name[:80]


def build_conversion(source: SaveSource, meta: MetaSource, output: Path, name: str):
    output = Path(output).expanduser()
    name = sanitize_name(name)
    base = output / "JKSV" / "Pokopia"
    folder = base / name
    archive_path = base / f"{name}.zip"
    report_path = output / f"{name}-RELATORIO.txt"
    if folder.exists() or archive_path.exists() or report_path.exists():
        raise ConversionError("Já existe um resultado com esse nome. Escolha outro nome para não sobrescrever backups.")
    folder.mkdir(parents=True, exist_ok=False)
    (folder / ".nx_save_meta.bin").write_bytes(meta.data)
    for rel, data in source.data.items():
        target = folder / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.write(folder / ".nx_save_meta.bin", ".nx_save_meta.bin")
        for rel in REQUIRED_FILES:
            archive.write(folder / rel, rel)
    lines = [
        f"{APP_NAME} {APP_VERSION}", f"Jogo: {GAME_NAME}",
        f"Title ID origem: {SOURCE_TITLE_ID}", f"Title ID destino: {TARGET_TITLE_ID}",
        f"Origem: {source.origin}", f"Metadado: {meta.origin}", "",
        "SHA-256 dos arquivos de save:",
    ]
    lines.extend(f"{digest}  {rel}" for rel, digest in source.hashes.items())
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return folder, archive_path, report_path


class App(tk.Tk if tk else object):
    def __init__(self):
        if tk is None:
            raise SystemExit("Tkinter não está instalado. Consulte README.md.")
        super().__init__()
        self.title(f"{APP_NAME} {APP_VERSION}")
        self.geometry("820x620")
        self.minsize(700, 560)
        self.source = tk.StringVar()
        self.template = tk.StringVar()
        self.output = tk.StringVar(value=str(Path.home() / "LonelySwitchSaveBridge"))
        self.name = tk.StringVar(value=f"Pokopia-Fritchii-{datetime.now():%Y%m%d-%H%M}")
        self.status = tk.StringVar(value="Selecione os arquivos para começar.")
        self._build()

    def _build(self):
        root = ttk.Frame(self, padding=20)
        root.pack(fill="both", expand=True)
        ttk.Label(root, text=APP_NAME, font=("TkDefaultFont", 20, "bold")).pack(anchor="w")
        ttk.Label(root, text="Pokopia • Fritchii / Switch 2 → JKSV / Switch 1").pack(anchor="w", pady=(0, 14))
        self._file_row(root, "1. Save exportado pelo Fritchii", self.source, self.choose_source)
        self._file_row(root, "2. Backup de referência do JKSV", self.template, self.choose_template)
        self._entry_row(root, "3. Pasta de saída", self.output, self.choose_output)
        self._entry_row(root, "4. Nome do backup", self.name)
        ttk.Label(root, text="O programa copia os sete arquivos B00/G00/S00 sem alterar seus bytes e reutiliza o .nx_save_meta.bin do backup JKSV de referência.").pack(anchor="w", pady=10)
        buttons = ttk.Frame(root)
        buttons.pack(anchor="w", pady=8)
        ttk.Button(buttons, text="Analisar e converter", command=self.convert).pack(side="left")
        ttk.Button(buttons, text="Abrir pasta de saída", command=self.open_output).pack(side="left", padx=8)
        self.log = tk.Text(root, height=12, state="disabled")
        self.log.pack(fill="both", expand=True, pady=8)
        ttk.Label(root, textvariable=self.status).pack(anchor="w")

    def _file_row(self, parent, label, variable, callback):
        frame = ttk.LabelFrame(parent, text=label, padding=8)
        frame.pack(fill="x", pady=6)
        row = ttk.Frame(frame)
        row.pack(fill="x")
        ttk.Entry(row, textvariable=variable).pack(side="left", fill="x", expand=True)
        ttk.Button(row, text="Selecionar...", command=callback).pack(side="left", padx=6)

    def _entry_row(self, parent, label, variable, callback=None):
        frame = ttk.LabelFrame(parent, text=label, padding=8)
        frame.pack(fill="x", pady=6)
        row = ttk.Frame(frame)
        row.pack(fill="x")
        ttk.Entry(row, textvariable=variable).pack(side="left", fill="x", expand=True)
        if callback:
            ttk.Button(row, text="Escolher...", command=callback).pack(side="left", padx=6)

    def choose_source(self):
        choice = messagebox.askyesnocancel("Origem", "Selecionar ZIP? Sim = ZIP; Não = pasta extraída.")
        if choice is None:
            return
        selected = filedialog.askopenfilename(filetypes=[("ZIP", "*.zip")]) if choice else filedialog.askdirectory()
        if selected:
            self.source.set(selected)

    def choose_template(self):
        choice = messagebox.askyesnocancel("Backup JKSV", "Selecionar ZIP? Sim = ZIP; Não = pasta.")
        if choice is None:
            return
        selected = filedialog.askopenfilename(filetypes=[("ZIP", "*.zip")]) if choice else filedialog.askdirectory()
        if selected:
            self.template.set(selected)

    def choose_output(self):
        selected = filedialog.askdirectory()
        if selected:
            self.output.set(selected)

    def log_line(self, text):
        self.log.configure(state="normal")
        self.log.insert("end", text + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")
        self.update_idletasks()

    def convert(self):
        try:
            source_path, template_path = Path(self.source.get()), Path(self.template.get())
            if not source_path.exists() or not template_path.exists() or not self.output.get().strip():
                raise ConversionError("Selecione a origem, o backup JKSV de referência e a pasta de saída.")
            self.status.set("Analisando...")
            source = read_fritchii_source(source_path)
            self.log_line(f"Save localizado: {source.origin}")
            self.log_line(f"Arquivos validados: {len(source.data)}/7")
            meta = read_jksv_template(template_path)
            self.log_line(f"Metadados localizados: {meta.origin}")
            folder, zipped, report = build_conversion(source, meta, Path(self.output.get()), self.name.get())
            self.log_line("CONVERSÃO CONCLUÍDA")
            self.log_line(f"Pasta: {folder}")
            self.log_line(f"ZIP: {zipped}")
            self.log_line(f"Relatório: {report}")
            self.status.set("Conversão concluída. Copie somente uma alternativa para /JKSV/Pokopia/ no microSD.")
            messagebox.showinfo(APP_NAME, f"Conversão concluída!\n\n{folder}\n\n{zipped}\n\nCopie somente uma alternativa para o microSD.")
        except (ConversionError, OSError, zipfile.BadZipFile) as exc:
            self.status.set("A conversão não foi concluída.")
            self.log_line(f"ERRO: {exc}")
            messagebox.showerror(APP_NAME, str(exc))

    def open_output(self):
        path = Path(self.output.get()).expanduser()
        path.mkdir(parents=True, exist_ok=True)
        if sys.platform.startswith("win"):
            os.startfile(path)
        elif sys.platform == "darwin":
            os.system(f'open "{path}"')
        else:
            os.system(f'xdg-open "{path}" >/dev/null 2>&1 &')


def main():
    if tk is None:
        raise SystemExit("Tkinter não está instalado. Consulte README.md.")
    App().mainloop()


if __name__ == "__main__":
    main()
