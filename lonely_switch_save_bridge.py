#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lonely Switch Save Bridge: prepara saves do Switch 2 para backups JKSV no Switch 1."""
from __future__ import annotations

import hashlib
import os
import re
import stat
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
APP_VERSION = "1.2.0"
MAX_ENTRIES = 50000
MAX_UNCOMPRESSED = 2 * 1024 * 1024 * 1024


class ConversionError(Exception):
    """Erro esperado durante a validação ou preparação do backup."""


@dataclass
class SaveSource:
    data: dict[str, bytes]
    origin: str
    hashes: dict[str, str]
    matched_files: int
    reference_files: int


@dataclass
class MetaSource:
    data: bytes
    origin: str
    files: dict[str, bytes]
    game_folder: str


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sanitize_name(value: str) -> str:
    name = re.sub(r"[^A-Za-z0-9._ -]", "", value).strip(" .")
    if not name:
        raise ConversionError("Informe um nome válido para o backup.")
    return name[:80]


def _safe_relative_name(name: str) -> str | None:
    """Normaliza um caminho de arquivo recebido de ZIP ou diretório."""
    normalized = name.replace("\\", "/")
    if not normalized or normalized.startswith("/") or re.match(r"^[A-Za-z]:", normalized):
        return None
    parts = [part for part in PurePosixPath(normalized).parts if part not in ("", ".")]
    if not parts or any(part == ".." for part in parts):
        return None
    return "/".join(parts)


def _is_metadata(path: str) -> bool:
    return PurePosixPath(path).name.lower() == ".nx_save_meta.bin"


def _read_zip_files(path: Path) -> dict[str, bytes]:
    try:
        with zipfile.ZipFile(path) as archive:
            infos = archive.infolist()
            if len(infos) > MAX_ENTRIES:
                raise ConversionError("O ZIP contém entradas demais.")
            if sum(item.file_size for item in infos) > MAX_UNCOMPRESSED:
                raise ConversionError("O ZIP excede o limite descompactado de 2 GB.")
            corrupt = archive.testzip()
            if corrupt:
                raise ConversionError(f"ZIP corrompido: {corrupt}")
            files: dict[str, bytes] = {}
            for info in infos:
                if info.is_dir():
                    continue
                mode = info.external_attr >> 16
                if stat.S_ISLNK(mode):
                    raise ConversionError(f"O ZIP contém um link simbólico não permitido: {info.filename}")
                relative = _safe_relative_name(info.filename)
                if relative is None:
                    raise ConversionError(f"Caminho inseguro no ZIP: {info.filename}")
                if relative in files:
                    raise ConversionError(f"O ZIP contém um caminho duplicado: {relative}")
                files[relative] = archive.read(info)
            return files
    except zipfile.BadZipFile as exc:
        raise ConversionError("O arquivo selecionado não é um ZIP válido.") from exc


def _read_directory_files(path: Path) -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    total_size = 0
    for current, dirs, names in os.walk(path, followlinks=False):
        current_path = Path(current)
        dirs[:] = [name for name in dirs if not (current_path / name).is_symlink()]
        for name in names:
            file_path = current_path / name
            if file_path.is_symlink() or not file_path.is_file():
                continue
            relative = _safe_relative_name(file_path.relative_to(path).as_posix())
            if relative is None:
                continue
            if relative in files:
                raise ConversionError(f"Caminho duplicado na pasta selecionada: {relative}")
            total_size += file_path.stat().st_size
            if len(files) >= MAX_ENTRIES:
                raise ConversionError("A pasta contém arquivos demais.")
            if total_size > MAX_UNCOMPRESSED:
                raise ConversionError("A pasta excede o limite de 2 GB.")
            files[relative] = file_path.read_bytes()
    return files


def _read_container(path: Path) -> dict[str, bytes]:
    path = Path(path).expanduser()
    if path.is_file() and zipfile.is_zipfile(path):
        return _read_zip_files(path)
    if path.is_dir():
        return _read_directory_files(path)
    raise ConversionError("Selecione um arquivo ZIP ou uma pasta extraída do save.")


def _metadata_candidates(files: dict[str, bytes]):
    for name, data in files.items():
        if _is_metadata(name) and data.startswith(b"JKSV"):
            parent = str(PurePosixPath(name).parent)
            prefix = "" if parent == "." else parent + "/"
            siblings = {
                file_name[len(prefix):]: file_data
                for file_name, file_data in files.items()
                if file_name.startswith(prefix)
                and file_name != name
                and not _is_metadata(file_name)
                and file_name[len(prefix):]
            }
            yield name, data, siblings


def _infer_game_folder(path: Path, metadata_relative: str) -> str:
    """Tenta aproveitar /JKSV/<jogo>/ do backup original, sem pedir jogo ao usuário."""
    parts = list(PurePosixPath(metadata_relative).parts)
    for index, part in enumerate(parts):
        if part.casefold() == "jksv" and index + 1 < len(parts):
            return sanitize_name(parts[index + 1])

    actual_parts = list(path.resolve().parts)
    for index, part in enumerate(actual_parts):
        if part.casefold() == "jksv" and index + 1 < len(actual_parts):
            return sanitize_name(actual_parts[index + 1])

    if path.is_dir():
        # Seleção da pasta do jogo (/JKSV/<jogo>) ou da pasta de backup
        # (/JKSV/<jogo>/<backup>).
        if path.parent.name.casefold() == "jksv":
            return sanitize_name(path.name)
        if path.parent.parent.name.casefold() == "jksv":
            return sanitize_name(path.parent.name)
    elif path.parent.name.casefold() != "jksv" and path.parent.parent.name.casefold() == "jksv":
        return sanitize_name(path.parent.name)

    return "Importado"


def read_jksv_reference(path: Path) -> MetaSource:
    path = Path(path).expanduser()
    files = _read_container(path)
    candidates = list(_metadata_candidates(files))
    if not candidates:
        raise ConversionError(
            "Não encontrei um .nx_save_meta.bin válido (cabeçalho JKSV). "
            "Selecione um backup de referência criado pelo JKSV no Switch 1."
        )
    candidates.sort(key=lambda item: len(item[2]), reverse=True)
    best_count = len(candidates[0][2])
    best = [item for item in candidates if len(item[2]) == best_count]
    if len(best) > 1:
        signatures = {(item[1], tuple(sorted(item[2].items()))) for item in best}
        if len(signatures) > 1:
            raise ConversionError(
                "O backup selecionado contém mais de um save JKSV possível. "
                "Selecione a pasta ou o ZIP de um único save do Switch 1."
            )
    metadata_name, metadata, reference_files = best[0]
    if not reference_files:
        raise ConversionError(
            "O backup de referência contém metadados, mas nenhum arquivo de save. "
            "Faça um backup JKSV de um save inicial criado dentro do jogo no Switch 1."
        )
    game_folder = _infer_game_folder(path, metadata_name)
    return MetaSource(
        data=metadata,
        origin=f"{path} :: {metadata_name}",
        files=reference_files,
        game_folder=game_folder,
    )


def _candidate_roots(files: dict[str, bytes], reference_paths: set[str]):
    """Localiza automaticamente a raiz do save dentro de ZIPs/pastas com wrappers."""
    prefixes = {""}
    for name in files:
        parts = PurePosixPath(name).parts
        for index in range(1, len(parts)):
            prefixes.add("/".join(parts[:index]) + "/")

    candidates = {}
    for prefix in prefixes:
        relative_files = {
            name[len(prefix):]: data
            for name, data in files.items()
            if name.startswith(prefix) and name != prefix.rstrip("/")
            and name[len(prefix):] and not _is_metadata(name)
        }
        if not relative_files:
            continue
        matched = len(set(relative_files).intersection(reference_paths))
        denominator = min(len(relative_files), len(reference_paths))
        ratio = matched / denominator if denominator else 0.0
        if matched:
            signature = tuple(sorted(relative_files))
            previous = candidates.get(signature)
            if previous and previous[0] != relative_files:
                raise ConversionError(
                    "O arquivo contém mais de um save candidato com a mesma estrutura, mas dados diferentes. "
                    "Exporte somente o perfil de usuário desejado."
                )
            candidates.setdefault(signature, (relative_files, matched, ratio, prefix))
    return list(candidates.values())


def read_switch2_source(path: Path, reference: MetaSource) -> SaveSource:
    path = Path(path).expanduser()
    files = _read_container(path)
    if not files:
        raise ConversionError("O save do Switch 2 está vazio ou não contém arquivos regulares.")
    candidates = _candidate_roots(files, set(reference.files))
    if not candidates:
        raise ConversionError(
            "Não consegui relacionar a estrutura do save do Switch 2 ao backup de referência do Switch 1. "
            "Confira se os dois saves são do mesmo jogo e se ambos foram exportados completamente."
        )

    candidates.sort(key=lambda item: (item[1], item[2], len(item[0])), reverse=True)
    chosen, matched, ratio, prefix = candidates[0]
    minimum_match = min(2, len(reference.files), len(chosen))
    if matched < minimum_match or ratio < 0.5:
        raise ConversionError(
            "A estrutura dos dois saves não corresponde o suficiente para uma transferência segura "
            f"({matched} arquivo(s) coincidente(s)). Confira se os backups são do mesmo jogo."
        )

    hashes = {name: sha256(data) for name, data in chosen.items()}
    location = f"{path} :: {prefix.rstrip('/') or '(raiz)'}"
    return SaveSource(
        data=chosen,
        origin=location,
        hashes=hashes,
        matched_files=matched,
        reference_files=len(reference.files),
    )


def build_conversion(source: SaveSource, reference: MetaSource, output: Path, name: str):
    """Gera somente um ZIP cuja raiz reproduz a estrutura do backup JKSV."""
    output = Path(output).expanduser()
    backup_name = sanitize_name(name)
    output.mkdir(parents=True, exist_ok=True)
    archive_path = output / f"{backup_name}.zip"

    if archive_path.exists():
        raise ConversionError(
            "Já existe um ZIP com esse nome. Escolha outro nome para não sobrescrever backups."
        )

    safe_files: dict[str, bytes] = {}
    for relative, data in source.data.items():
        safe_relative = _safe_relative_name(relative)
        if safe_relative is None or _is_metadata(safe_relative):
            raise ConversionError(f"Caminho de save não permitido: {relative}")
        if safe_relative in safe_files:
            raise ConversionError(f"Caminho duplicado no save de origem: {safe_relative}")
        safe_files[safe_relative] = data

    if not safe_files:
        raise ConversionError("O save de origem não contém arquivos para empacotar.")

    # Registra as pastas explicitamente para que o ZIP tenha a mesma
    # apresentação de diretórios do arquivo de referência enviado pelo usuário.
    directory_names: set[str] = set()
    for relative in safe_files:
        parts = PurePosixPath(relative).parts[:-1]
        for index in range(1, len(parts) + 1):
            directory_names.add("/".join(parts[:index]) + "/")

    try:
        with zipfile.ZipFile(
            archive_path, "x", compression=zipfile.ZIP_DEFLATED
        ) as archive:
            archive.writestr(".nx_save_meta.bin", reference.data)
            for directory in sorted(directory_names):
                archive.writestr(directory, b"")
            for relative, data in sorted(safe_files.items()):
                archive.writestr(relative, data)

        with zipfile.ZipFile(archive_path, "r") as archive:
            corrupt = archive.testzip()
            if corrupt:
                raise ConversionError(f"Falha ao validar o ZIP gerado: {corrupt}")
    except BaseException:
        try:
            archive_path.unlink(missing_ok=True)
        except OSError:
            pass
        raise

    return archive_path

class App(tk.Tk if tk else object):
    def __init__(self):
        if tk is None:
            raise SystemExit("Tkinter não está instalado. Consulte README.md.")
        super().__init__()
        self.title(f"{APP_NAME} {APP_VERSION}")
        self.geometry("860x660")
        self.minsize(720, 600)
        self.source = tk.StringVar()
        self.reference = tk.StringVar()
        self.output = tk.StringVar(value=str(Path.home() / "Downloads"))
        self.name = tk.StringVar(value=f"Save-Transferido-{datetime.now():%Y%m%d-%H%M}")
        self.status = tk.StringVar(value="Selecione os dois saves para começar.")
        self._build()

    def _build(self):
        root = ttk.Frame(self, padding=20)
        root.pack(fill="both", expand=True)
        ttk.Label(root, text=APP_NAME, font=("TkDefaultFont", 20, "bold")).pack(anchor="w")
        ttk.Label(
            root,
            text="Transferência de save • Nintendo Switch 2 → Nintendo Switch 1 (JKSV / Ounce2NX)",
        ).pack(anchor="w", pady=(0, 8))
        ttk.Label(
            root,
            text=(
                "Não é necessário escolher o jogo. Selecione o save exportado do Switch 2 "
                "e um backup de referência do mesmo jogo feito no Switch 1."
            ),
            wraplength=790,
        ).pack(anchor="w", pady=(0, 12))

        self._file_row(root, "1. Save de origem • Switch 2", self.source, self.choose_source)
        self._file_row(root, "2. Save de referência • Switch 1 / JKSV", self.reference, self.choose_reference)
        self._entry_row(root, "3. Pasta de saída (padrão: Downloads)", self.output, self.choose_output)
        self._entry_row(root, "4. Nome do backup", self.name)

        ttk.Label(
            root,
            text=(
                "O app identifica automaticamente a estrutura em comum, copia os arquivos do Switch 2 "
                "sem alterá-los e reutiliza os metadados JKSV do backup do Switch 1."
            ),
            wraplength=790,
        ).pack(anchor="w", pady=10)

        buttons = ttk.Frame(root)
        buttons.pack(anchor="w", pady=8)
        ttk.Button(buttons, text="Analisar e preparar backup", command=self.convert).pack(side="left")
        ttk.Button(buttons, text="Abrir pasta de saída", command=self.open_output).pack(side="left", padx=8)

        self.log = tk.Text(root, height=13, state="disabled", wrap="word")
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

    def _choose_container(self, title: str):
        """Pergunta o tipo de origem antes de abrir o seletor correspondente."""
        dialog = tk.Toplevel(self)
        dialog.title(title)
        dialog.transient(self)
        dialog.resizable(False, False)
        selected_type = {"value": None}

        frame = ttk.Frame(dialog, padding=18)
        frame.pack(fill="both", expand=True)
        ttk.Label(
            frame,
            text="Qual é a estrutura do seu save?",
            font=("TkDefaultFont", 11, "normal"),
        ).pack(pady=(0, 14))

        buttons = ttk.Frame(frame)
        buttons.pack(fill="x")

        def choose(value):
            selected_type["value"] = value
            dialog.destroy()

        ttk.Button(
            buttons, text=".zip", command=lambda: choose("zip")
        ).pack(side="left", padx=(0, 6))
        ttk.Button(
            buttons, text="Pasta", command=lambda: choose("folder")
        ).pack(side="left", padx=6)
        ttk.Button(
            buttons, text="Cancelar", command=lambda: choose(None)
        ).pack(side="left", padx=(6, 0))

        # Centraliza a janela em relação à janela principal do aplicativo.
        dialog.update_idletasks()
        width = dialog.winfo_reqwidth()
        height = dialog.winfo_reqheight()
        parent_x = self.winfo_rootx()
        parent_y = self.winfo_rooty()
        parent_width = self.winfo_width()
        parent_height = self.winfo_height()
        x = parent_x + (parent_width - width) // 2
        y = parent_y + (parent_height - height) // 2
        dialog.geometry(f"{width}x{height}+{max(0, x)}+{max(0, y)}")

        dialog.protocol("WM_DELETE_WINDOW", lambda: choose(None))
        dialog.grab_set()
        dialog.wait_window()

        if selected_type["value"] == "zip":
            return filedialog.askopenfilename(
                parent=self,
                title=title,
                filetypes=[("Arquivo ZIP", "*.zip"), ("Todos os arquivos", "*.*")],
            )
        if selected_type["value"] == "folder":
            return filedialog.askdirectory(parent=self, title=title)
        return None
    def choose_source(self):
        selected = self._choose_container("Save do Switch 2")
        if selected:
            self.source.set(selected)

    def choose_reference(self):
        selected = self._choose_container("Backup JKSV do Switch 1")
        if selected:
            self.reference.set(selected)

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
            source_path = Path(self.source.get()).expanduser()
            reference_path = Path(self.reference.get()).expanduser()
            if not source_path.exists() or not reference_path.exists() or not self.output.get().strip():
                raise ConversionError("Selecione o save do Switch 2, o backup JKSV do Switch 1 e a pasta de saída.")

            self.status.set("Analisando os saves...")
            self.log_line("Lendo o backup de referência do Switch 1...")
            reference = read_jksv_reference(reference_path)
            self.log_line(f"Metadados JKSV válidos: {reference.origin}")
            self.log_line(f"Arquivos de referência encontrados: {len(reference.files)}")
            self.log_line(f"Pasta de destino identificada: {reference.game_folder}")

            self.log_line("Localizando automaticamente a estrutura do save do Switch 2...")
            source = read_switch2_source(source_path, reference)
            self.log_line(f"Save localizado: {source.origin}")
            self.log_line(f"Arquivos de origem: {len(source.data)}")
            self.log_line(f"Arquivos coincidentes: {source.matched_files}/{source.reference_files}")

            zipped = build_conversion(source, reference, Path(self.output.get()), self.name.get())
            self.log_line("ZIP PREPARADO E VALIDADO")
            self.log_line(f"Arquivo: {zipped}")
            self.status.set("Concluído. O ZIP está pronto para ser copiado para o microSD.")
            messagebox.showinfo(
                APP_NAME,
                f"ZIP preparado com sucesso!\n\n{zipped}\n\n"
                "Copie o arquivo para o local de backup do jogo no microSD e restaure pelo JKSV.",
            )
        except (ConversionError, OSError, zipfile.BadZipFile) as exc:
            self.status.set("Não foi possível preparar o backup.")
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
