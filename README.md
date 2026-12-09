# Lonely Switch Save Bridge

**A portable desktop utility for preparing Nintendo Switch 2 save data for restoration on Nintendo Switch 1 through JKSV.**

Lonely Switch Save Bridge compares a save exported from Nintendo Switch 2 with a JKSV reference backup created on Nintendo Switch 1. It automatically detects the matching file structure, reuses the Switch 1 JKSV metadata, and prepares a new backup containing the Switch 2 save files.

**No game selection is required.** Select the source save and the JKSV reference backup for the same game. The application handles the structure matching automatically.

> [!IMPORTANT]
> This is a structural save-packaging tool, not a save decryptor or a universal save-format converter. A transfer is only possible when the exported Switch 2 files have a compatible structure with the Switch 1 reference backup. Game availability in Ounce2NX does not by itself guarantee that a Switch 2 save can be exported or transferred.

## Features

- Supports source saves provided as ZIP archives or extracted folders.
- Supports JKSV reference backups provided as ZIP archives or extracted folders.
- Automatically locates the JKSV metadata file in the Switch 1 reference backup.
- Detects the source save root by comparing relative file paths.
- Copies source save files without changing their contents.
- Reuses the JKSV metadata from the Switch 1 reference backup.
- Creates only one ZIP archive, with `.nx_save_meta.bin` and the save folders/files directly at the archive root.
- Uses the user's `Downloads` folder as the default output location.
- Preserves the save's relative folder structure inside the ZIP.
- Processes save data locally. No save files are uploaded to a server.

## Portable downloads

You do **not** need to install Python, Tkinter, or Python packages to use the application. Download the ready-to-run build for your operating system.

Open the [Portable Application workflow](https://github.com/L0nker/Lonely-Switch-Save-Bridge/actions/workflows/build-app.yml), select the latest successful run, and download the appropriate file from its **Artifacts** section.

| Platform | Artifact | How to run |
|---|---|---|
| Windows 10/11 (x64) | \`Lonely-Switch-Save-Bridge-Windows\` | Extract the ZIP and double-click \`LonelySwitchSaveBridge.exe\`. |
| Linux (x86_64) | \`Lonely-Switch-Save-Bridge-Linux\` | Extract the ZIP, then run the AppImage. |

### Windows

1. Download the \`Lonely-Switch-Save-Bridge-Windows\` artifact.
2. Extract the downloaded ZIP archive.
3. Double-click \`LonelySwitchSaveBridge.exe\`.

No Python installation or terminal commands are required.

### Linux

1. Download the \`Lonely-Switch-Save-Bridge-Linux\` artifact.
2. Extract the downloaded ZIP archive.
3. Make the AppImage executable and launch it:

\`\`\`bash
chmod +x Lonely-Switch-Save-Bridge-x86_64.AppImage
./Lonely-Switch-Save-Bridge-x86_64.AppImage
\`\`\`

The artifact also includes a portable \`.tar.gz\` build as an alternative if AppImage/FUSE is unavailable. Extract it and run \`LonelySwitchSaveBridge/LonelySwitchSaveBridge\`.

The Linux AppImage targets x86_64. As with other Linux desktop applications, the host system must provide the basic graphical libraries required by the desktop environment.

> [!NOTE]
> GitHub Actions artifacts are temporary downloads and expire according to the repository's artifact retention period. Versioned GitHub Releases are the intended place for permanent downloads when a release is published.

## Supported games and Ounce2NX

Lonely Switch Save Bridge does not contain a hard-coded game catalog and does not ask the user to select a game. It works from the actual file structures supplied by the user.

The [Ounce2NX project](https://github.com/traumzip/Ounce2NX) maintains game profiles for running supported games on Switch 1. Check that repository for its current compatibility list and status.

For a transfer, all of the following are required:

- The game must be set up on Switch 1 using the relevant Ounce2NX instructions.
- The game must have created an initial save on Switch 1.
- A JKSV backup of that save must be available as the reference.
- The Switch 2 save must be exported using a tool that can provide its save files.
- The exported file structure must be sufficiently compatible with the Switch 1 reference backup.

For Pokopia, the source files may be provided by a Fritchii export. Do not assume Fritchii exports saves for every game. Other games require an export method compatible with that specific game.

The presence of a game in Ounce2NX is not proof that its save can be exported from Switch 2 or migrated with this tool. Compatibility must be validated with real backups.

## Before you start

For each game you want to transfer:

1. Set up the game on Switch 1 according to the Ounce2NX project instructions.
2. Launch the game once so it creates an initial save.
3. Fully close the game.
4. Open JKSV and create a backup of that game's save.
5. Copy the JKSV backup to your computer.

Use a reference backup from the **same game and Switch 1 user** that will receive the restored save. Never use a reference backup from a different game. Keep an independent copy of any existing progress before restoring.

## Prepare a transfer

1. Under **Source Save • Switch 2**, click **Select** and choose whether the save is a ZIP archive or an extracted folder. Cancel closes the selection without changing it.
2. Under **Reference Save • Switch 1 / JKSV**, make the same ZIP-or-folder selection for the reference backup.
3. The output directory starts at your user's **Downloads** folder. You can change it when needed.
4. Enter a name for the ZIP file.
5. Click **Analyze and Prepare Backup**.
6. The application creates and validates one ZIP file. No extracted folder or separate report is generated.

There is no game selector. The application searches the Switch 1 reference backup for JKSV metadata and compares relative file paths to identify the matching root in the Switch 2 source.

The operation stops if the JKSV metadata is invalid, the reference backup contains no save files, or the two structures do not match sufficiently. It also stops when multiple source candidates have the same structure but different contents, rather than guessing which save to use.

## Output and restore

The output is a single ZIP file saved in the selected output directory (by default, **Downloads**). Its root contains `.nx_save_meta.bin` and the save's folders/files directly, matching the layout of the sample JKSV backup archive. It does not add an extra `JKSV/<game>/<backup>` wrapper inside the ZIP.

Extract the ZIP contents into a new backup folder under `/JKSV/<game>/<backup-name>/` on the SD card. The extracted folder should contain `.nx_save_meta.bin` alongside the save folders, such as `B00`, `G00`, and `S00` when those are part of the save.

On Switch 1:

1. Open JKSV.
2. Select the same user used for the reference backup.
3. Open the corresponding game and select the generated backup.
4. Make sure you have an independent backup of the current save.
5. Restore the generated backup and wait for the operation to finish.
6. Launch the game and verify the transferred progress.

If the game starts a new save, do not continue playing or save over the data you want to recover. Close the game and preserve the original files for troubleshooting.

## Limitations

- Does not decrypt, decode, or modify save-file contents.
- Does not convert incompatible proprietary save formats.
- Does not create JKSV metadata from scratch. A valid Switch 1 reference backup is required.
- Does not install games, NSP files, patches, or access NAND/emuMMC.
- Does not restore backups directly to the console. Restoration is performed manually with JKSV.
- Does not guarantee compatibility solely because a game appears in the Ounce2NX list.

## Privacy and safety

- All save processing is performed locally.
- ZIP paths are validated to prevent unsafe paths and directory traversal.
- Symbolic links inside ZIP archives are rejected.
- Archive entry-count and uncompressed-size limits are enforced.
- Existing output files are not overwritten.
- Do not publish personal save files, JKSV metadata, console keys, or game dumps in issues or pull requests.

## Development and tests

The portable application builds are generated by [GitHub Actions](https://github.com/L0nker/Lonely-Switch-Save-Bridge/actions/workflows/build-app.yml) using PyInstaller. Python is required only to run tests or build the application from source, not to run the packaged application.

Run the automated tests from a Python 3.10+ development environment:

\`\`\`bash
python -m unittest discover -s tests -v
python -m compileall -q lonely_switch_save_bridge.py tests
\`\`\`

The test workflow covers Windows and Linux with Python 3.10, 3.12, and 3.13.

## Project structure

\`\`\`text
.github/workflows/   GitHub Actions test and portable-build workflows
docs/                Compatibility, development, and publishing guides
tests/               Automated tests
CHANGELOG.md         Version history
CONTRIBUTING.md      Contribution guidelines
SECURITY.md          Security policy
LICENSE              MIT license
lonely_switch_save_bridge.py
INICIAR-WINDOWS.bat
iniciar-linux.sh
pyproject.toml
requirements.txt
\`\`\`

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request.

## License

This project is distributed under the [MIT License](LICENSE).
