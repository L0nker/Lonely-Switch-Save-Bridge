# 🚀 Lonely Switch Save Bridge v1.2.0

**Date:** December 9, 2026  
**Platforms:** Windows 10/11 (x64) and Linux (x86_64)

This update focuses on simplifying save selection and preparing the output archive for placement on the SD card and restoration with JKSV.

## ✨ What's New

- 📂 **Downloads as the default output folder:** generated files are saved to the user's `Downloads` folder by default.
- 🧭 **Guided format selection:** clicking **Select** for either save prompts the user to choose the save's structure.
- 🗂️ **Selection options:** the dialog provides **.zip**, **Folder**, and **Cancel** buttons.
- 📦 **Single output file:** the application now generates only one ZIP archive, without creating an extracted folder or a separate report.
- 🎮 **Direct JKSV structure:** the ZIP contains `.nx_save_meta.bin` and the save folders/files directly at its root, without adding a `JKSV/<game>/<backup>` directory layer inside the archive.

## 🎨 Interface Improvements

- 🪟 The format selection dialog is centered relative to the main application window.
- ✍️ The question text is displayed without bold formatting.
- ✅ **Cancel** closes the selection dialog without changing the currently selected path.

## 🧰 Output Workflow

1. Select the Nintendo Switch 2 source save.
2. Choose whether it is a `.zip` file or a folder.
3. Select the Nintendo Switch 1 reference backup created with JKSV.
4. Enter an output filename and, if needed, choose a different output folder.
5. Click **Analyze and Prepare Backup**.

The result is a single `.zip` file in the selected output folder. When extracting it on the SD card, place its contents inside a new game backup folder at `/JKSV/<game>/<backup-name>/`, keeping `.nx_save_meta.bin` alongside the save folders and files.

## 💻 Portable Downloads

Python does not need to be installed to run either application.

| Platform | Package | Download |
|---|---|---|
| 🪟 Windows | `LonelySwitchSaveBridge.exe` | [Download Windows package](https://github.com/L0nker/Lonely-Switch-Save-Bridge/actions/runs/48344599271) |
| 🐧 Linux | AppImage and `.tar.gz` alternative | [Download Linux package](https://github.com/L0nker/Lonely-Switch-Save-Bridge/actions/runs/48344599271) |

Open the GitHub Actions run and download the appropriate package from the **Artifacts** section. These artifacts are temporary and are scheduled to expire on **January 8, 2027**.

## 🧪 Validation

- ✅ Automated tests passed on Windows and Ubuntu.
- ✅ Test matrix passed with Python 3.10, 3.12, and 3.13.
- ✅ Windows portable application (.exe) built successfully.
- ✅ Linux portable application (AppImage and .tar.gz) built successfully.

## ⚠️ Important Notes

- A valid JKSV reference backup from the same game on Switch 1 is required.
- The application compares file structures and reuses the JKSV metadata from the reference backup.
- Save file contents are copied without decryption or conversion of proprietary formats.
- A game's presence in the Ounce2NX list does not, by itself, guarantee that its save can be exported or transferred.

## 🔖 Build

- **Version:** `1.2.0`
- **Commit:** [`1ace65c`](https://github.com/L0nker/Lonely-Switch-Save-Bridge/commit/1ace65ca9e2fa28a5af0ad524fcb908f8cfdda1d)
- **Tests:** [Successful run](https://github.com/L0nker/Lonely-Switch-Save-Bridge/actions/runs/48344599183)
- **Builds:** [Successful run](https://github.com/L0nker/Lonely-Switch-Save-Bridge/actions/runs/48344599271)
