import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lonely_switch_save_bridge import (  # noqa: E402
    ConversionError,
    build_conversion,
    read_jksv_reference,
    read_switch2_source,
)


class GenericSaveTransferTests(unittest.TestCase):
    def make_inputs(self, root):
        source_zip = root / "switch2-export.zip"
        reference_zip = root / "JKSV" / "MarioTennis" / "Switch1-reference.zip"
        reference_zip.parent.mkdir(parents=True)
        payload = {
            "system.dat": b"SYSTEM-SWITCH2",
            "slot/000.bin": b"SAVE-SWITCH2",
            "slot/settings/config.dat": b"CONFIG-SWITCH2",
        }
        with zipfile.ZipFile(source_zip, "w") as archive:
            for name, data in payload.items():
                archive.writestr("export/01004065f04fc000/" + name, data)

        meta = b"JKSV" + bytes(range(32))
        with zipfile.ZipFile(reference_zip, "w") as archive:
            archive.writestr("MarioTennis/Reference/.nx_save_meta.bin", meta)
            archive.writestr("MarioTennis/Reference/system.dat", b"SYSTEM-SWITCH1")
            archive.writestr("MarioTennis/Reference/slot/000.bin", b"SAVE-SWITCH1")
            archive.writestr("MarioTennis/Reference/slot/settings/config.dat", b"CONFIG-SWITCH1")
        return source_zip, reference_zip, payload, meta

    def test_transfers_generic_save_and_reuses_switch1_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_zip, reference_zip, payload, meta = self.make_inputs(root)
            reference = read_jksv_reference(reference_zip)
            source = read_switch2_source(source_zip, reference)

            self.assertEqual(reference.game_folder, "MarioTennis")
            self.assertEqual(source.matched_files, 3)
            archive = build_conversion(source, reference, root / "out", "Save-Transferido")

            self.assertEqual(archive, root / "out" / "Save-Transferido.zip")
            with zipfile.ZipFile(archive) as zipped:
                self.assertEqual(zipped.read(".nx_save_meta.bin"), meta)
                for name, data in payload.items():
                    self.assertEqual(zipped.read(name), data)
                self.assertIn("slot/", zipped.namelist())
                self.assertIn("slot/settings/", zipped.namelist())
                self.assertNotIn("JKSV/MarioTennis/", zipped.namelist())
            self.assertEqual(
                sorted(path.name for path in (root / "out").iterdir()),
                ["Save-Transferido.zip"],
            )

    def test_rejects_reference_without_jksv_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("reference/save.dat", b"x")
            with self.assertRaises(ConversionError):
                read_jksv_reference(path)

    def test_rejects_reference_without_save_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "empty.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr(".nx_save_meta.bin", b"JKSV" + bytes(8))
            with self.assertRaises(ConversionError):
                read_jksv_reference(path)

    def test_rejects_different_save_structures(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_zip, reference_zip, _, _ = self.make_inputs(root)
            reference = read_jksv_reference(reference_zip)
            unrelated = root / "unrelated.zip"
            with zipfile.ZipFile(unrelated, "w") as archive:
                archive.writestr("save/another-game/main.dat", b"not the same save")
            with self.assertRaises(ConversionError):
                read_switch2_source(unrelated, reference)


    def test_rejects_ambiguous_reference_saves(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "JKSV" / "Game" / "references.zip"
            path.parent.mkdir(parents=True)
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("Backup-A/.nx_save_meta.bin", b"JKSV" + bytes(8))
                archive.writestr("Backup-A/slot.dat", b"first-user")
                archive.writestr("Backup-B/.nx_save_meta.bin", b"JKSV" + bytes(8))
                archive.writestr("Backup-B/slot.dat", b"second-user")
            with self.assertRaises(ConversionError):
                read_jksv_reference(path)

    def test_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_zip, reference_zip, _, _ = self.make_inputs(root)
            reference = read_jksv_reference(reference_zip)
            source = read_switch2_source(source_zip, reference)
            build_conversion(source, reference, root / "out", "Same")
            with self.assertRaises(ConversionError):
                build_conversion(source, reference, root / "out", "Same")

    def test_rejects_zip_path_traversal(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source_zip, reference_zip, _, _ = self.make_inputs(root)
            with zipfile.ZipFile(source_zip, "a") as archive:
                archive.writestr("../outside.dat", b"unsafe")
            reference = read_jksv_reference(reference_zip)
            with self.assertRaises(ConversionError):
                read_switch2_source(source_zip, reference)


if __name__ == "__main__":
    unittest.main()
